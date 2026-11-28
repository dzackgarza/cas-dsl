module

public import CasElaborator.Syntax
public import CasElaborator.Anf
public import CasElaborator.Catalogue
public import CasElaborator.RouteCheck

@[expose] public section

open Lean

namespace CasElaborator

inductive TermKind
  | setObject (objectId : String) (category : String)
  | ringObject (objectId : String) (ringDesc : Json) (setDesc : Json)
  | element (ringDesc : Json) (setDesc : Json)
  | cardinal
  | decision
  | truth
  deriving Inhabited

structure ElabValue where
  binding : BindingId
  kind : TermKind
  descriptor : Json

structure ElabContext where
  env : Environment
  catalogue : CatalogueIndex
  priorExports : Array BindingExport
  nextCounter : Nat
  steps : Array AnfStep := #[]
  stagedExports : Array BindingExport := #[]

abbrev ElabM := StateT ElabContext (Except ElabError)

def throwElab (stratum : ElabStratum) (msg : String) : ElabM α :=
  throw { stratum := stratum, message := msg }

def emitStep (category : String) (expr : AnfExpr) (name : Option String := none) :
    ElabM BindingId := do
  let ctx ← get
  let bid := BindingId.ofNat ctx.nextCounter
  let step : AnfStep := { id := bid, name := name, category := category, expr := expr }
  set { ctx with nextCounter := ctx.nextCounter + 1, steps := ctx.steps.push step }
  return bid

def lookupBinding? (name : String) : ElabM (Option BindingExport) := do
  let ctx ← get
  if let some found := ctx.stagedExports.reverse.find? (·.name == name) then
    return some found
  return ctx.priorExports.reverse.find? (·.name == name)

