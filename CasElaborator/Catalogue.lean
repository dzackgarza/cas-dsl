module

public import Lean.Data.Json
import Std.Data.HashMap.Basic

@[expose] public section

open Lean

namespace CasElaborator

structure StructuralEdgeInfo where
  stepToken : String
  sourceExpr : String
  targetExpr : String
  deriving DecidableEq, Repr, Inhabited

structure CellInfo where
  id : String
  sourceExpr : String
  targetExpr : String
  left : Array String
  right : Array String
  invertible : Bool
  deriving Repr, Inhabited

structure CategoryInfo where
  id : String
  expression : String
  surfaceName : String
  deriving Repr, Inhabited

structure ObjectInfo where
  id : String
  category : String
  surfaceName : String
  hasAdmission : Bool
  deriving Repr, Inhabited

structure CatalogueIndex where
  categories : Array CategoryInfo
  objects : Array ObjectInfo
  structuralEdges : Array StructuralEdgeInfo
  cells : Array CellInfo
  operations : Array String
  deriving Inhabited

def extractQuotedField (text key : String) : Option String :=
  let needle := key ++ " := \""
  let parts := text.splitOn needle
  if parts.length >= 2 then
    let after := parts[1]!
    let endParts := after.splitOn "\""
    endParts[0]?
  else
    none

def extractEdgeTokens (text : String) : Array String := Id.run do
  let mut tokens : Array String := #[]
  let chunks := text.splitOn "CasCatalogue.EdgeRef."
  for idx in [1:chunks.length] do
    let seg := chunks[idx]!
    if seg.startsWith "functor" then
      if let some fid := extractQuotedField seg "raw" then
        tokens := tokens.push ("functor:" ++ fid)
    else if seg.startsWith "classifierForget" then
      if let some cid := extractQuotedField seg "raw" then
        tokens := tokens.push ("classifierForget:" ++ cid)
  return tokens

partial def edgeIdentityToken? (j : Json) : Option String :=
  if let .ok fid := j.getObjValAs? String "functor" then
    some ("functor:" ++ fid)
  else if let .ok cid := j.getObjValAs? String "classifierForget" then
    some ("classifierForget:" ++ cid)
  else if let .ok arr := (j.getObjVal? "constructorMap").bind Json.getArr? then
    if arr.size == 2 then
      match arr[0]!.getStr?, edgeIdentityToken? arr[1]! with
      | .ok ctorId, some inner => some ("constructorMap:" ++ ctorId ++ "(" ++ inner ++ ")")
      | _, _ => none
    else none
  else
    none

def loadCatalogueIndex (path : System.FilePath) : IO CatalogueIndex := do
  let raw ← IO.FS.readFile path
  let doc ← match Json.parse raw with
    | .ok parsed => pure parsed
    | .error err => throw (IO.userError s!"invalid catalogue JSON at {path}: {err}")

  let entriesArr ← match (doc.getObjVal? "entries").bind Json.getArr? with
    | .ok arr => pure arr
    | .error err => throw (IO.userError err)

  let mut entryMetaById : Std.HashMap String String := {}
  for item in entriesArr do
    if let (.ok eid, .ok metaStr) := (item.getObjValAs? String "id", item.getObjValAs? String "registeredMetadata") then
      entryMetaById := entryMetaById.insert eid metaStr

  let lookupMeta (eid : String) : String :=
    entryMetaById.getD eid ""

  let catsArr ← match (doc.getObjVal? "categories").bind Json.getArr? with
    | .ok arr => pure arr
    | .error err => throw (IO.userError err)
  let mut categories : Array CategoryInfo := #[]
  for item in catsArr do
    if let (.ok cid, .ok expr) := (item.getObjValAs? String "id", item.getObjValAs? String "expression") then
      let m := lookupMeta cid
      let surf := (extractQuotedField m "name").getD ""
      categories := categories.push { id := cid, expression := expr, surfaceName := surf }

  let objsArr ← match (doc.getObjVal? "objects").bind Json.getArr? with
    | .ok arr => pure arr
    | .error err => throw (IO.userError err)
  let mut objects : Array ObjectInfo := #[]
  for item in objsArr do
    if let (.ok oid, .ok catId) := (item.getObjValAs? String "id", item.getObjValAs? String "category") then
      let m := lookupMeta oid
      let surf := (extractQuotedField m "name").getD ""
      let hasAdm := (m.splitOn "admission := some ").length >= 2
      objects := objects.push { id := oid, category := catId, surfaceName := surf, hasAdmission := hasAdm }

  let funsArr ← match (doc.getObjVal? "functors").bind Json.getArr? with
    | .ok arr => pure arr
    | .error err => throw (IO.userError err)
  let mut edges : Array StructuralEdgeInfo := #[]
  for item in funsArr do
    if let (.ok fid, .ok src, .ok tgt) :=
        (item.getObjValAs? String "id", item.getObjValAs? String "source", item.getObjValAs? String "target") then
      let m := lookupMeta fid
      if (m.splitOn "structural := true").length >= 2 then
        edges := edges.push { stepToken := "functor:" ++ fid, sourceExpr := src, targetExpr := tgt }

  let edgeActsArr ← match (doc.getObjVal? "edgeActions").bind Json.getArr? with
    | .ok arr => pure arr
    | .error err => throw (IO.userError err)
  for item in edgeActsArr do
    if let (.ok src, .ok tgt, .ok identJson) :=
        (item.getObjValAs? String "source", item.getObjValAs? String "target", item.getObjVal? "identity") then
      if let some tok := edgeIdentityToken? identJson then
        edges := edges.push { stepToken := tok, sourceExpr := src, targetExpr := tgt }

  let cellsArr ← match (doc.getObjVal? "cells").bind Json.getArr? with
    | .ok arr => pure arr
    | .error err => throw (IO.userError err)
  let mut cells : Array CellInfo := #[]
  for item in cellsArr do
    if let (.ok cid, .ok src, .ok tgt, .ok lStr, .ok rStr, .ok inv) :=
        (item.getObjValAs? String "id",
         item.getObjValAs? String "source",
         item.getObjValAs? String "target",
         item.getObjValAs? String "left",
         item.getObjValAs? String "right",
         item.getObjValAs? Bool "invertible") then
      cells := cells.push {
        id := cid
        sourceExpr := src
        targetExpr := tgt
        left := extractEdgeTokens lStr
        right := extractEdgeTokens rStr
        invertible := inv
      }

  let opsArr ← match (doc.getObjVal? "operations").bind Json.getArr? with
    | .ok arr => pure arr
    | .error err => throw (IO.userError err)
  let mut ops : Array String := #[]
  for item in opsArr do
    if let .ok opId := item.getObjValAs? String "operation" then
      ops := ops.push opId

  return {
    categories := categories
    objects := objects
    structuralEdges := edges
    cells := cells
    operations := ops
  }

def CatalogueIndex.categoryExprOf? (idx : CatalogueIndex) (categoryIdOrName : String) : Option String :=
  if let some c := idx.categories.find? (fun c => c.id == categoryIdOrName || (!c.surfaceName.isEmpty && c.surfaceName == categoryIdOrName)) then
    some c.expression
  else
    none

end CasElaborator
