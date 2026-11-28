module

public import Lean.Data.Json

@[expose] public section

open Lean

namespace CasElaborator

structure BindingId where
  raw : String
  deriving DecidableEq, Repr, Hashable, Inhabited

def BindingId.ofNat (n : Nat) : BindingId := ⟨s!"b{n}"⟩

inductive ElabStratum
  | syntaxError
  | elaboration
  | admission
  | ambiguousRoute
  deriving DecidableEq, Repr, Inhabited

def ElabStratum.wireName : ElabStratum → String
  | .syntaxError => "syntax"
  | .elaboration => "elaboration"
  | .admission => "admission"
  | .ambiguousRoute => "ambiguous_route"

structure ElabError where
  stratum : ElabStratum
  message : String
  deriving Repr, Inhabited

inductive AnfExpr
  | value (descriptor : Json)
  | formalBool (truth : Bool)
  | call (operation : String) (inputs : Array String) (args : Json)
  | project (source : BindingId) (index : Nat)
  | implementedProbe (target : BindingId)
  | assertEq (lhs : BindingId) (rhs : BindingId) (label : Option String)
  | assertBool (target : BindingId) (expected : Bool) (label : Option String)
  deriving Inhabited

def AnfExpr.toJson : AnfExpr → Json
  | .value desc =>
      Json.mkObj [("op", Json.str "value"), ("descriptor", desc)]
  | .formalBool truth =>
      Json.mkObj [("op", Json.str "formal_bool"), ("truth", Json.bool truth)]
  | .call op inputs args =>
      Json.mkObj [
        ("op", Json.str "call"),
        ("operation", Json.str op),
        ("inputs", Json.arr (inputs.map Json.str)),
        ("args", args)]
  | .project src idx =>
      Json.mkObj [
        ("op", Json.str "project"),
        ("source", Json.str src.raw),
        ("index", Lean.toJson idx)]
  | .implementedProbe target =>
      Json.mkObj [
        ("op", Json.str "implemented"),
        ("target", Json.str target.raw)]
  | .assertEq lhs rhs label =>
      Json.mkObj [
        ("op", Json.str "assert_eq"),
        ("lhs", Json.str lhs.raw),
        ("rhs", Json.str rhs.raw),
        ("label", match label with | some s => Json.str s | none => Json.null)]
  | .assertBool target expected label =>
      Json.mkObj [
        ("op", Json.str "assert_bool"),
        ("target", Json.str target.raw),
        ("expected", Json.bool expected),
        ("label", match label with | some s => Json.str s | none => Json.null)]

structure AnfStep where
  id : BindingId
  name : Option String := none
  category : String
  expr : AnfExpr
  deriving Inhabited

def AnfStep.toJson (step : AnfStep) : Json :=
  Json.mkObj [
    ("id", Json.str step.id.raw),
    ("name", match step.name with | some n => Json.str n | none => Json.null),
    ("category", Json.str step.category),
    ("expr", step.expr.toJson)]

structure BindingExport where
  binding : BindingId
  name : String
  category : String
  objectId : String
  descriptor : Json
  refinements : Array String := #[]
  deriving Inhabited

def BindingExport.toJson (exp : BindingExport) : Json :=
  Json.mkObj [
    ("binding", Json.str exp.binding.raw),
    ("name", Json.str exp.name),
    ("category", Json.str exp.category),
    ("object_id", Json.str exp.objectId),
    ("descriptor", exp.descriptor),
    ("refinements", Json.arr (exp.refinements.map Json.str))]

def BindingExport.fromJson? (j : Json) : Except String BindingExport := do
  let b ← j.getObjValAs? String "binding"
  let n ← j.getObjValAs? String "name"
  let c ← j.getObjValAs? String "category"
  let oid ← j.getObjValAs? String "object_id"
  let desc ← j.getObjVal? "descriptor"
  let refsJson ← (← j.getObjVal? "refinements").getArr?
  let refs ← refsJson.mapM Json.getStr?
  return {
    binding := ⟨b⟩
    name := n
    category := c
    objectId := oid
    descriptor := desc
    refinements := refs
  }

structure AnfProgram where
  steps : Array AnfStep
  exports : Array BindingExport
  nextCounter : Nat
  deriving Inhabited

def AnfProgram.toJson (prog : AnfProgram) : Json :=
  Json.mkObj [
    ("steps", Json.arr (prog.steps.map AnfStep.toJson)),
    ("exports", Json.arr (prog.exports.map BindingExport.toJson)),
    ("next_counter", Lean.toJson prog.nextCounter)]

def refJson (id : BindingId) : Json :=
  Json.mkObj [("$ref", Json.str id.raw)]

def ctorJson (ctor : String) (args : Array Json) : Json :=
  Json.mkObj [("ctor", Json.str ctor), ("args", Json.arr args)]

end CasElaborator
