module

public import CasElaborator.Anf
public import CasElaborator.Catalogue

@[expose] public section

namespace CasElaborator

structure ResolvedRoute where
  steps : Array String
  witnessCell : Option String := none
  deriving Repr, Inhabited

def stripCommonPrefixSuffix (left right : Array String) : Array String × Array String := Id.run do
  let mut pfx := 0
  let minLen := Nat.min left.size right.size
  while pfx < minLen && left[pfx]! == right[pfx]! do
    pfx := pfx + 1
  let mut sfx := 0
  while pfx + sfx < left.size && pfx + sfx < right.size &&
      left[left.size - 1 - sfx]! == right[right.size - 1 - sfx]! do
    sfx := sfx + 1
  return (left.extract pfx (left.size - sfx), right.extract pfx (right.size - sfx))

def matchingCells (idx : CatalogueIndex) (left right : Array String) : Array CellInfo :=
  let (coreL, coreR) := stripCommonPrefixSuffix left right
  idx.cells.filter fun cell =>
    (cell.left == coreL && cell.right == coreR) ||
    (cell.invertible && cell.left == coreR && cell.right == coreL)

partial def simpleStructuralRoutes (idx : CatalogueIndex)
    (currentExpr targetExpr : String) (visited : Array String) (fuel : Nat) :
    Array (Array String) :=
  if fuel == 0 then #[]
  else if currentExpr == targetExpr then #[#[]]
  else
    let outgoing := idx.structuralEdges.filter fun e => e.sourceExpr == currentExpr
    outgoing.flatMap fun e =>
      if visited.contains e.targetExpr then #[]
      else
        let tails := simpleStructuralRoutes idx e.targetExpr targetExpr (visited.push e.targetExpr) (fuel - 1)
        tails.map fun tail => #[e.stepToken] ++ tail

def resolveUniqueOrAgreedRoute (idx : CatalogueIndex) (sourceExpr targetExpr : String) :
    Except ElabError ResolvedRoute := do
  if sourceExpr == targetExpr then
    return { steps := #[] }
  let candidates := simpleStructuralRoutes idx sourceExpr targetExpr #[sourceExpr] 12
  if candidates.isEmpty then
    throw {
      stratum := .elaboration
      message := s!"no structural route from {sourceExpr} to {targetExpr}"
    }
  if candidates.size == 1 then
    return { steps := candidates[0]! }
  else
    let primary := candidates[0]!
    let mut cellUsed : Option String := none
    for i in [1:candidates.size] do
      let alt := candidates[i]!
      if alt == primary then
        continue
      let witnesses := matchingCells idx primary alt
      if witnesses.isEmpty then
        throw {
          stratum := .ambiguousRoute
          message := s!"ambiguous unagreed structural routes ({candidates.size} paths) between {sourceExpr} and {targetExpr}"
        }
      if witnesses.size > 1 then
        throw {
          stratum := .ambiguousRoute
          message := s!"competing comparison cells ({witnesses.size}) between {sourceExpr} and {targetExpr}"
        }
      cellUsed := some witnesses[0]!.id
    return { steps := primary, witnessCell := cellUsed }

def runUnagreedDiamondProbe (baseIdx : CatalogueIndex) : Except ElabError ResolvedRoute :=
  let src := "CasCatalogue.CategoryExpr.atom { raw := \"cat.probe.diamond_src\" }"
  let dst := "CasCatalogue.CategoryExpr.atom { raw := \"cat.sets\" }"
  let e1 : StructuralEdgeInfo := {
    stepToken := "functor:fun.probe.left_forget"
    sourceExpr := src
    targetExpr := dst
  }
  let e2 : StructuralEdgeInfo := {
    stepToken := "functor:fun.probe.right_forget"
    sourceExpr := src
    targetExpr := dst
  }
  let probeIdx : CatalogueIndex := {
    baseIdx with
    structuralEdges := baseIdx.structuralEdges ++ #[e1, e2]
  }
  resolveUniqueOrAgreedRoute probeIdx src dst

end CasElaborator
