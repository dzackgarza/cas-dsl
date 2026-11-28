module

public import Lean

@[expose] public section

open Lean

namespace CasElaborator

def subscripted? (s : String) : Option (String × Nat) :=
  let digits := "₀₁₂₃₄₅₆₇₈₉".toList
  let chars := s.toList
  let suffix := (chars.reverse.takeWhile digits.contains).reverse
  let base := chars.take (chars.length - suffix.length)
  if suffix.isEmpty || base.isEmpty then none
  else some (String.ofList base, suffix.foldl (fun n c => 10 * n + digits.idxOf c) 0)

declare_syntax_cat cas_term

meta def casAssumeKeyword : Lean.Parser.Parser :=
  Lean.Parser.nonReservedSymbol "assume " true
meta def casContextKeyword : Lean.Parser.Parser :=
  Lean.Parser.nonReservedSymbol "context " true
meta def casInspectKeyword : Lean.Parser.Parser :=
  Lean.Parser.nonReservedSymbol "inspect " true

meta def casStatementStart : Lean.Parser.Parser :=
  (casAssumeKeyword >> Lean.Parser.ident >> Lean.Parser.symbol ":") <|>
  (casContextKeyword >> Lean.Parser.nonReservedSymbol "do" true) <|>
  (casInspectKeyword >> Lean.Parser.nonReservedSymbol "assumptions" true)

meta def casJuxtaposedIdentifier : Lean.Parser.Parser :=
  Lean.Parser.notFollowedBy casStatementStart "source statement" >> Lean.Parser.ident

syntax:max num : cas_term
syntax:max scientific : cas_term
syntax:max ident : cas_term
syntax:max (name := casAtom) ("ℤ" <|> "ℕ" <|> "ℚ" <|> "ℝ" <|> "ℂ") : cas_term
syntax:max "ℵ₀" : cas_term
syntax:max ident noWs "(" cas_term,* ")" : cas_term
syntax:max "(" cas_term ")" : cas_term
syntax:max "|" cas_term "|" : cas_term
syntax:max (name := casCallZero) cas_term:max noWs "." rawIdent noWs "(" ")" : cas_term
syntax:max (name := casCallWith) cas_term:max noWs "." rawIdent noWs "(" cas_term,+ ")" : cas_term
syntax:75 cas_term:76 " ^ " cas_term:75 : cas_term
syntax:70 cas_term:70 " / " cas_term:71 : cas_term
syntax:65 cas_term:65 " × " cas_term:66 : cas_term
syntax:65 cas_term:65 " ⊔ " cas_term:66 : cas_term
syntax:80 cas_term:80 " ∘ " cas_term:81 : cas_term
syntax:65 cas_term:65 " + " cas_term:66 : cas_term
syntax:65 cas_term:65 " - " cas_term:66 : cas_term
syntax:70 cas_term:70 " · " cas_term:71 : cas_term
syntax:75 "-" cas_term:75 : cas_term
syntax:50 cas_term:51 " in " cas_term:51 : cas_term
syntax:max (name := casFormalProof) "proof(" term ")" : cas_term
syntax:50 (name := casInProof) cas_term:51 " in " cas_term:51 " using "
  "(" cas_term,+ ")" : cas_term
