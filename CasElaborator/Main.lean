module

import CasElaborator.Elaborate

open Lean CasElaborator

private def defaultPortsCandidates : List System.FilePath := [
  "/repos/lean-cas-dsl-leaf-contracts/api/declared-ports.json",
  "/repos/v1-integration-20261106/lean-cas-dsl/.lake/packages/cas_leaf_contracts/api/declared-ports.json"
]

private def resolvePortsPath (args : List String) : IO System.FilePath := do
  let rec loop : List String → Option System.FilePath
    | "--ports" :: p :: _ => some p
    | _ :: tail => loop tail
    | [] => none
  if let some explicit := loop args then
    return explicit
  for cand in defaultPortsCandidates do
    if ← cand.pathExists then
      return cand
  throw (IO.userError "declared-ports.json not found; pass --ports <path>")

private def errorResponse (stratum : ElabStratum) (msg : String) : Json :=
  Json.mkObj [
    ("status", Json.str "error"),
    ("stratum", Json.str stratum.wireName),
    ("message", Json.str msg)
  ]

private def handleRequest (env : Environment) (catalogue : CatalogueIndex) (req : Json) : Json :=
  match req.getObjValAs? String "op" with
  | .ok "ping" =>
      Json.mkObj [
        ("status", Json.str "ok"),
        ("objects", Lean.toJson catalogue.objects.size),
        ("categories", Lean.toJson catalogue.categories.size)
      ]
  | .ok "check_unagreed_diamond" =>
      match runUnagreedDiamondProbe catalogue with
      | .ok _ => Json.mkObj [("status", Json.str "ok")]
      | .error err => errorResponse err.stratum err.message
  | .ok "elaborate_cell" =>
      let result : Except ElabError AnfProgram := do
        let source ← (req.getObjValAs? String "source").mapError fun e =>
          { stratum := .syntaxError, message := e }
        let counter := ((req.getObjValAs? Nat "next_counter").toOption).getD 1
        let ctxArr ← ((req.getObjVal? "context").bind Json.getArr?).mapError fun e =>
          { stratum := .elaboration, message := e }
        let exports ← (ctxArr.mapM BindingExport.fromJson?).mapError fun e =>
          { stratum := .elaboration, message := e }
        elaborateCellSource env catalogue exports counter source
      match result with
      | .ok prog =>
          Json.mkObj [
            ("status", Json.str "ok"),
            ("program", prog.toJson)
          ]
      | .error err =>
          errorResponse err.stratum err.message
  | .ok other =>
      errorResponse .elaboration s!"unknown worker op '{other}'"
  | .error err =>
      errorResponse .syntaxError err

public unsafe def main (args : List String) : IO UInt32 := do
  Lean.initSearchPath (← Lean.findSysroot)
  Lean.enableInitializersExecution
  let env ← Lean.importModules #[{ module := `CasElaborator.Syntax }] {} (loadExts := true)
  let portsPath ← resolvePortsPath args
  let catalogue ← loadCatalogueIndex portsPath
  let stdin ← IO.getStdin
  let stdout ← IO.getStdout
  repeat do
    let line ← stdin.getLine
    if line.isEmpty then
      break
    let trimmed := line.trimAscii.toString
    if trimmed.isEmpty then
      continue
    let resp := match Json.parse trimmed with
      | .ok req => handleRequest env catalogue req
      | .error parseErr => errorResponse .syntaxError parseErr
    stdout.putStrLn resp.compress
    stdout.flush
  return 0
