# Receiving repository tasks

The [cas-dsl task list](tasks.md) is the scheduling authority. This document resolves its external prerequisites to actual receiving specs and task decompositions; it carries no completion checkboxes or competing order. **Every downstream mathematical version row requires the completed core gate T172.** Engineering prerequisites follow their actual dependency order alongside the core. A task is not complete merely because this link exists.

## Assignment and completion

For each receiving tuple, the coordinator assigns a separate implementing worker in that repository with the exact feature/task IDs, approved revision, public inputs and required acceptance. That worker performs its local statement/proof or implementation workflow and returns the published revision and evidence. The cas-dsl worker integrates the result through public APIs and completes the independent consumer acceptance. The receiving implementer does not edit cas-dsl's mathematical expected answers. The formal author uses mathematical source/API requirements, without deriving meaning from a native implementation.

The native category task triplets below mean: construct and bind the specified version's primitive domain; implement its exact maps and continuations; verify its complete public version conformance and publish the compatible revision, before the separate CAS protected acceptance. The native release never waits on the CAS parent that consumes it. Each formal tuple likewise names three actual child tasks at the existing mathematical owner: public constructors/APIs; morphisms and derived checked bodies with their required typing laws; remaining laws, comparisons and publication. Each complete version requires all its children on the full stated domain. The linked tasks name the actual operations and accepted domains. Their cited broad older tasks provide reusable definitions and retain their full closure requirements; unrelated domains are not prerequisites to the narrow children. Earlier version evidence does not complete a later domain. These are implementation requirements, not delegation placeholders.

## Core prerequisites