syntax:45 cas_term:46 " ⊆ " cas_term:46 : cas_term
syntax:45 cas_term:46 " ∈ " cas_term:46 : cas_term
syntax:35 cas_term:36 " and " cas_term:35 : cas_term
syntax:45 cas_term:46 " ∉ " cas_term:46 : cas_term
syntax:45 cas_term:46 " = " cas_term:46 : cas_term
syntax:45 cas_term:46 " ≤ " cas_term:46 : cas_term
syntax:45 cas_term:46 " < " cas_term:46 : cas_term
syntax:65 cas_term:65 " ∪ " cas_term:66 : cas_term
syntax:70 cas_term:70 " ∩ " cas_term:71 : cas_term
syntax:65 cas_term:65 " \\ " cas_term:66 : cas_term
syntax:65 cas_term:65 " △ " cas_term:66 : cas_term
syntax:max cas_term:max noWs "²" : cas_term
syntax:max cas_term:max noWs "³" : cas_term
syntax:max (name := casScaled) num noWs ident (noWs ("²" <|> "³"))? : cas_term
syntax:max (name := casScaledRoot) num noWs "√" noWs cas_term:max : cas_term
syntax:max "𝒫" noWs "(" cas_term ")" : cas_term
syntax:55 cas_term:56 " → " cas_term:55 : cas_term
syntax:51 ident " ↦ " cas_term:51 : cas_term
syntax:max "{" cas_term,* "}" : cas_term
syntax:max (name := casProgression) "{" sepBy1(cas_term, ", ", ", ", allowTrailingSep) "..." "}" :
  cas_term
syntax:max (name := casMultiples) num noWs ("ℤ" <|> "ℕ" <|> "ℚ" <|> "ℝ" <|> "ℂ") : cas_term
syntax:max "{" ident " ∈ " cas_term " | " cas_term "}" : cas_term
syntax:max "{" cas_term " | " ident " ∈ " cas_term "}" : cas_term
syntax:max "(" cas_term ")" noWs "(" cas_term,* ")" : cas_term
syntax:max (name := casApplication) cas_term:max noWs "(" cas_term,* ")" : cas_term
syntax:max (name := casRing) cas_term:max noWs "[" ident "]" : cas_term
declare_syntax_cat cas_var
syntax ident : cas_var
syntax "..." : cas_var
syntax:max (name := casMvRing) cas_term:max noWs "[" ident "," sepBy1(cas_var, ",") "]" : cas_term
syntax:max (name := casSpec) "Spec " cas_term:max : cas_term
syntax:45 (name := casIs) cas_term:46 " is " cas_term:46 : cas_term
syntax:max "√" noWs cas_term:max : cas_term
syntax:max (name := casMap) "map " cas_term:max " to " cas_term:max : cas_term
syntax:max (name := casPresentationForward) "map " cas_term:max " along " ident : cas_term
syntax:max (name := casPresentationBack) "map " cas_term:max " back " "along " ident : cas_term
syntax:max (name := casFunctorView) "view " cas_term:max " along " ident : cas_term
syntax:max (name := casFunctorViewArgs) "view " cas_term:max " along " ident
  "(" sepBy(cas_term, ",") ")" : cas_term
syntax:max (name := casConstructionMap) "map " cas_term:max " along " ident
  "(" sepBy(cas_term, ",") ")" : cas_term
syntax:max (name := casSelectedLift) "lift(" cas_term ")" " along " ident
  "(" sepBy(cas_term, ",") ")" " with " cas_term:max " using " cas_term:max : cas_term
syntax:max (name := casLiftFactor) "factor(" cas_term ")" " through " cas_term:max
  " with " cas_term:max " using " cas_term:max : cas_term
syntax:max (name := casCompositeLift) "composite_lift(" cas_term ")" : cas_term
syntax:max (name := casCellComponent) "component(" ident "(" sepBy(cas_term, ",") ")"
  "," cas_term "," "[" ident,* "]" ")" : cas_term
syntax:max (name := casCellComponentInverse) "inverse_component(" ident
  "(" sepBy(cas_term, ",") ")" "," cas_term "," "[" ident,* "]" ")" : cas_term
syntax:max (name := casSelectedPresentation) "presentation(" ident
  "(" sepBy(cas_term, ",") ")" ")" : cas_term
syntax:max (name := casSelectedPresentationInverse) "inverse_presentation(" ident
  "(" sepBy(cas_term, ",") ")" ")" : cas_term
syntax:max (name := casSelectedBinder) "binder(" ident
  "(" sepBy(cas_term, ",") ")" "," cas_term ")" : cas_term
