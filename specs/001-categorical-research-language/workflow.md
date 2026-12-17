# Task-by-task workflow: Categorical Mathematical Research Language

The workflow has two parts:

- **The procedure for one unit** is the numbered list under [Shared workflow](../../AGENTS.md#shared-workflow) in AGENTS.md, which applies the [shared Spec Kit runbook](https://github.com/dzackgarza/ai/blob/main/spec-kit/workflows/README.md) to this repository.
- **The order of units** is the list order of [tasks.md](tasks.md), subject to the prerequisites of each record. tasks.md is the authority for every task record, unit, order and local prerequisite; its preamble states the roles, the acceptance authorship and the checks of a unit.

The tables below are a derived view of tasks.md. `python3 scripts/check_task_document.py --write` generates them from tasks.md, the version rows of [category-versions.md](category-versions.md) and the task sections of [quickstart.md](quickstart.md), and `just check-projections` rejects a stale copy.

<!-- derived-task-view:start -->

## Units in list order

Generated from tasks.md; do not edit by hand. *#* is the `order` of the record. *Scope* is the category version that the task delivers or extends, else its owning issue, else its section of [quickstart.md](quickstart.md). *After* lists the local prerequisites; prerequisites at other repositories are in the description and in [owner-tasks.md](owner-tasks.md). A struck task is complete.

### M0: public source APIs and target constructors

| # | Task | Unit | Scope | After | Requirements | Focused check |
|---:|---|---|---|---|---|---|
| 0 | T160 | 1 | [quickstart](quickstart.md#t160) | — | FR-003, FR-005, FR-009, FR-015, SC-007 | `lake env lean tests/checked/CoreInterfaces.lean` |
| 1 | T161 | 2 | [quickstart](quickstart.md#t161) | T160 | FR-003, FR-005, FR-009, FR-015, SC-007 | `lake env lean tests/checked/CoreAdmission.lean` |
| 2 | T162 | 3 | [quickstart](quickstart.md#t162) | T161 | FR-003, FR-005, FR-009, FR-015, SC-007 | `lake env lean --run tests/checked/CoreInvocation.lean` |

### M1: generic evaluation and genuine minimal leaves

| # | Task | Unit | Scope | After | Requirements | Focused check |
|---:|---|---|---|---|---|---|
| 3 | T163 | 4 | [quickstart](quickstart.md#t163) | T161, T162 | FR-003, FR-005, FR-009, FR-015, SC-007 | `lake env lean --run tests/checked/CoreTransport.lean C04` |
| 4 | T164 | 5 | [quickstart](quickstart.md#t164) | T163 | FR-003, FR-005, FR-009, FR-015, SC-007 | `lake env lean --run tests/checked/CoreTransport.lean C06` |

### M2: actual functorial transport and public composition

| # | Task | Unit | Scope | After | Requirements | Focused check |
|---:|---|---|---|---|---|---|
| 5 | T165 | 6 | [quickstart](quickstart.md#t165) | T164 | FR-003, FR-005, FR-009, FR-015, SC-007 | `lake env lean --run tests/checked/CoreTransport.lean C02` |
| 6 | T166 | 7 | [quickstart](quickstart.md#t166) | T165 | FR-003, FR-005, FR-009, FR-015, SC-007 | `lake env lean --run tests/checked/CoreTransport.lean C14` |
| 7 | T167 | 8 | [quickstart](quickstart.md#t167) | T165, T166 | FR-003, FR-005, FR-009, FR-015, SC-007 | `lake env lean --run tests/checked/CoreTransport.lean C05` |
| 8 | T168 | 9 | [quickstart](quickstart.md#t168) | T166, T167 | FR-003, FR-005, FR-009, FR-015, SC-007 | `just test-file tests/core-transport/C05.cas` |

### M3: independent extension, replacement and complete core exit

| # | Task | Unit | Scope | After | Requirements | Focused check |
|---:|---|---|---|---|---|---|
| 9 | T180 | independent-C11-source | [quickstart](quickstart.md#t180-independent-c11-source-publication) | T168 | FR-003, FR-005, FR-009, FR-015, SC-007 | `just test-file tests/core-transport/C11.cas` |
| 10 | T169 | 10 | [quickstart](quickstart.md#t169) | T168, T180 | FR-003, FR-005, FR-009, FR-015, SC-007 | `lake env lean --run tests/checked/CoreTransport.lean C10` |
| 11 | T170 | 11 | [quickstart](quickstart.md#t170) | T168 | FR-003, FR-005, FR-009, FR-015, SC-007 | `lake env lean --run tests/checked/CoreTransport.lean C13.retained-map` |
| 12 | T179 | current-consumer | [quickstart](quickstart.md#t179) | T168, T180 | FR-003, FR-005, FR-009, FR-015, SC-007 | `just test-file tests/core-transport/C11.cas` |
| 13 | T171 | 12 | [quickstart](quickstart.md#t171) | T163, T164, T165, T166, T167, T168, T179 | FR-003, FR-005, FR-009, FR-011, FR-015, SC-007 | `just test-file tests/core-transport/C02.cas` |
| 14 | T182 | final-base-freeze | [quickstart](quickstart.md#t182t184) | T180, T169, T170, T179, T171 | FR-003, FR-005, FR-009, FR-015, SC-007 | `lake env lean --run tests/checked/CoreTransport.lean C15` |
| 15 | T183 | independent-final-core-source | [quickstart](quickstart.md#t182t184) | T182 | FR-003, FR-005, FR-009, FR-015, SC-007 | `lake env lean --run tests/checked/CoreTransport.lean source-check C16` |
| 16 | T184 | independently-chosen-final-core-integration | [quickstart](quickstart.md#t182t184) | T182, T183 | FR-003, FR-005, FR-009, FR-015, SC-007 | `lake env lean --run tests/checked/CoreTransport.lean C16` |
| 17 | T172 | 13 | [quickstart](quickstart.md#t172) | T160, T161, T162, T163, T164, T165, T166, T167, T168, T180, T169, T170, T179, T171, T182, T183, T184 | FR-003, FR-005, FR-009, FR-015, SC-007 | `lake env lean --run tests/checked/CoreTransport.lean C05` |

### Decisions after the core gate

| # | Task | Unit | Scope | After | Requirements | Focused check |
|---:|---|---|---|---|---|---|
| 18 | T189 | generative-interface-decisions | [#27](https://github.com/dzackgarza/cas-dsl/issues/27) | T172 | FR-004, FR-005, FR-006, FR-009 | the acceptance |
| 19 | T188 | prior-sage-dsl-comparison | [#17](https://github.com/dzackgarza/cas-dsl/issues/17) | T172 | FR-001, FR-010, SC-005 | the acceptance |

### M4 prerequisite interfaces

| # | Task | Unit | Scope | After | Requirements | Focused check |
|---:|---|---|---|---|---|---|
| 20 | T174 | primitive-mono | [quickstart](quickstart.md#t174) | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean --run tests/checked/FiniteMonoInterfaces.lean` |
| 21 | T175 | primitive-factors | [quickstart](quickstart.md#t175) | T172, T174 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean --run tests/checked/FiniteFactorInterfaces.lean` |

### M4: Finite mathematical interface

| # | Task | Unit | Scope | After | Requirements | Focused check |
|---:|---|---|---|---|---|---|
| 22 | T004 | 14 | `cat.sets@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/SetsV0.lean` |
| 23 | T057 | 15 | `cat.arrows_sets@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/ArrowsSetsV0.lean` |
| 24 | T013 | 16 | `cat.subobjects_sets@0` | T172, T174, T175 | FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009 | `lake env lean tests/checked/CategoryVersions/SubobjectsSetsV0.lean` |
| 25 | T058 | 17 | `cat.core_subobjects_sets@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/CoreSubobjectsSetsV0.lean` |
| 26 | T059 | 18 | `cat.subsets.point_predicates@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/SubsetsPointPredicatesV0.lean` |
| 27 | T060 | 19 | `cat.subsets.subset_predicates@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/SubsetsSubsetPredicatesV0.lean` |
| 28 | T005 | 20 | `cat.core_sets@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/CoreSetsV0.lean` |
| 29 | T006 | 21 | `cat.cardinals@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/CardinalsV0.lean` |
| 30 | T007 | 22 | `cat.sets@1` | T172, T174, T175, T004, T057, T013 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/SetsV1.lean` |
| 31 | T011 | 23 | `cat.finite_sets@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/FiniteSetsV0.lean` |
| 32 | T014 | 24 | `cat.boolean_algebras@0` | T172 | FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009 | `lake env lean tests/checked/CategoryVersions/BooleanAlgebrasV0.lean` |
| 33 | T127 | 25 | `cat.slice_sets@0` | T172, T174, T175 | FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009 | `lake env lean tests/checked/CategoryVersions/SliceSetsV0.lean` |
| 34 | T128 | 26 | `cat.coslice_sets@0` | T172 | FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009 | `lake env lean tests/checked/CategoryVersions/CosliceSetsV0.lean` |
| 35 | T129 | 27 | `cat.pointed_sets@0` | T172 | FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009 | `lake env lean tests/checked/CategoryVersions/PointedSetsV0.lean` |
| 36 | T130 | 28 | `cat.endofunctors_sets@0` | T172 | FR-001, FR-003, FR-004, FR-005, FR-006, FR-009, FR-010 | `lake env lean tests/checked/CategoryVersions/EndofunctorsSetsV0.lean` |
| 37 | T156 | 29 | `MonoSets@0` | T172 | FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009 | `lake env lean tests/checked/CategoryVersions/MonoSetsV0.lean` |
| 38 | T131 | 30 | `cat.well_ordered_sets@0` | T172 | FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009 | `lake env lean tests/checked/CategoryVersions/WellOrderedSetsV0.lean` |
| 39 | T132 | 31 | `cat.core_well_ordered_sets@0` | T172 | FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009 | `lake env lean tests/checked/CategoryVersions/CoreWellOrderedSetsV0.lean` |
| 40 | T133 | 32 | `cat.enumerated_monotone_sets@0` | T172 | FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009 | `lake env lean tests/checked/CategoryVersions/EnumeratedMonotoneSetsV0.lean` |
| 41 | T134 | 33 | `cat.ordinals@0` | T172 | FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009 | `lake env lean tests/checked/CategoryVersions/OrdinalsV0.lean` |
| 42 | T135 | 34 | `Quotients(Sets)@0` | T172, T174, T175 | FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009 | `lake env lean tests/checked/CategoryVersions/QuotientsSetsV0.lean` |
| 43 | T136 | 35 | `Top@0` | T172 | FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009 | `lake env lean tests/checked/CategoryVersions/TopologicalSpacesV0.lean` |

### M5: Broad elementary algebra and named carriers

| # | Task | Unit | Scope | After | Requirements | Focused check |
|---:|---|---|---|---|---|---|
| 44 | T010 | 36 | `cat.sets@2` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/SetsV2.lean` |
| 45 | T159 | 37 | `cat.endofunctors_sets@1` | T172 | FR-001, FR-003, FR-004, FR-005, FR-006, FR-009, FR-010 | `lake env lean tests/checked/CategoryVersions/EndofunctorsSetsV1.lean` |
| 46 | T008 | 38 | `cat.cardinals@1` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/CardinalsV1.lean` |
| 47 | T009 | 39 | `cat.cardinalities@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/CardinalitiesV0.lean` |
| 48 | T061 | 40 | `cat.countable_sets@0` | T172 | FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009 | `lake env lean tests/checked/CategoryVersions/CountableSetsV0.lean` |
| 49 | T158 | 41 | `cat.countable_sets@1` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009, FR-014 | `lake env lean tests/checked/CategoryVersions/CountableSetsV1.lean` |
| 50 | T062 | 42 | `cat.enumerated_sets@0` | T172 | FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009 | `lake env lean tests/checked/CategoryVersions/EnumeratedSetsV0.lean` |
| 51 | T015 | 43 | `cat.partial_orders@0` | T172 | FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009 | `lake env lean tests/checked/CategoryVersions/PartialOrdersV0.lean` |
| 52 | T016 | 44 | `cat.linear_orders@0` | T172 | FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009 | `lake env lean tests/checked/CategoryVersions/LinearOrdersV0.lean` |
| 53 | T070 | 45 | `cat.finite_sets@1` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/FiniteSetsV1.lean` |
| 54 | T012 | 46 | `cat.core_sets@1` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/CoreSetsV1.lean` |
| 55 | T069 | 47 | `cat.subobjects_sets@1` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/SubobjectsSetsV1.lean` |
| 56 | T017 | 48 | `cat.magmas@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/MagmasV0.lean` |
| 57 | T018 | 49 | `cat.semigroups@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/SemigroupsV0.lean` |
| 58 | T019 | 50 | `cat.monoids@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/MonoidsV0.lean` |
| 59 | T020 | 51 | `cat.groups@0` | T172 | FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009 | `lake env lean tests/checked/CategoryVersions/GroupsV0.lean` |
| 60 | T157 | 52 | `AbelianGroups@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/AbelianGroupsV0.lean` |
| 61 | T021 | 53 | `cat.additive_magmas@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/AdditiveMagmasV0.lean` |
| 62 | T022 | 54 | `cat.additive_semigroups@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/AdditiveSemigroupsV0.lean` |
| 63 | T023 | 55 | `cat.additive_monoids@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/AdditiveMonoidsV0.lean` |
| 64 | T024 | 56 | `cat.additive_groups@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/AdditiveGroupsV0.lean` |
| 65 | T025 | 57 | `cat.additive_commutative_monoids@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/AdditiveCommutativeMonoidsV0.lean` |
| 66 | T026 | 58 | `cat.semirings@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/SemiringsV0.lean` |
| 67 | T027 | 59 | `cat.rings@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/RingsV0.lean` |
| 68 | T028 | 60 | `cat.commutative_monoids@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/CommutativeMonoidsV0.lean` |
| 69 | T029 | 61 | `cat.commutative_rings@0` | T172 | FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009 | `lake env lean tests/checked/CategoryVersions/CommutativeRingsV0.lean` |
| 70 | T030 | 62 | `cat.fields@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/FieldsV0.lean` |
| 71 | T043 | 63 | `cat.rings@1` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/RingsV1.lean` |
| 72 | T044 | 64 | `cat.commutative_rings@1` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/CommutativeRingsV1.lean` |
| 73 | T032 | 65 | `cat.sets@3` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/SetsV3.lean` |
| 74 | T045 | 66 | `cat.algebras@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/AlgebrasV0.lean` |
| 75 | T071 | 67 | `cat.fields@1` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/FieldsV1.lean` |
| 76 | T033 | 68 | `cat.modules_r@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/ModulesRV0.lean` |
| 77 | T034 | 69 | `cat.modules_total@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/ModulesTotalV0.lean` |
| 78 | T065 | 70 | `cat.module_points@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/ModulePointsV0.lean` |
| 79 | T038 | 71 | `cat.core_modules_r@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/CoreModulesRV0.lean` |
| 80 | T063 | 72 | `cat.ideals_r@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009, FR-013 | `lake env lean tests/checked/CategoryVersions/IdealsRV0.lean` |
| 81 | T097 | 73 | `cat.free_cover_indexed@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009, FR-013 | `lake env lean tests/checked/CategoryVersions/FreeCoverIndexedV0.lean` |
| 82 | T098 | 74 | `cat.free_cover@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/FreeCoverV0.lean` |
| 83 | T035 | 75 | `cat.arrows_modules_r@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/ArrowsModulesRV0.lean` |
| 84 | T036 | 76 | `cat.subobjects_modules_r@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/SubobjectsModulesRV0.lean` |
| 85 | T037 | 77 | `cat.core_subobjects_modules_r@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/CoreSubobjectsModulesRV0.lean` |
| 86 | T064 | 78 | `cat.quotients_modules_r@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/QuotientsModulesRV0.lean` |
| 87 | T154 | 79 | `CyclicModules(R)@0` | T172 | FR-001, FR-003, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/CyclicModulesV0.lean` |
| 88 | T031 | 80 | `cat.core_groups@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/CoreGroupsV0.lean` |
| 89 | T067 | 81 | `cat.arrows_groups@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/ArrowsGroupsV0.lean` |
| 90 | T068 | 82 | `cat.subobjects_groups@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/SubobjectsGroupsV0.lean` |
| 91 | T079 | 83 | `cat.core_sets@2` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/CoreSetsV2.lean` |
| 92 | T088 | 84 | `cat.partial_orders@1` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/PartialOrdersV1.lean` |
| 93 | T085 | 85 | `cat.linear_orders@1` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/LinearOrdersV1.lean` |
| 94 | T073 | 86 | `cat.arrows_modules_r@1` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/ArrowsModulesRV1.lean` |
| 95 | T100 | 87 | `cat.based_module@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/BasedModuleV0.lean` |
| 96 | T099 | 88 | `cat.based_module_indexed@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/BasedModuleIndexedV0.lean` |
| 97 | T102 | 89 | `cat.coord@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/CoordV0.lean` |
| 98 | T101 | 90 | `cat.coord_indexed@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/CoordIndexedV0.lean` |
| 99 | T078 | 91 | `cat.core_modules_r@1` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009, FR-013 | `lake env lean tests/checked/CategoryVersions/CoreModulesRV1.lean` |
| 100 | T104 | 92 | `cat.finitelygeneratedmodules@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/FinitelyGeneratedModulesV0.lean` |
| 101 | T105 | 93 | `cat.finiterankmodules@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009, FR-013 | `lake env lean tests/checked/CategoryVersions/FiniteRankModulesV0.lean` |
| 102 | T111 | 94 | `cat.free_cover@1` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/FreeCoverV1.lean` |
| 103 | T110 | 95 | `cat.free_cover_indexed@1` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/FreeCoverIndexedV1.lean` |
| 104 | T103 | 96 | `cat.freemodules@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/FreeModulesV0.lean` |
| 105 | T087 | 97 | `cat.modules_r@1` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/ModulesRV1.lean` |
| 106 | T118 | 98 | `cat.modules_total@1` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/ModulesTotalV1.lean` |
| 107 | T089 | 99 | `cat.quotients_modules_r@1` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/QuotientsModulesRV1.lean` |
| 108 | T093 | 100 | `cat.subobjects_modules_r@1` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/SubobjectsModulesRV1.lean` |
| 109 | T137 | 101 | `cat.core_pointed_sets@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/CorePointedSetsV0.lean` |
| 110 | T138 | 102 | `cat.magmaswithtwooperations@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/MagmasWithTwoOperationsV0.lean` |
| 111 | T139 | 103 | `cat.division_rings@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/DivisionRingsV0.lean` |
| 112 | T140 | 104 | `cat.modules_over_rings_ext@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/ModulesOverRingsExtV0.lean` |
| 113 | T141 | 105 | `cat.torsion_free_modules@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/TorsionFreeModulesV0.lean` |
| 114 | T142 | 106 | `Fun(BG,Sets)@0` | T172 | FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009 | `lake env lean tests/checked/CategoryVersions/GroupActionsSetsV0.lean` |
| 115 | T155 | 107 | `Torsors(G)@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/TorsorsV0.lean` |
| 116 | T143 | 108 | `AlgAss(R)@0` | T172 | FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009 | `lake env lean tests/checked/CategoryVersions/AssociativeUnitalAlgebrasV0.lean` |
| 117 | T144 | 109 | `Bialg(R)@0` | T172 | FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009 | `lake env lean tests/checked/CategoryVersions/BialgebrasAndHopfAlgebrasV0.lean` |
| 118 | T145 | 110 | `Bimod(R,S)@0` | T172 | FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009 | `lake env lean tests/checked/CategoryVersions/BimodulesV0.lean` |
| 119 | T146 | 111 | `Graded(Mod_R)@0` | T172 | FR-001, FR-003, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/GradedModulesV0.lean` |
| 120 | T147 | 112 | `Filtered(Mod_R)@0` | T172 | FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009 | `lake env lean tests/checked/CategoryVersions/FilteredModulesV0.lean` |
| 121 | T148 | 113 | `Super(Mod_R)@0` | T172 | FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009 | `lake env lean tests/checked/CategoryVersions/SuperModulesV0.lean` |
| 122 | T149 | 114 | `Ch(Mod_R)@0` | T172 | FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009, FR-012 | `lake env lean tests/checked/CategoryVersions/ComplexesModulesV0.lean` |
| 123 | T150 | 115 | `Fun(BG,Mod_R)@0` | T172 | FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009 | `lake env lean tests/checked/CategoryVersions/GroupModulesV0.lean` |

### M6: Algebraic and symbolic spike recovery

| # | Task | Unit | Scope | After | Requirements | Focused check |
|---:|---|---|---|---|---|---|
| 124 | T046 | 116 | `cat.schemes@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/SchemesV0.lean` |
| 125 | T047 | 117 | `cat.schemes_over_ring@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/SchemesOverRingV0.lean` |
| 126 | T048 | 118 | `cat.sets@4` | T172 | FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009, FR-010 | `lake env lean tests/checked/CategoryVersions/SetsV4.lean` |
| 127 | T049 | 119 | `cat.hausdorff_topological_commutative_monoids@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/HausdorffTopologicalCommutativeMonoidsV0.lean` |
| 128 | T090 | 120 | `cat.rings@2` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/RingsV2.lean` |
| 129 | T091 | 121 | `cat.sets@5` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/SetsV5.lean` |
| 130 | T076 | 122 | `cat.boolean_algebras@1` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/BooleanAlgebrasV1.lean` |
| 131 | T077 | 123 | `cat.commutative_rings@2` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/CommutativeRingsV2.lean` |
| 132 | T080 | 124 | `cat.core_subobjects_modules_r@1` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/CoreSubobjectsModulesRV1.lean` |
| 133 | T081 | 125 | `cat.core_subobjects_sets@1` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/CoreSubobjectsSetsV1.lean` |
| 134 | T082 | 126 | `cat.enumerated_sets@1` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/EnumeratedSetsV1.lean` |
| 135 | T083 | 127 | `cat.fields@2` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/FieldsV2.lean` |
| 136 | T086 | 128 | `cat.module_points@1` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/ModulePointsV1.lean` |
| 137 | T050 | 129 | `cat.rings@3` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/RingsV3.lean` |
| 138 | T051 | 130 | `cat.sets@6` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/SetsV6.lean` |
| 139 | T094 | 131 | `cat.subobjects_sets@2` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/SubobjectsSetsV2.lean` |
| 140 | T095 | 132 | `cat.subsets.point_predicates@1` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/SubsetsPointPredicatesV1.lean` |
| 141 | T096 | 133 | `cat.subsets.subset_predicates@1` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/SubsetsSubsetPredicatesV1.lean` |
| 142 | T151 | 134 | `MetricSpaces@0` | T172 | FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009 | `lake env lean tests/checked/CategoryVersions/MetricSpacesV0.lean` |

### M7: Formed and lattice mathematics

| # | Task | Unit | Scope | After | Requirements | Focused check |
|---:|---|---|---|---|---|---|
| 143 | T039 | 135 | `cat.bil_wform@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/BilWformV0.lean` |
| 144 | T040 | 136 | `cat.bilin_module@0` | T172 | FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009 | `lake env lean tests/checked/CategoryVersions/BilinModuleV0.lean` |
| 145 | T041 | 137 | `cat.arrows_bilin_module@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/ArrowsBilinModuleV0.lean` |
| 146 | T066 | 138 | `cat.subobjects_bilin_module@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/SubobjectsBilinModuleV0.lean` |
| 147 | T042 | 139 | `cat.integral_lattice@0` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/IntegralLatticeV0.lean` |
| 148 | T074 | 140 | `cat.bil_wform@1` | T172 | FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009 | `lake env lean tests/checked/CategoryVersions/BilWformV1.lean` |
| 149 | T075 | 141 | `cat.bilin_module@1` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/BilinModuleV1.lean` |
| 150 | T072 | 142 | `cat.arrows_bilin_module@1` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/ArrowsBilinModuleV1.lean` |
| 151 | T092 | 143 | `cat.subobjects_bilin_module@1` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/SubobjectsBilinModuleV1.lean` |
| 152 | T084 | 144 | `cat.integral_lattice@1` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/IntegralLatticeV1.lean` |

### M8: Research-consumer dependencies

| # | Task | Unit | Scope | After | Requirements | Focused check |
|---:|---|---|---|---|---|---|
| 153 | T106 | 145 | `cat.groups@1` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/GroupsV1.lean` |
| 154 | T107 | 146 | `cat.core_groups@1` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/CoreGroupsV1.lean` |
| 155 | T108 | 147 | `cat.subobjects_groups@1` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/SubobjectsGroupsV1.lean` |
| 156 | T109 | 148 | `cat.ideals_r@1` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/IdealsRV1.lean` |
| 157 | T112 | 149 | `cat.algebras@1` | T172 | FR-001, FR-003, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/AlgebrasV1.lean` |
| 158 | T113 | 150 | `cat.schemes@1` | T172 | FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009 | `lake env lean tests/checked/CategoryVersions/SchemesV1.lean` |
| 159 | T114 | 151 | `cat.schemes_over_ring@1` | T172 | FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009 | `lake env lean tests/checked/CategoryVersions/SchemesOverRingV1.lean` |
| 160 | T115 | 152 | `cat.integral_lattice@2` | T172 | FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009, FR-010 | `lake env lean tests/checked/CategoryVersions/IntegralLatticeV2.lean` |
| 161 | T116 | 153 | `cat.commutative_rings@3` | T172 | FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009 | `lake env lean tests/checked/CategoryVersions/CommutativeRingsV3.lean` |
| 162 | T117 | 154 | `cat.modules_r@2` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/ModulesRV2.lean` |
| 163 | T119 | 155 | `cat.arrows_modules_r@2` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/ArrowsModulesRV2.lean` |
| 164 | T120 | 156 | `cat.subobjects_modules_r@2` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/SubobjectsModulesRV2.lean` |
| 165 | T121 | 157 | `cat.core_modules_r@2` | T172 | FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009 | `lake env lean tests/checked/CategoryVersions/CoreModulesRV2.lean` |
| 166 | T122 | 158 | `cat.bilin_module@2` | T172 | FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009 | `lake env lean tests/checked/CategoryVersions/BilinModuleV2.lean` |
| 167 | T123 | 159 | `cat.arrows_bilin_module@2` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/ArrowsBilinModuleV2.lean` |
| 168 | T124 | 160 | `cat.arrows_groups@1` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/ArrowsGroupsV1.lean` |
| 169 | T125 | 161 | `cat.quotients_modules_r@2` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/QuotientsModulesRV2.lean` |
| 170 | T126 | 162 | `cat.subobjects_bilin_module@2` | T172 | FR-001, FR-004, FR-005, FR-006, FR-009 | `lake env lean tests/checked/CategoryVersions/SubobjectsBilinModuleV2.lean` |

### Complete product acceptance

| # | Task | Unit | Scope | After | Requirements | Focused check |
|---:|---|---|---|---|---|---|
| 171 | T052 | 163 | [quickstart](quickstart.md#t052) | T172 | SC-001 | `just test-file tests/acceptance/sets.cas` |
| 172 | T053 | 164 | [quickstart](quickstart.md#t053) | T172 | SC-002 | `just test-file tests/acceptance/lattices.cas` |
| 173 | T054 | 165 | [quickstart](quickstart.md#t054) | T172 | SC-003 | `just test-file tests/acceptance/extensions/rx10-fixed-execution-question.cas` |
| 174 | T153 | 166 | [quickstart](quickstart.md#t153) | T172 | FR-014 | `lake env lean --run tests/checked/Inspection.lean` |
| 175 | T176 | 167 | [quickstart](quickstart.md#t176) | T172 | FR-007, FR-008, SC-004 | `lake env lean --run tests/checked/NotebookWorkflows.lean v1.additional.arithmetic.integer` |
| 176 | T173 | 168 | [quickstart](quickstart.md#t173) | T172, T153 | FR-007, FR-008, FR-014 | `lake env lean CasElaborator/Notebook.lean` |
| 177 | T178 | 169 | [quickstart](quickstart.md#t178) | T172, T052, T053, T054, T176 | FR-002, FR-015, SC-005 | `lake env lean --run tests/checked/FullExtensionAcceptance.lean baseline v1.additional.arithmetic.integer` |
| 178 | T181 | 170 | — | T172, T178 | FR-009, FR-010, SC-004 | `lake env lean --run tests/checked/FullExtensionAcceptance.lean source-check new-construction` |
| 179 | T177 | 171 | [quickstart](quickstart.md#t177) | T172, T178, T181 | FR-002, FR-009, SC-004 | `lake env lean --run tests/checked/FullExtensionAcceptance.lean new-construction` |
| 180 | T055 | 172 | [quickstart](quickstart.md#t055) | T172, T176, T173, T178, T177 | FR-008, FR-009, SC-004 | `lake env lean --run tests/checked/NotebookPublicSession.lean` |
| 181 | T056 | 173 | [quickstart](quickstart.md#t056) | T172, T055 | FR-001, FR-002, FR-012, SC-005, SC-006 | `lake env lean --run tests/checked/FullExtensionAcceptance.lean` |

### Closure of the complete original interface and kernel obligations

| # | Task | Unit | Scope | After | Requirements | Focused check |
|---:|---|---|---|---|---|---|
| 182 | T001 | 174 | [quickstart](quickstart.md#t001) | T172 | FR-012, FR-013, FR-005 | `lake env lean tests/checked/CompleteCatalogue.lean` |
| 183 | T002 | 175 | [quickstart](quickstart.md#t002) | T172 | FR-002, FR-005, FR-009 | `lake env lean --run tests/checked/CompleteInvocation.lean` |

### Complete common kernel obligation

| # | Task | Unit | Scope | After | Requirements | Focused check |
|---:|---|---|---|---|---|---|
| 184 | T003 | 176 | [quickstart](quickstart.md#t003) | T172 | FR-004, FR-007 | `lake env lean --run tests/checked/CompleteKernel.lean` |

### Full B0 and Sage parity

| # | Task | Unit | Scope | After | Requirements | Focused check |
|---:|---|---|---|---|---|---|
| 185 | T190 | sage-functionality-inventory | [#20](https://github.com/dzackgarza/cas-dsl/issues/20) | — | spec.md#assumptions | `uv run --script scripts/sage_inventory_consolidate.py check` |
| 186 | T194 | sage-runtime-reconciliation | [#20](https://github.com/dzackgarza/cas-dsl/issues/20) | T190 | spec.md#assumptions | the acceptance |
| 187 | T191 | sage-operation-classification | [#21](https://github.com/dzackgarza/cas-dsl/issues/21) | T172, T178, T190, T194 | FR-001, FR-009, spec.md#assumptions | the acceptance |
| 188 | T192 | sage-construction-classification | [#23](https://github.com/dzackgarza/cas-dsl/issues/23) | T172, T178, T190, T194 | FR-001, FR-004, FR-009, spec.md#assumptions | the acceptance |
| 189 | T193 | b0-and-sage-execution | [#22](https://github.com/dzackgarza/cas-dsl/issues/22) | T172, T178, T191, T192 | FR-001, FR-002, FR-005, FR-006, spec.md#assumptions | the acceptance |

### Retained logging, client and research-session scope

| # | Task | Unit | Scope | After | Requirements | Focused check |
|---:|---|---|---|---|---|---|
| 190 | T185 | execution-trace | [#24](https://github.com/dzackgarza/cas-dsl/issues/24) | T172, T055, T056 | FR-008, spec.md#assumptions | `lake env lean --run tests/checked/NotebookExecutionTrace.lean summary` |
| 191 | T186 | typed-python-client | [#26](https://github.com/dzackgarza/cas-dsl/issues/26) | T172, T055 | FR-007, spec.md#assumptions | `just test-file python/cas_client/tests/test_direct_image.py` |
| 192 | T187 | research-session-harvest | [#25](https://github.com/dzackgarza/cas-dsl/issues/25) | T172, T055 | spec.md#assumptions | the acceptance |

## Issues named by tasks

Every unit runs under the title issue #2 of tasks.md. A task is listed under an issue when its description links the issue or the row of its version in category-versions.md cites it. Tasks are in list order.

| Issue | Tasks |
|---|---|
| [#7](https://github.com/dzackgarza/cas-dsl/issues/7) | T188, T100, T099, T102, T101, T104, T105, T111, T110, T103, T048, T116, T117, T119, T056 |
| [#8](https://github.com/dzackgarza/cas-dsl/issues/8) | T106, T107, T108, T115, T122, T123, T124, T126, T056 |
| [#9](https://github.com/dzackgarza/cas-dsl/issues/9) | T109, T112, T113, T114, T116, T117, T119, T056 |
| [#10](https://github.com/dzackgarza/cas-dsl/issues/10) | T188, T158, T153, T056 |
| [#16](https://github.com/dzackgarza/cas-dsl/issues/16) | T171 |
| [#17](https://github.com/dzackgarza/cas-dsl/issues/17) | T188 |
| [#18](https://github.com/dzackgarza/cas-dsl/issues/18) | T188 |
| [#19](https://github.com/dzackgarza/cas-dsl/issues/19) | T190, T194, T191, T192, T193 |
| [#20](https://github.com/dzackgarza/cas-dsl/issues/20) | T190, T194 |
| [#21](https://github.com/dzackgarza/cas-dsl/issues/21) | T191 |
| [#22](https://github.com/dzackgarza/cas-dsl/issues/22) | T193 |
| [#23](https://github.com/dzackgarza/cas-dsl/issues/23) | T192 |
| [#24](https://github.com/dzackgarza/cas-dsl/issues/24) | T185 |
| [#25](https://github.com/dzackgarza/cas-dsl/issues/25) | T187 |
| [#26](https://github.com/dzackgarza/cas-dsl/issues/26) | T186 |
| [#27](https://github.com/dzackgarza/cas-dsl/issues/27) | T189 |

<!-- derived-task-view:end -->