| Cas-dsl parent | Mathematical owner | Contract owner | Native owner |
|---|---|---|---|
| T160–T161 | [formal010 T001–T008/T011](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/tasks.md) | [contract002 T001](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/002-core-functorial-transport/tasks.md) | No broad leaf prerequisite. |
| T162–T164 | Same exact formal signatures and laws. | [contract002 T001/T007/T002/T003](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/002-core-functorial-transport/tasks.md), whose plan resolves the finite clauses of existing contract001. | [leaves089 T001–T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/089-core-transport-witnesses/tasks.md). |
| T165–T168 | [formal010 T004–T008/T011](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/tasks.md). | Same usable candidate binding. | Same genuine witness primitives; no derived-operation port. |
| T169–T170 | [formal010 T009–T010](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/tasks.md), by independent extension authors. Isolated, unexposed preparation may precede T168; the separate extension publication at T012 requires its recorded freeze, and initial T011 excludes those additions. | [contract002 T004–T005](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/002-core-functorial-transport/tasks.md), after the T168 freeze. | [leaves089 T004–T005](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/089-core-transport-witnesses/tasks.md), including the independently authored second actual representation after T168. |
| T171 | [formal010 T013](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/tasks.md) owns the complete finite-core feedback consumer, reusing the existing mechanisms. After the working T168/T011 baseline has been frozen and records the diagonal absent, formal010 T009 first publishes the new checked diagonal source; T013 verifies that real edit and refreshes a separate current CAS consumer. It does not wait for T010 or T012, and the original frozen consumer remains intact for T169. The broader formal001 T088/[issue248](https://github.com/dzackgarza/lean-categories/issues/248) remains due on its full domain. | Consume the same checked tuple. | [leaves000 T001/T002/T004](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/000-feedback-loop/tasks.md) implements the actual focused native loop, staged/outgoing hooks and current-core CI. Full timing history remains a separate T003 obligation and is not a new core blocker. |
| T172 | [formal010 T012](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/tasks.md). | [contract002 T006](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/002-core-functorial-transport/tasks.md). | [leaves089 T006](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/089-core-transport-witnesses/tasks.md). |

Publish the initial formal interface at formal010 T011, complete contract002 T001/T007 first, then leaves089 T001–T003, then contract002 T002/T003 against those actual providers for the real baseline, freeze at T168, then run the independent extension and second-representation tasks. Publish formal010 T012, publish the tested contract, publish the leaf revision against it, then pin and qualify the tuple in T172. Candidate checks are prerequisites to release; release cannot be a prerequisite to its own candidate checks. The initial formal/native interface includes finite Core(Sets) isomorphisms with inverse laws and finite cardinal action for the retained cardinality regression; it does not wait for later broad Core(Sets) or cardinal versions. The skeleton does not complete any full category version below.

The native Lean observation prerequisite has its own separately assigned implementation in [lean4 feature001 T001–T007](https://github.com/dzackgarza/lean4/blob/cas-native-build-observations/specs/001-native-build-observations/tasks.md): QC000 T002 first publishes the complete common recording/publication interface for its supported bootstrap, native T007 publishes the tested release, then QC000 T006/T009 integrate it. Later notebook compiler qualification is native T008. The later full Rust profile has [cargo feature001 T001–T005](https://github.com/dzackgarza/cargo/blob/cas-native-build-observations/specs/001-native-build-observations/tasks.md); its first task requires both QC000 T002 and completed CAS T172, and its release precedes QC000 T005. That later producer cannot block the core. These are receiving source-owner tasks, each with its own implementer and complete native acceptance.

Before these owners' first actual implementation feedback invocation, [ai000 T001](https://github.com/dzackgarza/ai/blob/main/specs/000-feedback-loop/tasks.md) and [QC000 T001/T002/T003/T006/T008/T009](https://github.com/dzackgarza/ai-review-ci/blob/main/specs/000-feedback-loop/tasks.md) publish the complete core-ready recording and durability interface for Lean and Python/Sage/GAP, including their preparation/build, fixtures, native calls, returned-map continuations, nested work, hooks and CI. Contract001 T003 and leaves000 T001 adopt that actual released interface; formal010's first implementation checks and T013 and CAS's own checks consume it as well. Normal authorized publication carries finalized records at a declared evidence cut; later publication-hook observations remain durable pending records. A local hook log without revision context or fresh-checkout publication is insufficient. The full QC T010 and AI T002/T003/all-profile consumer closure remains a separate complete obligation; the recorder never commits, pushes or reruns measurements.

## Complete narrow downstream prerequisites

After T172, T174 consumes [formal005 T192–T194](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md) and [leaves006 T010–T012](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/006-subobjects-sets/tasks.md): selected finite mono/Arrow/Over constructors, commuting squares/triangles, laws and complete public release. T175 then consumes [formal001 T434–T436](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md) and [leaves001 T022–T024](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/001-sets/tasks.md): finite selected cones/cocones, image-corestriction and containment-admitted mono-factor maps and laws. Each tuple has a separate formal/native implementer; CAS performs its own fixed acceptance afterward. These complete primitive interfaces do not close any of the149 full versions. T013/T127/T135 consume them; full T007 follows T013 for its adjunction continuation. This removes the Sets/Subobjects/Quotients whole-version dependency cycle.

## All later category and domain dependencies

Each row retains the complete original [category-version acceptance](category-versions.md) and the exact parent task, including its negative cases and selected-map continuations. The [formal owner map](https://github.com/dzackgarza/lean-categories/blob/main/specs/010-public-api-functorial-transport/downstream-owners.md) explains the mathematical decomposition and its domain expansions. The ordered receiving tasks are at the native category owner, alongside its existing spec and comparative research.

## A. Finite mathematical interface

### T004

**Domain:** `cat.sets@0`. **Formal implementation:** [001 T365, T366, T367](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md). **Native implementation:** [001-sets T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/001-sets/tasks.md).

### T007

**Domain:** `cat.sets@1`. **Formal implementation:** [001 T368, T369, T370](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md). **Native implementation:** [001-sets T004, T005, T006](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/001-sets/tasks.md).

## B. Broad elementary algebra and named carriers

### T010

**Domain:** `cat.sets@2`. **Formal implementation:** [001 T371, T372, T373](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md). **Native implementation:** [001-sets T007, T008, T009](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/001-sets/tasks.md). **Required shared forms:** [001-released-contract-v2 T023, T031, T032](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), implemented by a separate contract worker before the native consumer.

### T032

**Domain:** `cat.sets@3`. **Formal implementation:** [001 T374, T375, T376](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md). **Native implementation:** [001-sets T010, T011, T012](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/001-sets/tasks.md). **Required shared forms:** [001-released-contract-v2 T023, T025, T027, T028, T029, T031, T032](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), implemented by a separate contract worker before the native consumer.

## C. Algebraic and symbolic spike recovery

### T048

**Domain:** `cat.sets@4`. **Formal implementation:** [001 T377, T378, T379](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md). **Native implementation:** [001-sets T013, T014, T015](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/001-sets/tasks.md). **Required shared forms:** [001-released-contract-v2 T023, T024, T025, T027, T028, T029, T031, T032](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), implemented by a separate contract worker before the native consumer.

### T091

**Domain:** `cat.sets@5`. **Formal implementation:** [001 T380, T381, T382](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md). **Native implementation:** [001-sets T016, T017, T018](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/001-sets/tasks.md). **Required shared forms:** [001-released-contract-v2 T023, T024, T025, T026, T027, T028, T029, T030, T031, T032](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), implemented by a separate contract worker before the native consumer.

### T051

**Domain:** `cat.sets@6`. **Formal implementation:** [001 T383, T384, T385](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md). **Native implementation:** [001-sets T019, T020, T021](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/001-sets/tasks.md). **Required shared forms:** [001-released-contract-v2 T023, T024, T025, T026, T027, T028, T029, T030, T031, T032](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), implemented by a separate contract worker before the native consumer.

## A. Finite mathematical interface

### T005

**Domain:** `cat.core_sets@0`. **Formal implementation:** [005 T027, T028, T029](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [002-core-sets T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/002-core-sets/tasks.md).

## B. Broad elementary algebra and named carriers

### T012

**Domain:** `cat.core_sets@1`. **Formal implementation:** [005 T030, T031, T032](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [002-core-sets T004, T005, T006](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/002-core-sets/tasks.md).

### T079

**Domain:** `cat.core_sets@2`. **Formal implementation:** [005 T033, T034, T035](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [002-core-sets T007, T008, T009](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/002-core-sets/tasks.md).

## A. Finite mathematical interface

### T006

**Domain:** `cat.cardinals@0`. **Formal implementation:** [001 T386, T387, T388](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md). **Native implementation:** [003-cardinals T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/003-cardinals/tasks.md).

## B. Broad elementary algebra and named carriers

### T008

**Domain:** `cat.cardinals@1`. **Formal implementation:** [001 T389, T390, T391](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md). **Native implementation:** [003-cardinals T004, T005, T006](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/003-cardinals/tasks.md).

### T009

**Domain:** `cat.cardinalities@0`. **Formal implementation:** [001 T392, T393, T394](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md). **Native implementation:** [004-cardinalities T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/004-cardinalities/tasks.md).

## A. Finite mathematical interface

### T011

**Domain:** `cat.finite_sets@0`. **Formal implementation:** [001 T395, T396, T397](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md). **Native implementation:** [005-finite-sets T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/005-finite-sets/tasks.md).

## B. Broad elementary algebra and named carriers

### T070

**Domain:** `cat.finite_sets@1`. **Formal implementation:** [001 T398, T399, T400](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md). **Native implementation:** [005-finite-sets T004, T005, T006](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/005-finite-sets/tasks.md).

## A. Finite mathematical interface

### T013

**Domain:** `cat.subobjects_sets@0`. **Formal implementation:** [005 T036, T037, T038](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [006-subobjects-sets T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/006-subobjects-sets/tasks.md).

## B. Broad elementary algebra and named carriers

### T069

**Domain:** `cat.subobjects_sets@1`. **Formal implementation:** [005 T039, T040, T041](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [006-subobjects-sets T004, T005, T006](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/006-subobjects-sets/tasks.md).

## C. Algebraic and symbolic spike recovery

### T094

**Domain:** `cat.subobjects_sets@2`. **Formal implementation:** [005 T042, T043, T044](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [006-subobjects-sets T007, T008, T009](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/006-subobjects-sets/tasks.md).

## A. Finite mathematical interface

### T014

**Domain:** `cat.boolean_algebras@0`. **Formal implementation:** [005 T045, T046, T047](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [007-boolean-algebras T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/007-boolean-algebras/tasks.md).

## C. Algebraic and symbolic spike recovery

### T076

**Domain:** `cat.boolean_algebras@1`. **Formal implementation:** [005 T048, T049, T050](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [007-boolean-algebras T004, T005, T006](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/007-boolean-algebras/tasks.md).

## B. Broad elementary algebra and named carriers

### T015

**Domain:** `cat.partial_orders@0`. **Formal implementation:** [005 T051, T052, T053](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [008-partial-orders T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/008-partial-orders/tasks.md).

### T088

**Domain:** `cat.partial_orders@1`. **Formal implementation:** [005 T054, T055, T056](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [008-partial-orders T004, T005, T006](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/008-partial-orders/tasks.md).

### T016

**Domain:** `cat.linear_orders@0`. **Formal implementation:** [005 T057, T058, T059](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [009-linear-orders T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/009-linear-orders/tasks.md).

### T085

**Domain:** `cat.linear_orders@1`. **Formal implementation:** [005 T060, T061, T062](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [009-linear-orders T004, T005, T006](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/009-linear-orders/tasks.md).

### T017

**Domain:** `cat.magmas@0`. **Formal implementation:** [005 T063, T064, T065](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [010-magmas T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/010-magmas/tasks.md).

### T018

**Domain:** `cat.semigroups@0`. **Formal implementation:** [005 T066, T067, T068](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [011-semigroups T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/011-semigroups/tasks.md).

### T019

**Domain:** `cat.monoids@0`. **Formal implementation:** [005 T069, T070, T071](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [012-monoids T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/012-monoids/tasks.md).

### T020

**Domain:** `cat.groups@0`. **Formal implementation:** [009 T015, T016, T017](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md). **Native implementation:** [013-groups T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/013-groups/tasks.md). **Required shared forms:** [001-released-contract-v2 T033](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), implemented by a separate contract worker before the native consumer.

## E. Research-consumer dependencies

### T106

**Domain:** `cat.groups@1`. **Formal implementation:** [009 T018, T019, T020](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md). **Native implementation:** [013-groups T004, T005, T006](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/013-groups/tasks.md). **Required shared forms:** [001-released-contract-v2 T033](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), implemented by a separate contract worker before the native consumer.

## B. Broad elementary algebra and named carriers

### T021

**Domain:** `cat.additive_magmas@0`. **Formal implementation:** [005 T072, T073, T074](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [014-additive-magmas T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/014-additive-magmas/tasks.md).

### T022

**Domain:** `cat.additive_semigroups@0`. **Formal implementation:** [005 T075, T076, T077](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [015-additive-semigroups T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/015-additive-semigroups/tasks.md).

### T023

**Domain:** `cat.additive_monoids@0`. **Formal implementation:** [005 T078, T079, T080](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [016-additive-monoids T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/016-additive-monoids/tasks.md).

### T024

**Domain:** `cat.additive_groups@0`. **Formal implementation:** [005 T081, T082, T083](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [017-additive-groups T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/017-additive-groups/tasks.md).

### T025

**Domain:** `cat.additive_commutative_monoids@0`. **Formal implementation:** [005 T084, T085, T086](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [018-additive-commutative-monoids T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/018-additive-commutative-monoids/tasks.md).

### T026

**Domain:** `cat.semirings@0`. **Formal implementation:** [005 T087, T088, T089](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [019-semirings T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/019-semirings/tasks.md).

### T027

**Domain:** `cat.rings@0`. **Formal implementation:** [009 T021, T022, T023](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md). **Native implementation:** [020-rings T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/020-rings/tasks.md). **Required shared forms:** [001-released-contract-v2 T034](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), implemented by a separate contract worker before the native consumer.

### T043

**Domain:** `cat.rings@1`. **Formal implementation:** [009 T024, T025, T026](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md). **Native implementation:** [020-rings T004, T005, T006](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/020-rings/tasks.md). **Required shared forms:** [001-released-contract-v2 T034](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), implemented by a separate contract worker before the native consumer.

## C. Algebraic and symbolic spike recovery

### T090

**Domain:** `cat.rings@2`. **Formal implementation:** [009 T027, T028, T029](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md). **Native implementation:** [020-rings T007, T008, T009](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/020-rings/tasks.md). **Required shared forms:** [001-released-contract-v2 T034](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), implemented by a separate contract worker before the native consumer.

### T050

**Domain:** `cat.rings@3`. **Formal implementation:** [009 T030, T031, T032](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md). **Native implementation:** [020-rings T010, T011, T012](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/020-rings/tasks.md). **Required shared forms:** [001-released-contract-v2 T034](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), implemented by a separate contract worker before the native consumer.

## B. Broad elementary algebra and named carriers

### T028

**Domain:** `cat.commutative_monoids@0`. **Formal implementation:** [005 T090, T091, T092](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [021-commutative-monoids T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/021-commutative-monoids/tasks.md).

### T029

**Domain:** `cat.commutative_rings@0`. **Formal implementation:** [009 T033, T034, T035](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md). **Native implementation:** [022-commutative-rings T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/022-commutative-rings/tasks.md).

### T044

**Domain:** `cat.commutative_rings@1`. **Formal implementation:** [009 T036, T037, T038](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md). **Native implementation:** [022-commutative-rings T004, T005, T006](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/022-commutative-rings/tasks.md).

## C. Algebraic and symbolic spike recovery

### T077

**Domain:** `cat.commutative_rings@2`. **Formal implementation:** [009 T039, T040, T041](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md). **Native implementation:** [022-commutative-rings T007, T008, T009](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/022-commutative-rings/tasks.md).

## E. Research-consumer dependencies

### T116

**Domain:** `cat.commutative_rings@3`. **Formal implementation:** [009 T042, T043, T044](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md). **Native implementation:** [022-commutative-rings T010, T011, T012](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/022-commutative-rings/tasks.md).

## B. Broad elementary algebra and named carriers

### T030

**Domain:** `cat.fields@0`. **Formal implementation:** [009 T045, T046, T047](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md). **Native implementation:** [023-fields T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/023-fields/tasks.md). **Required shared forms:** [001-released-contract-v2 T023](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), implemented by a separate contract worker before the native consumer.

### T071

**Domain:** `cat.fields@1`. **Formal implementation:** [009 T048, T049, T050](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md). **Native implementation:** [023-fields T004, T005, T006](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/023-fields/tasks.md). **Required shared forms:** [001-released-contract-v2 T023](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), implemented by a separate contract worker before the native consumer.

## C. Algebraic and symbolic spike recovery

### T083

**Domain:** `cat.fields@2`. **Formal implementation:** [009 T051, T052, T053](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md). **Native implementation:** [023-fields T007, T008, T009](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/023-fields/tasks.md). **Required shared forms:** [001-released-contract-v2 T023, T024](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md), implemented by a separate contract worker before the native consumer.

## B. Broad elementary algebra and named carriers

### T031

**Domain:** `cat.core_groups@0`. **Formal implementation:** [009 T054, T055, T056](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md). **Native implementation:** [024-core-groups T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/024-core-groups/tasks.md).

## E. Research-consumer dependencies

### T107

**Domain:** `cat.core_groups@1`. **Formal implementation:** [009 T057, T058, T059](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md). **Native implementation:** [024-core-groups T004, T005, T006](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/024-core-groups/tasks.md).

## B. Broad elementary algebra and named carriers

### T033

**Domain:** `cat.modules_r@0`. **Formal implementation:** [009 T060, T061, T062](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md). **Native implementation:** [025-modules-r T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/025-modules-r/tasks.md).

### T087

**Domain:** `cat.modules_r@1`. **Formal implementation:** [009 T063, T064, T065](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md). **Native implementation:** [025-modules-r T004, T005, T006](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/025-modules-r/tasks.md).

## E. Research-consumer dependencies

### T117

**Domain:** `cat.modules_r@2`. **Formal implementation:** [009 T066, T067, T068](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md). **Native implementation:** [025-modules-r T007, T008, T009](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/025-modules-r/tasks.md).

## B. Broad elementary algebra and named carriers

### T034

**Domain:** `cat.modules_total@0`. **Formal implementation:** [009 T069, T070, T071](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md). **Native implementation:** [026-modules-total T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/026-modules-total/tasks.md).

### T118

**Domain:** `cat.modules_total@1`. **Formal implementation:** [009 T072, T073, T074](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md). **Native implementation:** [026-modules-total T004, T005, T006](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/026-modules-total/tasks.md).

### T035

**Domain:** `cat.arrows_modules_r@0`. **Formal implementation:** [009 T075, T076, T077](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md). **Native implementation:** [027-arrows-modules-r T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/027-arrows-modules-r/tasks.md).

### T073

**Domain:** `cat.arrows_modules_r@1`. **Formal implementation:** [009 T078, T079, T080](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md). **Native implementation:** [027-arrows-modules-r T004, T005, T006](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/027-arrows-modules-r/tasks.md).

## E. Research-consumer dependencies

### T119

**Domain:** `cat.arrows_modules_r@2`. **Formal implementation:** [009 T081, T082, T083](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md). **Native implementation:** [027-arrows-modules-r T007, T008, T009](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/027-arrows-modules-r/tasks.md).

## B. Broad elementary algebra and named carriers

### T036

**Domain:** `cat.subobjects_modules_r@0`. **Formal implementation:** [009 T084, T085, T086](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md). **Native implementation:** [028-subobjects-modules-r T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/028-subobjects-modules-r/tasks.md).

### T093

**Domain:** `cat.subobjects_modules_r@1`. **Formal implementation:** [009 T087, T088, T089](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md). **Native implementation:** [028-subobjects-modules-r T004, T005, T006](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/028-subobjects-modules-r/tasks.md).

## E. Research-consumer dependencies

### T120

**Domain:** `cat.subobjects_modules_r@2`. **Formal implementation:** [009 T090, T091, T092](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md). **Native implementation:** [028-subobjects-modules-r T007, T008, T009](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/028-subobjects-modules-r/tasks.md).

## B. Broad elementary algebra and named carriers

### T037

**Domain:** `cat.core_subobjects_modules_r@0`. **Formal implementation:** [009 T093, T094, T095](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md). **Native implementation:** [029-core-subobjects-modules-r T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/029-core-subobjects-modules-r/tasks.md).

## C. Algebraic and symbolic spike recovery

### T080

**Domain:** `cat.core_subobjects_modules_r@1`. **Formal implementation:** [009 T096, T097, T098](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md). **Native implementation:** [029-core-subobjects-modules-r T004, T005, T006](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/029-core-subobjects-modules-r/tasks.md).

## B. Broad elementary algebra and named carriers

### T038

**Domain:** `cat.core_modules_r@0`. **Formal implementation:** [009 T099, T100, T101](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md). **Native implementation:** [030-core-modules-r T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/030-core-modules-r/tasks.md).

### T078

**Domain:** `cat.core_modules_r@1`. **Formal implementation:** [009 T102, T103, T104](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md). **Native implementation:** [030-core-modules-r T004, T005, T006](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/030-core-modules-r/tasks.md).

## E. Research-consumer dependencies

### T121

**Domain:** `cat.core_modules_r@2`. **Formal implementation:** [009 T105, T106, T107](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md). **Native implementation:** [030-core-modules-r T007, T008, T009](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/030-core-modules-r/tasks.md).

## D. Formed and lattice mathematics

### T039

**Domain:** `cat.bil_wform@0`. **Formal implementation:** [003 T060, T061, T062](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md). **Native implementation:** [031-bil-wform T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/031-bil-wform/tasks.md).

### T074

**Domain:** `cat.bil_wform@1`. **Formal implementation:** [003 T063, T064, T065](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md). **Native implementation:** [031-bil-wform T004, T005, T006](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/031-bil-wform/tasks.md).

### T040

**Domain:** `cat.bilin_module@0`. **Formal implementation:** [003 T066, T067, T068](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md). **Native implementation:** [032-bilin-module T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/032-bilin-module/tasks.md).

### T075

**Domain:** `cat.bilin_module@1`. **Formal implementation:** [003 T069, T070, T071](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md). **Native implementation:** [032-bilin-module T004, T005, T006](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/032-bilin-module/tasks.md).

## E. Research-consumer dependencies

### T122

**Domain:** `cat.bilin_module@2`. **Formal implementation:** [003 T072, T073, T074](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md). **Native implementation:** [032-bilin-module T007, T008, T009](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/032-bilin-module/tasks.md).

## D. Formed and lattice mathematics

### T041

**Domain:** `cat.arrows_bilin_module@0`. **Formal implementation:** [003 T075, T076, T077](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md). **Native implementation:** [033-arrows-bilin-module T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/033-arrows-bilin-module/tasks.md).

### T072

**Domain:** `cat.arrows_bilin_module@1`. **Formal implementation:** [003 T078, T079, T080](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md). **Native implementation:** [033-arrows-bilin-module T004, T005, T006](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/033-arrows-bilin-module/tasks.md).

## E. Research-consumer dependencies

### T123

**Domain:** `cat.arrows_bilin_module@2`. **Formal implementation:** [003 T081, T082, T083](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md). **Native implementation:** [033-arrows-bilin-module T007, T008, T009](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/033-arrows-bilin-module/tasks.md).

## D. Formed and lattice mathematics

### T042

**Domain:** `cat.integral_lattice@0`. **Formal implementation:** [003 T084, T085, T086](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md). **Native implementation:** [034-integral-lattice T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/034-integral-lattice/tasks.md).

### T084

**Domain:** `cat.integral_lattice@1`. **Formal implementation:** [003 T087, T088, T089](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md). **Native implementation:** [034-integral-lattice T004, T005, T006](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/034-integral-lattice/tasks.md).

## E. Research-consumer dependencies

### T115

**Domain:** `cat.integral_lattice@2`. **Formal implementation:** [003 T090, T091, T092](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md). **Native implementation:** [034-integral-lattice T007, T008, T009](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/034-integral-lattice/tasks.md).

## B. Broad elementary algebra and named carriers

### T045

**Domain:** `cat.algebras@0`. **Formal implementation:** [009 T108, T109, T110](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md). **Native implementation:** [035-algebras T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/035-algebras/tasks.md).

## E. Research-consumer dependencies

### T112

**Domain:** `cat.algebras@1`. **Formal implementation:** [009 T111, T112, T113](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md). **Native implementation:** [035-algebras T004, T005, T006](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/035-algebras/tasks.md).

## C. Algebraic and symbolic spike recovery

### T046

**Domain:** `cat.schemes@0`. **Formal implementation:** [007 T021, T022, T023](https://github.com/dzackgarza/lean-categories/blob/main/specs/007-scheme-and-stack-geometry/tasks.md). **Native implementation:** [036-schemes T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/036-schemes/tasks.md).

## E. Research-consumer dependencies

### T113

**Domain:** `cat.schemes@1`. **Formal implementation:** [007 T024, T025, T026](https://github.com/dzackgarza/lean-categories/blob/main/specs/007-scheme-and-stack-geometry/tasks.md). **Native implementation:** [036-schemes T004, T005, T006](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/036-schemes/tasks.md).

## C. Algebraic and symbolic spike recovery

### T047

**Domain:** `cat.schemes_over_ring@0`. **Formal implementation:** [007 T027, T028, T029](https://github.com/dzackgarza/lean-categories/blob/main/specs/007-scheme-and-stack-geometry/tasks.md). **Native implementation:** [037-schemes-over-ring T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/037-schemes-over-ring/tasks.md).

## E. Research-consumer dependencies

### T114

**Domain:** `cat.schemes_over_ring@1`. **Formal implementation:** [007 T030, T031, T032](https://github.com/dzackgarza/lean-categories/blob/main/specs/007-scheme-and-stack-geometry/tasks.md). **Native implementation:** [037-schemes-over-ring T004, T005, T006](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/037-schemes-over-ring/tasks.md).

## C. Algebraic and symbolic spike recovery

### T049

**Domain:** `cat.hausdorff_topological_commutative_monoids@0`. **Formal implementation:** [001 T401, T402, T403](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md). **Native implementation:** [038-hausdorff-topological-commutative-monoids T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/038-hausdorff-topological-commutative-monoids/tasks.md).

## B. Broad elementary algebra and named carriers

### T067

**Domain:** `cat.arrows_groups@0`. **Formal implementation:** [009 T114, T115, T116](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md). **Native implementation:** [039-arrows-groups T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/039-arrows-groups/tasks.md).

## E. Research-consumer dependencies

### T124

**Domain:** `cat.arrows_groups@1`. **Formal implementation:** [009 T117, T118, T119](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md). **Native implementation:** [039-arrows-groups T004, T005, T006](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/039-arrows-groups/tasks.md).

## B. Broad elementary algebra and named carriers

### T068

**Domain:** `cat.subobjects_groups@0`. **Formal implementation:** [009 T120, T121, T122](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md). **Native implementation:** [040-subobjects-groups T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/040-subobjects-groups/tasks.md).

## E. Research-consumer dependencies

### T108

**Domain:** `cat.subobjects_groups@1`. **Formal implementation:** [009 T123, T124, T125](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md). **Native implementation:** [040-subobjects-groups T004, T005, T006](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/040-subobjects-groups/tasks.md).

## A. Finite mathematical interface

### T057

**Domain:** `cat.arrows_sets@0`. **Formal implementation:** [005 T093, T094, T095](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [041-arrows-sets T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/041-arrows-sets/tasks.md).

### T058

**Domain:** `cat.core_subobjects_sets@0`. **Formal implementation:** [005 T096, T097, T098](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [042-core-subobjects-sets T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/042-core-subobjects-sets/tasks.md).

## C. Algebraic and symbolic spike recovery

### T081

**Domain:** `cat.core_subobjects_sets@1`. **Formal implementation:** [005 T099, T100, T101](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [042-core-subobjects-sets T004, T005, T006](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/042-core-subobjects-sets/tasks.md).

## A. Finite mathematical interface

### T059

**Domain:** `cat.subsets.point_predicates@0`. **Formal implementation:** [005 T102, T103, T104](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [043-subsets-point-predicates T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/043-subsets-point-predicates/tasks.md).

## C. Algebraic and symbolic spike recovery

### T095

**Domain:** `cat.subsets.point_predicates@1`. **Formal implementation:** [005 T105, T106, T107](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [043-subsets-point-predicates T004, T005, T006](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/043-subsets-point-predicates/tasks.md).

## A. Finite mathematical interface

### T060

**Domain:** `cat.subsets.subset_predicates@0`. **Formal implementation:** [005 T108, T109, T110](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [044-subsets-subset-predicates T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/044-subsets-subset-predicates/tasks.md).

## C. Algebraic and symbolic spike recovery

### T096

**Domain:** `cat.subsets.subset_predicates@1`. **Formal implementation:** [005 T111, T112, T113](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [044-subsets-subset-predicates T004, T005, T006](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/044-subsets-subset-predicates/tasks.md).

## B. Broad elementary algebra and named carriers

### T061

**Domain:** `cat.countable_sets@0`. **Formal implementation:** [001 T404, T405, T406](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md). **Native implementation:** [045-countable-sets T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/045-countable-sets/tasks.md).

### T158

**Domain:** `cat.countable_sets@1`. **Formal implementation:** [001 T407, T408, T409](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md). **Native implementation:** [045-countable-sets T004, T005, T006](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/045-countable-sets/tasks.md).

### T062

**Domain:** `cat.enumerated_sets@0`. **Formal implementation:** [001 T410, T411, T412](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md). **Native implementation:** [046-enumerated-sets T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/046-enumerated-sets/tasks.md).

## C. Algebraic and symbolic spike recovery

### T082

**Domain:** `cat.enumerated_sets@1`. **Formal implementation:** [001 T413, T414, T415](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md). **Native implementation:** [046-enumerated-sets T004, T005, T006](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/046-enumerated-sets/tasks.md).

## B. Broad elementary algebra and named carriers

### T063

**Domain:** `cat.ideals_r@0`. **Formal implementation:** [009 T126, T127, T128](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md). **Native implementation:** [047-ideals-r T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/047-ideals-r/tasks.md).

## E. Research-consumer dependencies

### T109

**Domain:** `cat.ideals_r@1`. **Formal implementation:** [009 T129, T130, T131](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md). **Native implementation:** [047-ideals-r T004, T005, T006](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/047-ideals-r/tasks.md).

## B. Broad elementary algebra and named carriers

### T064

**Domain:** `cat.quotients_modules_r@0`. **Formal implementation:** [009 T132, T133, T134](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md). **Native implementation:** [048-quotients-modules-r T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/048-quotients-modules-r/tasks.md).

### T089

**Domain:** `cat.quotients_modules_r@1`. **Formal implementation:** [009 T135, T136, T137](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md). **Native implementation:** [048-quotients-modules-r T004, T005, T006](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/048-quotients-modules-r/tasks.md).

## E. Research-consumer dependencies

### T125

**Domain:** `cat.quotients_modules_r@2`. **Formal implementation:** [009 T138, T139, T140](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md). **Native implementation:** [048-quotients-modules-r T007, T008, T009](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/048-quotients-modules-r/tasks.md).

## B. Broad elementary algebra and named carriers

### T065

**Domain:** `cat.module_points@0`. **Formal implementation:** [005 T114, T115, T116](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [049-module-points T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/049-module-points/tasks.md).

## C. Algebraic and symbolic spike recovery

### T086

**Domain:** `cat.module_points@1`. **Formal implementation:** [005 T117, T118, T119](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [049-module-points T004, T005, T006](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/049-module-points/tasks.md).

## D. Formed and lattice mathematics

### T066

**Domain:** `cat.subobjects_bilin_module@0`. **Formal implementation:** [003 T093, T094, T095](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md). **Native implementation:** [050-subobjects-bilin-module T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/050-subobjects-bilin-module/tasks.md).

### T092

**Domain:** `cat.subobjects_bilin_module@1`. **Formal implementation:** [003 T096, T097, T098](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md). **Native implementation:** [050-subobjects-bilin-module T004, T005, T006](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/050-subobjects-bilin-module/tasks.md).

## E. Research-consumer dependencies

### T126

**Domain:** `cat.subobjects_bilin_module@2`. **Formal implementation:** [003 T099, T100, T101](https://github.com/dzackgarza/lean-categories/blob/main/specs/003-arithmetic-lattice-foundations/tasks.md). **Native implementation:** [050-subobjects-bilin-module T007, T008, T009](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/050-subobjects-bilin-module/tasks.md).

## B. Broad elementary algebra and named carriers

### T097

**Domain:** `cat.free_cover_indexed@0`. **Formal implementation:** [005 T120, T121, T122](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [051-free-cover-indexed T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/051-free-cover-indexed/tasks.md).

### T110

**Domain:** `cat.free_cover_indexed@1`. **Formal implementation:** [005 T123, T124, T125](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [051-free-cover-indexed T004, T005, T006](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/051-free-cover-indexed/tasks.md).

### T098

**Domain:** `cat.free_cover@0`. **Formal implementation:** [005 T126, T127, T128](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [052-free-cover T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/052-free-cover/tasks.md).

### T111

**Domain:** `cat.free_cover@1`. **Formal implementation:** [005 T129, T130, T131](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [052-free-cover T004, T005, T006](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/052-free-cover/tasks.md).

### T099

**Domain:** `cat.based_module_indexed@0`. **Formal implementation:** [005 T132, T133, T134](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [053-based-module-indexed T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/053-based-module-indexed/tasks.md).

### T100

**Domain:** `cat.based_module@0`. **Formal implementation:** [005 T135, T136, T137](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [054-based-module T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/054-based-module/tasks.md).

### T101

**Domain:** `cat.coord_indexed@0`. **Formal implementation:** [005 T138, T139, T140](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [055-coord-indexed T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/055-coord-indexed/tasks.md).

### T102

**Domain:** `cat.coord@0`. **Formal implementation:** [005 T141, T142, T143](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [056-coord T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/056-coord/tasks.md).

### T103

**Domain:** `cat.freemodules@0`. **Formal implementation:** [005 T144, T145, T146](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [057-free-modules T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/057-free-modules/tasks.md).

### T104

**Domain:** `cat.finitelygeneratedmodules@0`. **Formal implementation:** [005 T147, T148, T149](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [058-finitely-generated-modules T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/058-finitely-generated-modules/tasks.md).

### T105

**Domain:** `cat.finiterankmodules@0`. **Formal implementation:** [005 T150, T151, T152](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [059-finite-rank-modules T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/059-finite-rank-modules/tasks.md).

## A. Finite mathematical interface

### T127

**Domain:** `cat.slice_sets@0`. **Formal implementation:** [005 T153, T154, T155](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [060-slice-sets T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/060-slice-sets/tasks.md).

### T128

**Domain:** `cat.coslice_sets@0`. **Formal implementation:** [005 T156, T157, T158](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [061-coslice-sets T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/061-coslice-sets/tasks.md).

### T129

**Domain:** `cat.pointed_sets@0`. **Formal implementation:** [005 T159, T160, T161](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [062-pointed-sets T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/062-pointed-sets/tasks.md).

## B. Broad elementary algebra and named carriers

### T137

**Domain:** `cat.core_pointed_sets@0`. **Formal implementation:** [005 T162, T163, T164](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [063-core-pointed-sets T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/063-core-pointed-sets/tasks.md).

## A. Finite mathematical interface

### T130

**Domain:** `cat.endofunctors_sets@0`. **Formal implementation:** [005 T165, T166, T167](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [064-endofunctors-sets T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/064-endofunctors-sets/tasks.md).

## B. Broad elementary algebra and named carriers

### T159

**Domain:** `cat.endofunctors_sets@1`. **Formal implementation:** [005 T168, T169, T170](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [064-endofunctors-sets T004, T005, T006](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/064-endofunctors-sets/tasks.md).

## A. Finite mathematical interface

### T131

**Domain:** `cat.well_ordered_sets@0`. **Formal implementation:** [001 T416, T417, T418](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md). **Native implementation:** [065-well-ordered-sets T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/065-well-ordered-sets/tasks.md).

### T132

**Domain:** `cat.core_well_ordered_sets@0`. **Formal implementation:** [001 T419, T420, T421](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md). **Native implementation:** [066-core-well-ordered-sets T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/066-core-well-ordered-sets/tasks.md).

### T133

**Domain:** `cat.enumerated_monotone_sets@0`. **Formal implementation:** [001 T422, T423, T424](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md). **Native implementation:** [067-enumerated-monotone-sets T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/067-enumerated-monotone-sets/tasks.md).

### T134

**Domain:** `cat.ordinals@0`. **Formal implementation:** [001 T425, T426, T427](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md). **Native implementation:** [068-ordinals T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/068-ordinals/tasks.md).

## B. Broad elementary algebra and named carriers

### T138

**Domain:** `cat.magmaswithtwooperations@0`. **Formal implementation:** [005 T171, T172, T173](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [069-magmas-with-two-operations T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/069-magmas-with-two-operations/tasks.md).

### T139

**Domain:** `cat.division_rings@0`. **Formal implementation:** [005 T174, T175, T176](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [070-division-rings T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/070-division-rings/tasks.md).

### T140

**Domain:** `cat.modules_over_rings_ext@0`. **Formal implementation:** [005 T177, T178, T179](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [071-modules-over-rings-ext T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/071-modules-over-rings-ext/tasks.md).

### T141

**Domain:** `cat.torsion_free_modules@0`. **Formal implementation:** [005 T180, T181, T182](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [072-torsion-free-modules T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/072-torsion-free-modules/tasks.md).

## A. Finite mathematical interface

### T135

**Domain:** `Quotients(Sets)@0`. **Formal implementation:** [005 T183, T184, T185](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [073-quotients-sets T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/073-quotients-sets/tasks.md).

## B. Broad elementary algebra and named carriers

### T142

**Domain:** `Fun(BG,Sets)@0`. **Formal implementation:** [009 T141, T142, T143](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md). **Native implementation:** [074-group-actions-sets T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/074-group-actions-sets/tasks.md). **Prior native repair:** [sage-extensions feature001 T005–T008](https://github.com/dzackgarza/sage-extensions/blob/main/specs/001-cas-native-prerequisites/tasks.md), implemented separately before the leaf consumes the corrected native API.

### T143

**Domain:** `AlgAss(R)@0`. **Formal implementation:** [009 T144, T145, T146](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md). **Native implementation:** [075-associative-unital-algebras T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/075-associative-unital-algebras/tasks.md). **Prior native repair:** [sage-extensions feature001 T009–T012](https://github.com/dzackgarza/sage-extensions/blob/main/specs/001-cas-native-prerequisites/tasks.md), implemented separately before the leaf consumes the corrected native API.

### T144

**Domain:** `Bialg(R)@0`. **Formal implementation:** [009 T147, T148, T149](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md). **Native implementation:** [076-bialgebras-and-hopf-algebras T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/076-bialgebras-and-hopf-algebras/tasks.md).

### T145

**Domain:** `Bimod(R,S)@0`. **Formal implementation:** [005 T186, T187, T188](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [077-bimodules T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/077-bimodules/tasks.md).

### T146

**Domain:** `Graded(Mod_R)@0`. **Formal implementation:** [009 T150, T151, T152](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md). **Native implementation:** [078-graded-modules T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/078-graded-modules/tasks.md).

### T147

**Domain:** `Filtered(Mod_R)@0`. **Formal implementation:** [009 T153, T154, T155](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md). **Native implementation:** [079-filtered-modules T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/079-filtered-modules/tasks.md).

### T148

**Domain:** `Super(Mod_R)@0`. **Formal implementation:** [009 T156, T157, T158](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md). **Native implementation:** [080-super-modules T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/080-super-modules/tasks.md).

### T149

**Domain:** `Ch(Mod_R)@0`. **Formal implementation:** [009 T159, T160, T161](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md). **Native implementation:** [081-complexes-modules T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/081-complexes-modules/tasks.md).

## A. Finite mathematical interface

### T136

**Domain:** `Top@0`. **Formal implementation:** [001 T428, T429, T430](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md). **Native implementation:** [082-topological-spaces T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/082-topological-spaces/tasks.md). **Prior native repair:** [sage-extensions feature001 T001–T004](https://github.com/dzackgarza/sage-extensions/blob/main/specs/001-cas-native-prerequisites/tasks.md), implemented separately before the leaf consumes the corrected native API.

## C. Algebraic and symbolic spike recovery

### T151

**Domain:** `MetricSpaces@0`. **Formal implementation:** [001 T431, T432, T433](https://github.com/dzackgarza/lean-categories/blob/main/specs/001-catalogue-inputs-for-the-cas/tasks.md). **Native implementation:** [083-metric-spaces T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/083-metric-spaces/tasks.md).

## B. Broad elementary algebra and named carriers

### T150

**Domain:** `Fun(BG,Mod_R)@0`. **Formal implementation:** [009 T162, T163, T164](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md). **Native implementation:** [084-group-modules T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/084-group-modules/tasks.md).

### T154

**Domain:** `CyclicModules(R)@0`. **Formal implementation:** [009 T165, T166, T167](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md). **Native implementation:** [085-cyclic-modules T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/085-cyclic-modules/tasks.md).

### T155

**Domain:** `Torsors(G)@0`. **Formal implementation:** [009 T168, T169, T170](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md). **Native implementation:** [086-torsors T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/086-torsors/tasks.md).

## A. Finite mathematical interface

### T156

**Domain:** `MonoSets@0`. **Formal implementation:** [005 T189, T190, T191](https://github.com/dzackgarza/lean-categories/blob/main/specs/005-catalogue-foundation-and-release/tasks.md). **Native implementation:** [087-mono-sets T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/087-mono-sets/tasks.md).

## B. Broad elementary algebra and named carriers

### T157

**Domain:** `AbelianGroups@0`. **Formal implementation:** [009 T171, T172, T173](https://github.com/dzackgarza/lean-categories/blob/main/specs/009-algebraic-category-catalogue/tasks.md). **Native implementation:** [088-abelian-groups T001, T002, T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/088-abelian-groups/tasks.md).

## Complete interface and delivery obligations

| Original parent | Remaining implementation and integration ownership |
|---|---|
| T001 | Core declarations are formal010; the complete later declarations and domain extensions are the exact formal tuples above. cas-dsl independently fixes and checks the whole literal acceptance contract. The parent closes only after all of these original requirements. |
| T002 | [contracts002 T001–T006](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/002-core-functorial-transport/tasks.md) deliver the initial witness boundary; [contracts001](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md) retains the complete remaining release, failure, typed-form and language-binding requirements. Each later actual signature comes from its named formal owner and is generated by that binding. |
| T003 | T163–T170 implement the generic common kernel first. The downstream parents consume it on all their original typed domains, including the prescribed lifting, natural-cell and deferred constructions; any missing generic mechanism is repaired in cas-dsl before the affected consumer can complete. No leaf or formal implementation is silently moved here. |
| T052–T054 | cas-dsl runs the independent original source acceptance after the complete required formal, contract and native children above are delivered. These are whole-product runtime obligations, not new leaf algorithms. |
| T173 → T055 | [lean-jupyter-kernel feature001 T003/T008/T013](https://github.com/dzackgarza/lean-jupyter-kernel/blob/main/specs/001-worker-protocol-2/tasks.md) supplies its generic plugin interface. [Notebook feature002 T008](https://github.com/dzackgarza/lean-jupyter-kernel/blob/main/specs/002-cas-public-session/tasks.md) then builds and publishes the actual Worker.Cell/Output library and generic worker/session closure on T172's exact compiler/profile tuple, before any CAS adapter input. T173 freshly compiles and publishes the CAS adapter against that revision. Notebook002 T001–T007 implements the actual live consumer, lifecycle, inspection, rendering and connected notebook acceptance by a separate notebook worker; T055 verifies the complete integration. |
| T056 | cas-dsl owns independent full meaning-invariance and frozen-extension trials; the formal owner retains FR-012's actual higher-universe/adequacy tasks and every row above retains its source scope. Independently selected formal and native extension authors work at those same owners with actual local tasks. [leaves000 T002–T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/000-feedback-loop/tasks.md) owns the stated hook/CI/timing integration at its actual prerequisite boundaries, alongside core work; T004 supplies the complete current-core CI child. The full T056 mathematical trial remains after T172. Its actual shared prerequisites are [ai000 T001–T003](https://github.com/dzackgarza/ai/blob/main/specs/000-feedback-loop/tasks.md) and [ai-review-ci000 T001–T010](https://github.com/dzackgarza/ai-review-ci/blob/main/specs/000-feedback-loop/tasks.md), executed separately in the [timing dependency order](https://github.com/dzackgarza/ai/blob/main/specs/000-feedback-loop/timing-dependencies.dot). They do not block the core loop. The early finite T169 trial does not replace this original full trial. |
| T153 | cas-dsl implements object-directed inspection over checked declarations, selected paths, required constructors and actual realizations, through the same public session. Shared wire/binding changes remain [contracts001](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md); notebook presentation consumes the session through feature002. Inspection adds no mathematical implementation or new provider meaning. |

The shared timing release also has a separate contract consumer: [contract001 T035](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md) follows the existing contract001 T003 harness and the complete ai000 T001–T003 / QC000 T001–T010 releases. It adopts their common recorder/publication path for normalized durable history while preserving raw local diagnostics. T056 requires this actual receiving implementation; neither T172 nor contract002 T006 waits for it.

No receiving task is marked complete by this decomposition. Completion is established at the actual implementation/proof owner and then at the parent consumer. All original mathematical source requirements, complete version obligations, protected controls, timing budgets and later research delivery remain binding.