syntax:max (name := casCoefficient) "(" cas_term ")" noWs ident (noWs ("²" <|> "³"))? : cas_term
syntax:70 (name := casActed) cas_term:71 casJuxtaposedIdentifier : cas_term
syntax:70 (name := casTimes) cas_term:70 " * " cas_term:71 : cas_term
syntax:70 (name := casAction) cas_term:70 " • " cas_term:71 : cas_term
syntax:max (name := casTuple) "(" cas_term ", " cas_term,+ ")" : cas_term
syntax:51 (name := casPatternLambda) "(" cas_term ", " cas_term,+ ")" " ↦ " cas_term:51 : cas_term
syntax:max (name := casMatrix) "[" sepBy1(sepBy1(cas_term, ", "), "; ") "]" : cas_term
syntax:60 (name := casBig) ("∑" <|> "∏") "_{" ident " ∈ " cas_term "} " cas_term:60 : cas_term
syntax:60 (name := casLimit) "lim_{" ident " → " cas_term "} " cas_term:60 : cas_term
syntax:max (name := casInfinity) "∞" : cas_term
syntax:60 (name := casDefinite) "∫_{" cas_term "}^{" cas_term "} " cas_term:71 ident : cas_term
syntax:max (name := casSeries) cas_term:max noWs "[" noWs "[" ident "]" noWs "]" : cas_term
syntax:max (name := casInverse) cas_term:max noWs "⁻¹" (noWs "(" cas_term,* ")")? : cas_term
syntax:max (name := casUnits) cas_term:max noWs "ˣ" : cas_term
syntax:max (name := casNonzero) cas_term:max " ∖ " num : cas_term
syntax:max (name := casFiniteSubsets) "𝒫_fin" noWs "(" cas_term ")" : cas_term
syntax:max (name := casDomainAtom) ("C^∞" <|> "ℕ⁺" <|> "ℙ") : cas_term
syntax:max (name := casCoefficientOf) "[" cas_term "]" noWs cas_term:max : cas_term
syntax:60 (name := casIntegral) "∫ " cas_term:60 : cas_term

declare_syntax_cat cas_pair
syntax cas_term:51 " ↦ " cas_term:51 : cas_pair
syntax:40 "{" cas_pair,* "}" " : " cas_term:51 : cas_term

declare_syntax_cat cas_stmt
declare_syntax_cat cas_item
syntax (name := casAbstractDeclaration) "let " ident " ∈ " cas_term : cas_stmt
syntax (name := casAbstractInDeclaration) "let " ident " in " cas_term : cas_stmt
syntax (name := casHypothesis) casAssumeKeyword ident " : " cas_term : cas_stmt
syntax (name := casContextBlock) casContextKeyword &"do" ppLine cas_item* &"end" : cas_stmt
syntax (name := casAssumptionInspection) casInspectKeyword &"assumptions" : cas_stmt
syntax (name := casProvedAssertion) (priority := 999)
  "assert " cas_term " using " "(" cas_term ")" : cas_stmt
syntax "let " ident " := " cas_term : cas_stmt
syntax "let " ident " : " cas_term " := " cas_term : cas_stmt
syntax (name := casLetPattern) "let " ident noWs "(" cas_term ")" " := " cas_term : cas_stmt
syntax (name := casLetArgs) "let " ident noWs "(" ident ", " ident,+ ")" " := " cas_term : cas_stmt
syntax (priority := high) "assert " &"implemented " cas_term : cas_stmt
syntax "assert " cas_term : cas_stmt

syntax "test " ident str ": " cas_stmt : cas_item
syntax cas_stmt : cas_item

declare_syntax_cat cas_file
syntax cas_item* : cas_file

def parseCasItems (env : Environment) (source : String) : Except String (Array (TSyntax `cas_item)) := do
  let stx ← Lean.Parser.runParserCategory env `cas_file source "<cas>"
  return stx.getArgs[0]!.getArgs.map (⟨·⟩)

end CasElaborator
