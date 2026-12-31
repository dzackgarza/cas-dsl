import Lake
open Lake DSL

package «cas_dsl» where
  version := v!"0.1.0"

require lean_categories from git
  "https://github.com/dzackgarza/lean-categories" @ "c476e9e444e5d4086515e07326d80f72b0a62f3d"

require cas_leaf_contracts from git
  "https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts" @ "8e2b7f9f77caf2fc9863bc9aa4a2905cfc4bf852"

@[default_target]
lean_lib CasElaborator where
  globs := #[.andSubmodules `CasElaborator]
  leanOptions := #[
    ⟨`relaxedAutoImplicit, false⟩]

lean_exe «cas-elaborator» where
  root := `CasElaborator.Main
  supportInterpreter := true
