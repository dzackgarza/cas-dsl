import Lake
open Lake DSL

package «cas_dsl» where
  version := v!"0.1.0"

require lean_categories from git
  "https://github.com/dzackgarza/lean-categories" @ "79c8765956202a611dd519f12820ffb7ae82d5ee"

require cas_leaf_contracts from git
  "https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts" @ "891460982693caaafcecc61059e03d1440166b63"

@[default_target]
lean_lib CasElaborator where
  globs := #[.andSubmodules `CasElaborator]
  leanOptions := #[
    ⟨`relaxedAutoImplicit, false⟩]

lean_exe «cas-elaborator» where
  root := `CasElaborator.Main
  supportInterpreter := true
