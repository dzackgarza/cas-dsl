import Lake
open Lake DSL

package «cas_dsl» where
  version := v!"0.1.0"

require lean_categories from git
  "https://github.com/dzackgarza/lean-categories" @ "main"

@[default_target]
lean_lib CasElaborator where
  globs := #[.andSubmodules `CasElaborator]
  leanOptions := #[
    ⟨`relaxedAutoImplicit, false⟩,
    ⟨`maxSynthPendingDepth, (3 : Nat)⟩]

lean_exe «cas-elaborator» where
  root := `CasElaborator.Main
  supportInterpreter := true