partial def extractNat? (stx : TSyntax `cas_term) : Option Nat :=
  match stx with
  | `(cas_term| $n:num) => some n.getNat
  | `(cas_term| ($inner:cas_term)) => extractNat? inner
  | _ => none

def defaultIntegerRing : Json := ctorJson "obj.rings.integers" #[]
def defaultIntegerSet : Json := ctorJson "obj.sets.integers" #[]

partial def elaborateRingTarget (stx : TSyntax `cas_term) : ElabM (Json × Json) := do
  match stx with
  | `(cas_term| ($inner:cas_term)) => elaborateRingTarget inner
  | `(cas_term| ℤ) => return (ctorJson "obj.rings.integers" #[], ctorJson "obj.sets.integers" #[])
  | `(cas_term| ℚ) => return (ctorJson "obj.rings.rationals" #[], ctorJson "obj.sets.rationals" #[])
  | `(cas_term| ℝ) => return (ctorJson "obj.rings.reals" #[], ctorJson "obj.sets.reals" #[])
  | `(cas_term| ℂ) => return (ctorJson "obj.rings.complexes" #[], ctorJson "obj.sets.complexes" #[])
  | `(cas_term| ℕ) => return (ctorJson "obj.semirings.naturals" #[], ctorJson "obj.sets.naturals" #[])
  | `(cas_term| ℤ / $nStx:cas_term) =>
      let some n := extractNat? nStx
        | throwElab .elaboration "ℤ/n requires a natural modulus"
      return (
        ctorJson "obj.rings.integers_mod" #[Lean.toJson n],
        ctorJson "obj.sets.integers_mod" #[Lean.toJson n]
      )
  | _ => throwElab .elaboration s!"unsupported ring target {stx}"

partial def elaborateArithmeticDatum (stx : TSyntax `cas_term) (ringDesc : Json) :
    ElabM Json := do
  match stx with
  | `(cas_term| ($inner:cas_term)) => elaborateArithmeticDatum inner ringDesc
  | `(cas_term| $n:num) =>
      return ctorJson "numeral" #[Lean.toJson n.getNat]
  | `(cas_term| -$a:cas_term) =>
      return ctorJson "neg" #[← elaborateArithmeticDatum a ringDesc]
  | `(cas_term| $a:cas_term + $b:cas_term) =>
      return ctorJson "add" #[← elaborateArithmeticDatum a ringDesc, ← elaborateArithmeticDatum b ringDesc]
  | `(cas_term| $a:cas_term - $b:cas_term) =>
      let lhs ← elaborateArithmeticDatum a ringDesc
      let rhs ← elaborateArithmeticDatum b ringDesc
      return ctorJson "add" #[lhs, ctorJson "neg" #[rhs]]
  | `(cas_term| $a:cas_term · $b:cas_term)
  | `(cas_term| $a:cas_term * $b:cas_term) =>
      return ctorJson "mul" #[← elaborateArithmeticDatum a ringDesc, ← elaborateArithmeticDatum b ringDesc]
  | `(cas_term| $a:cas_term ^ $kStx:cas_term) =>
      let some k := extractNat? kStx
        | throwElab .elaboration "ring exponent requires a natural number"
      let base ← elaborateArithmeticDatum a ringDesc
      let ringArgs := ((ringDesc.getObjVal? "args").bind Json.getArr?).toOption.getD #[]
      return ctorJson "operationExpression" #[
        Json.str "op.rings.pow",
        Json.arr (ringArgs.push (Lean.toJson k)),
        Json.arr #[base]
      ]
  | _ => throwElab .elaboration s!"unsupported arithmetic expression {stx}"

def verifyCategoryRouteToSets (catId : String) : ElabM Unit := do
  let ctx ← get
  let some srcExpr := ctx.catalogue.categoryExprOf? catId
    | throwElab .elaboration s!"unregistered category '{catId}'"
  let some dstExpr := ctx.catalogue.categoryExprOf? "cat.sets"
    | throwElab .elaboration "catalogue missing cat.sets"
  match resolveUniqueOrAgreedRoute ctx.catalogue srcExpr dstExpr with
  | .ok _ => pure ()
  | .error err => throw err

def dispatchZeroArgMethod (recv : ElabValue) (mName : String) : ElabM ElabValue := do
  match mName, recv.kind with
  | "cardinality", .setObject oid catId =>
      verifyCategoryRouteToSets catId
      let inputs := if oid == "cat.sets" then #["cat.sets"] else #[oid, "cat.sets"]
      let bid ← emitStep "cat.cardinals" (.call "meth.cardinality" inputs (refJson recv.binding))
      return { binding := bid, kind := .cardinal, descriptor := refJson bid }
  | "is_finite", .setObject oid catId =>
      verifyCategoryRouteToSets catId
      let inputs := if oid == "cat.sets" then #["obj.sets.fin", "cat.sets"] else #[oid, "cat.sets"]
      let bid ← emitStep "cat.truth" (.call "prop.is_finite" inputs (refJson recv.binding))
      return { binding := bid, kind := .decision, descriptor := refJson bid }
  | _, _ => throwElab .elaboration s!"unsupported method '{mName}'"

def elaborateSimpleName? (spelling : String) : ElabM (Option ElabValue) := do
  match spelling with
  | "ℤ" =>
      let desc := ctorJson "obj.sets.integers" #[]
      let bid ← emitStep "cat.sets" (.value desc)
      return some { binding := bid, kind := .setObject "obj.sets.integers" "cat.sets", descriptor := desc }
  | "ℕ" =>
      let desc := ctorJson "obj.sets.naturals" #[]
      let bid ← emitStep "cat.sets" (.value desc)
      return some { binding := bid, kind := .setObject "obj.sets.naturals" "cat.sets", descriptor := desc }
  | "ℚ" =>
      let desc := ctorJson "obj.sets.rationals" #[]
      let bid ← emitStep "cat.sets" (.value desc)
      return some { binding := bid, kind := .setObject "obj.sets.rationals" "cat.sets", descriptor := desc }
  | "ℝ" =>
      let desc := ctorJson "obj.sets.reals" #[]
      let bid ← emitStep "cat.sets" (.value desc)
      return some { binding := bid, kind := .setObject "obj.sets.reals" "cat.sets", descriptor := desc }
  | "ℂ" =>
      let desc := ctorJson "obj.sets.complexes" #[]
      let bid ← emitStep "cat.sets" (.value desc)
      return some { binding := bid, kind := .setObject "obj.sets.complexes" "cat.sets", descriptor := desc }
  | _ =>
      if let some exp ← lookupBinding? spelling then
        return some {
          binding := exp.binding
          kind := .setObject exp.objectId exp.category
          descriptor := refJson exp.binding
        }
      return none

partial def elaborateTerm (stx : TSyntax `cas_term) (expectedRing? : Option (Json × Json) := none) :
    ElabM ElabValue := do
  match stx with
  | `(cas_term| ($inner:cas_term)) => elaborateTerm inner expectedRing?
  | `(cas_term| ℵ₀) =>
      let desc := ctorJson "aleph0" #[]
      let bid ← emitStep "cat.cardinals" (.value desc)
      return { binding := bid, kind := .cardinal, descriptor := desc }
  | `(cas_term| ℤ) =>
      let desc := ctorJson "obj.sets.integers" #[]
      let bid ← emitStep "cat.sets" (.value desc)
      return { binding := bid, kind := .setObject "obj.sets.integers" "cat.sets", descriptor := desc }
  | `(cas_term| ℕ) =>
      let desc := ctorJson "obj.sets.naturals" #[]
      let bid ← emitStep "cat.sets" (.value desc)
      return { binding := bid, kind := .setObject "obj.sets.naturals" "cat.sets", descriptor := desc }
  | `(cas_term| ℚ) =>
      let desc := ctorJson "obj.sets.rationals" #[]
      let bid ← emitStep "cat.sets" (.value desc)
      return { binding := bid, kind := .setObject "obj.sets.rationals" "cat.sets", descriptor := desc }
  | `(cas_term| ℝ) =>
      let desc := ctorJson "obj.sets.reals" #[]
      let bid ← emitStep "cat.sets" (.value desc)
      return { binding := bid, kind := .setObject "obj.sets.reals" "cat.sets", descriptor := desc }
  | `(cas_term| ℂ) =>
      let desc := ctorJson "obj.sets.complexes" #[]
      let bid ← emitStep "cat.sets" (.value desc)
      return { binding := bid, kind := .setObject "obj.sets.complexes" "cat.sets", descriptor := desc }
  | `(cas_term| ℤ / $nStx:cas_term) =>
      let some n := extractNat? nStx
        | throwElab .elaboration "ℤ/n requires a natural modulus"
      let desc := ctorJson "obj.sets.integers_mod" #[Lean.toJson n]
      let bid ← emitStep "cat.sets" (.value desc)
      return { binding := bid, kind := .setObject "obj.sets.integers_mod" "cat.sets", descriptor := desc }
  | `(cas_term| $base:cas_term ^ $expStx:cas_term) =>
      if let some (rDesc, sDesc) := expectedRing? then
        let datum ← elaborateArithmeticDatum stx rDesc
        let elemDesc := ctorJson "element" #[sDesc, datum]
        let bid ← emitStep "cat.sets" (.value elemDesc)
        return { binding := bid, kind := .element rDesc sDesc, descriptor := elemDesc }
      match base with
      | `(cas_term| (ℤ / $nStx:cas_term))
      | `(cas_term| ℤ / $nStx:cas_term) =>
          let some n := extractNat? nStx
            | throwElab .elaboration "(ℤ/n)^k requires a natural modulus"
          let some k := extractNat? expStx
            | throwElab .elaboration "(ℤ/n)^k requires a natural exponent"
          let desc := ctorJson "obj.sets.integers_mod_power" #[Lean.toJson n, Lean.toJson k]
          let bid ← emitStep "cat.sets" (.value desc)
          return { binding := bid, kind := .setObject "obj.sets.integers_mod_power" "cat.sets", descriptor := desc }
      | _ =>
          let datum ← elaborateArithmeticDatum stx defaultIntegerRing
          let elemDesc := ctorJson "element" #[defaultIntegerSet, datum]
          let bid ← emitStep "cat.sets" (.value elemDesc)
          return { binding := bid, kind := .element defaultIntegerRing defaultIntegerSet, descriptor := elemDesc }
  | `(cas_term| $name:ident) =>
      let spelling := name.getId.toString (escape := false)
      if spelling == "true" then
        let desc := Json.bool true
        let bid ← emitStep "cat.truth" (.value desc)
        return { binding := bid, kind := .truth, descriptor := desc }
      if spelling == "false" then
        let desc := Json.bool false
        let bid ← emitStep "cat.truth" (.value desc)
        return { binding := bid, kind := .truth, descriptor := desc }
      let some exp ← lookupBinding? spelling
        | throwElab .elaboration s!"unbound identifier '{spelling}'"
      return {
        binding := exp.binding
        kind := .setObject exp.objectId exp.category
        descriptor := refJson exp.binding
      }
  | `(cas_term| $fn:ident($args:cas_term,*)) =>
      let argList := args.getElems
      match fn.getId with
      | .str (.str .anonymous recvSpelling) mName =>
          if let some recv ← elaborateSimpleName? recvSpelling then
            if argList.isEmpty then
              return ← dispatchZeroArgMethod recv mName
            else
              throwElab .elaboration s!"unsupported method '{mName}' with arguments on '{recvSpelling}'"
      | _ => pure ()
      let fnName := fn.getId.toString (escape := false)
      if fnName == "Fin" && argList.size == 1 then
        let some n := extractNat? argList[0]!
          | throwElab .elaboration "Fin(n) requires a natural number"
        let desc := ctorJson "obj.sets.fin" #[Lean.toJson n]
        let bid ← emitStep "cat.sets" (.value desc)
        return { binding := bid, kind := .setObject "obj.sets.fin" "cat.sets", descriptor := desc }
      if fnName == "ZMod" && argList.size == 1 then
        let some n := extractNat? argList[0]!
          | throwElab .elaboration "ZMod(n) requires a natural number"
        let desc := ctorJson "obj.sets.integers_mod" #[Lean.toJson n]
        let bid ← emitStep "cat.sets" (.value desc)
        return { binding := bid, kind := .setObject "obj.sets.integers_mod" "cat.sets", descriptor := desc }
      throwElab .elaboration s!"unsupported constructor application '{fnName}'"
  | `(cas_term| $lhs:cas_term × $rhs:cas_term) =>
      let lv ← elaborateTerm lhs none
      let rv ← elaborateTerm rhs none
      let diagram := ctorJson "pair" #[refJson lv.binding, refJson rv.binding]
      let coneBid ← emitStep "cat.sets" (.call "lim.sets.product" #["cat.sets"] diagram)
      let apexBid ← emitStep "cat.sets" (.project coneBid 0)
      return { binding := apexBid, kind := .setObject "obj.sets.fin" "cat.sets", descriptor := refJson apexBid }
  | `(cas_term| $lhs:cas_term ⊔ $rhs:cas_term) =>
      let lv ← elaborateTerm lhs none
      let rv ← elaborateTerm rhs none
      let diagram := ctorJson "pair" #[refJson lv.binding, refJson rv.binding]
      let coconeBid ← emitStep "cat.sets" (.call "colim.sets.coproduct" #["cat.sets"] diagram)
      let apexBid ← emitStep "cat.sets" (.project coconeBid 0)
      return { binding := apexBid, kind := .setObject "obj.sets.fin" "cat.sets", descriptor := refJson apexBid }
  | `(cas_term| | $inner:cas_term |) =>
      let recv ← elaborateTerm inner none
      match recv.kind with
      | .setObject oid catId =>
          verifyCategoryRouteToSets catId
          let inputs := if oid == "cat.sets" then #["cat.sets"] else #[oid, "cat.sets"]
          let bid ← emitStep "cat.cardinals" (.call "meth.cardinality" inputs (refJson recv.binding))
          return { binding := bid, kind := .cardinal, descriptor := refJson bid }
      | _ => throwElab .elaboration "cardinality/modulus requires a set or complex receiver"
  | `(cas_term| $n:num) =>
      let (rDesc, sDesc) := expectedRing?.getD (defaultIntegerRing, defaultIntegerSet)
      let elemDesc := ctorJson "element" #[sDesc, ctorJson "numeral" #[Lean.toJson n.getNat]]
      let bid ← emitStep "cat.sets" (.value elemDesc)
      return { binding := bid, kind := .element rDesc sDesc, descriptor := elemDesc }
  | `(cas_term| -$_:cas_term)
  | `(cas_term| $_:cas_term + $_:cas_term)
  | `(cas_term| $_:cas_term - $_:cas_term)
  | `(cas_term| $_:cas_term · $_:cas_term)
  | `(cas_term| $_:cas_term * $_:cas_term) =>
      let (rDesc, sDesc) := expectedRing?.getD (defaultIntegerRing, defaultIntegerSet)
      let datum ← elaborateArithmeticDatum stx rDesc
      let elemDesc := ctorJson "element" #[sDesc, datum]
      let bid ← emitStep "cat.sets" (.value elemDesc)
      return { binding := bid, kind := .element rDesc sDesc, descriptor := elemDesc }
  | `(cas_term| $valStx:cas_term in $tyStx:cas_term) =>
      let ringPair ← elaborateRingTarget tyStx
      elaborateTerm valStx (some ringPair)
  | _ =>
      if stx.raw.isOfKind ``casCallZero then
        let recvStx : TSyntax `cas_term := ⟨stx.raw[0]!⟩
        let mName := stx.raw[2]!.getId.toString (escape := false)
        let recv ← elaborateTerm recvStx none
        dispatchZeroArgMethod recv mName
      else
        throwElab .elaboration s!"unsupported term {stx}"

def emitElementEquality (lhsVal rhsVal : ElabValue) (setDesc : Json) : ElabM BindingId := do
  let pairArg := Json.arr #[refJson lhsVal.binding, refJson rhsVal.binding]
  let applyPacket := ctorJson "apply" #[
    Json.str "mor.sets.equality",
    Json.arr #[setDesc],
    ctorJson "mor.sets.equality" #[setDesc],
    ctorJson "obj.sets.fin" #[Lean.toJson (1 : Nat)],
    ctorJson "objectProduct" #[setDesc, setDesc],
    ctorJson "obj.sets.truth_values" #[],
    pairArg
  ]
  emitStep "cat.truth" (.call "mor.sets.equality" #["mor.sets.equality"] applyPacket)

partial def elaborateAssertion (propStx : TSyntax `cas_term) (label : Option String) :
    ElabM Unit := do
  match propStx with
  | `(cas_term| ($inner:cas_term)) => elaborateAssertion inner label
  | `(cas_term| $lhs:cas_term and $rhs:cas_term) =>
      elaborateAssertion lhs label
      elaborateAssertion rhs label
  | `(cas_term| ($eqLhs:cas_term = $eqRhs:cas_term) in $ringStx:cas_term) =>
      let (rDesc, sDesc) ← elaborateRingTarget ringStx
      let lv ← elaborateTerm eqLhs (some (rDesc, sDesc))
      let rv ← elaborateTerm eqRhs (some (rDesc, sDesc))
      let eqBid ← emitElementEquality lv rv sDesc
      discard <| emitStep "cat.truth" (.assertBool eqBid true label)
  | `(cas_term| $eqLhs:cas_term = $rhsTyped:cas_term)
  | `(cas_term| $eqLhs:cas_term is $rhsTyped:cas_term) =>
      match rhsTyped with
      | `(cas_term| $eqRhs:cas_term in $ringStx:cas_term) =>
          let (rDesc, sDesc) ← elaborateRingTarget ringStx
          let lv ← elaborateTerm eqLhs (some (rDesc, sDesc))
          let rv ← elaborateTerm eqRhs (some (rDesc, sDesc))
          let eqBid ← emitElementEquality lv rv sDesc
          discard <| emitStep "cat.truth" (.assertBool eqBid true label)
      | `(cas_term| $n:num) =>
          let lv ← elaborateTerm eqLhs none
          match lv.kind with
          | .cardinal =>
              let cardDesc := ctorJson "finite" #[Lean.toJson n.getNat]
              let rvBid ← emitStep "cat.cardinals" (.value cardDesc)
              discard <| emitStep "cat.truth" (.assertEq lv.binding rvBid label)
          | .element rDesc sDesc =>
              let rv ← elaborateTerm rhsTyped (some (rDesc, sDesc))
              let eqBid ← emitElementEquality lv rv sDesc
              discard <| emitStep "cat.truth" (.assertBool eqBid true label)
          | _ =>
              let rv ← elaborateTerm rhsTyped none
              discard <| emitStep "cat.truth" (.assertEq lv.binding rv.binding label)
      | _ =>
          let lv ← elaborateTerm eqLhs none
          let rv ← elaborateTerm rhsTyped (match lv.kind with | .element r s => some (r, s) | _ => none)
          match lv.kind, rv.kind with
          | .element _ sDesc, .element _ _ =>
              let eqBid ← emitElementEquality lv rv sDesc
              discard <| emitStep "cat.truth" (.assertBool eqBid true label)
          | .decision, .truth =>
              let expected := (rv.descriptor.getBool?.toOption).getD true
              discard <| emitStep "cat.truth" (.assertBool lv.binding expected label)
          | _, _ =>
              discard <| emitStep "cat.truth" (.assertEq lv.binding rv.binding label)
  | _ =>
      let v ← elaborateTerm propStx none
      discard <| emitStep "cat.truth" (.assertBool v.binding true label)

def elaborateStatement (stmt : TSyntax `cas_stmt) (label : Option String) : ElabM Unit := do
  match stmt with
  | `(cas_stmt| let $id:ident := $rhs:cas_term) =>
      let name := id.getId.toString (escape := false)
      let val ← elaborateTerm rhs none
      let (catId, objId) := match val.kind with
        | .setObject oid cid => (cid, oid)
        | .ringObject oid _ _ => ("cat.rings", oid)
        | .element _ _ => ("cat.sets", "element")
        | .cardinal => ("cat.cardinals", "lit.cardinals")
        | .decision | .truth => ("cat.truth", "truth")
      let exp : BindingExport := {
        binding := val.binding
        name := name
        category := catId
        objectId := objId
        descriptor := refJson val.binding
      }
      modify fun ctx => { ctx with stagedExports := ctx.stagedExports.push exp }
  | `(cas_stmt| assert implemented $targetStx:cas_term) =>
      let targetVal ← elaborateTerm targetStx none
      let probeBid ← emitStep "cat.truth" (.implementedProbe targetVal.binding)
      discard <| emitStep "cat.truth" (.assertBool probeBid true label)
  | `(cas_stmt| assert $propStx:cas_term) =>
      elaborateAssertion propStx label
  | _ =>
      throwElab .elaboration s!"unsupported statement {stmt}"

def elaborateCellSource (env : Environment) (catalogue : CatalogueIndex)
    (priorExports : Array BindingExport) (startCounter : Nat) (source : String) :
    Except ElabError AnfProgram := do
  let items ← match parseCasItems env source with
    | .ok parsed => pure parsed
    | .error msg => throw { stratum := .syntaxError, message := msg }
  let initial : ElabContext := {
    env := env
    catalogue := catalogue
    priorExports := priorExports
    nextCounter := startCounter
  }
  let runItems : ElabM Unit := do
    for idx in [:items.size] do
      let item : TSyntax `cas_item := items[idx]!
      match item with
      | `(cas_item| test $tid:ident $_:str : $stmt:cas_stmt) =>
          elaborateStatement stmt (some (tid.getId.toString (escape := false)))
      | `(cas_item| $stmt:cas_stmt) =>
          elaborateStatement stmt none
      | _ => throwElab .syntaxError "unrecognized top-level item"
  let (_, finalCtx) ← runItems.run initial
  return {
    steps := finalCtx.steps
    exports := finalCtx.stagedExports
    nextCounter := finalCtx.nextCounter
  }

end CasElaborator
