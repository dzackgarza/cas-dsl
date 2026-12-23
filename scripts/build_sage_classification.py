#!/usr/bin/env python3
"""Build the versioned Sage parity classification artifacts from the inventory.

The inventory observer records source/runtime facts only.  This builder adds
the curated mathematical rulings, formal-owner obligations, many-to-many
callable correspondences and construction accounting.  It never reads the
retired research manifests or branches: every source row comes from the
versioned snapshot under data/sage-functionality/.
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import gzip
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "sage-functionality"
CLASSIFICATION = DATA / "classification-v1"
LEAN_REVISION = "ec1ca96e921ab09dd678e451b683c8420451768f"

SAGE_TUPLE = {
    "sage_version": "11.0.beta5",
    "source_revision": "de9e0b233fe5abb0a4f885e28ea1f4dc2b3e1d08",
    "python": "3.14.10",
    "interpreter": "/sage/.venv/bin/python3",
    "installed_root": "/sage/.venv/lib/python3.14/site-packages/sage",
}


def declaration(path, symbol, lines=None, note=None):
    entry = {
        "repository": "dzackgarza/lean-categories",
        "revision": LEAN_REVISION,
        "path": path,
        "symbol": symbol,
    }
    if lines:
        entry["lines"] = lines
    if note:
        entry["note"] = note
    return entry


def formal_question(question_id, owner, title, statement, needed_for, evidence=()):
    return {
        "id": question_id,
        "owner": owner,
        "title": title,
        "statement": statement,
        "needed_for": needed_for,
        "evidence": list(evidence),
        "status": "missing-formal-input",
    }


def load_jsonl_gz(path):
    rows = []
    with gzip.open(path, "rt") as fp:
        for line in fp:
            rows.append(json.loads(line))
    return rows


def load_json(path):
    return json.loads(Path(path).read_text())


def find_snapshot(explicit):
    if explicit:
        return Path(explicit).resolve()
    candidates = sorted(
        path
        for path in DATA.iterdir()
        if path.is_dir() and (path / "tuple.json").is_file()
    )
    if not candidates:
        raise SystemExit("no versioned inventory snapshot found")
    return candidates[0]


def source_row_index(rows):
    index = defaultdict(list)
    for row in rows:
        index[(row["source_path"], row["qualified_binding"])].append(row)
    return index


def pick(index, path, qualified, kind=None, line=None):
    matches = list(index.get((path, qualified), []))
    if kind is not None:
        matches = [row for row in matches if row["kind"] == kind]
    if line is not None:
        matches = [row for row in matches if row["line"] == line]
    if not matches:
        raise SystemExit(
            f"inventory row missing: {path}::{qualified} kind={kind} line={line}"
        )
    return matches[0]


def make_formal_questions():
    return [
        formal_question(
            "FQ-MONOID-ALGEBRA-RECOGNITION",
            "lean-categories",
            "Monoid-algebra functor, adjunction and exact recognition hypotheses",
            "State and prove, for a commutative coefficient ring R and monoid M, the free R-linearization functor R[-] : Mon -> Bialg_R together with its left adjoint / counit c_B : R[G(B)] -> B for the group-like elements G(B), and separately state the full-faithfulness/essential-image recognition criterion. The recognition criterion requires the actual connected/no-nontrivial-idempotent (and nonzero) hypotheses on R; do not state it for an arbitrary commutative ring. Keep the integral-domain specialization (Mathlib MonoidAlgebra.isGroupLikeElem_iff_mem_range_of) as a corollary, and record the separating counterexample R = F_2 x F_2, M = C_2 with x = e[1] + f[t], [x] - e[[1]] - f[[t]] in ker c_B.",
            "Algebras construction classification; #23 monoid-algebra ruling; #22 disconnected-base observations",
            [
                "LeanCategories/Algebra/MonoidAlgebra.lean:32-50 defines coefficient-sum augmentation and augmentation ideal only",
                "Mathlib MonoidAlgebra.isGroupLikeElem_iff_mem_range_of (integral-domain specialization)",
                "Observations constructions.monoid_algebra_counterexample; #23 comment 2026-12-12",
            ],
        ),
        formal_question(
            "FQ-ISOM-BITORSOR",
            "lean-categories",
            "Isom(X,Y) left/right Aut actions and codomain-side transporter",
            "Define Isom_C(X,Y) as the set/object of isomorphisms in a category C with its left Aut(Y)-action (postcomposition in the codomain) and right Aut(X)-action (precomposition in the domain), prove the actions commute, each is free and transitive on Isom(X,Y) when inhabited, and distinguish the codomain-side transporter from an unqualified transporter or an object-reconstruction map. Do not introduce a primitive O(L) node.",
            "Aut/Isom ruling #21; Sage transporter classification; asymmetric fixture",
            [
                "LeanCategories/Catalogue/Semantics/Algebra/Automorphisms.lean:82-100,336-370 gives Aut only",
                "LeanCategories/Foundation/IsoElements.lean:19-40 gives points over an underlying functor, not Isom bitorsor actions",
                "observations.aut_isom_bitorsor",
            ],
        ),
        formal_question(
            "FQ-MORPHISM-INDEX",
            "lean-categories",
            "Morphism index as finite cokernel cardinality",
            "For an admissible module morphism f : M -> N, define index(f) = |coker f| when finite using the cokernel object, the structural underlying-set functor and Core(Set) cardinality. Prove index(id_N) = 1, index(0 : M -> N) = |N| in the finite case, and the nontrivial finite-cokernel cases; compare explicitly with Mathlib's adopted Submodule/AddSubgroup index convention. Keep relative lattice index and enumeration lookup index as different operations.",
            "Index ruling #21; #22 index acceptance",
            [
                "LeanCategories/Catalogue/Semantics/Modules/Operations.lean:65,533,565 registers arrowsModulesCokernel and cokernel_codomain_cardinality",
                "LeanCategories/Catalogue/Semantics/Foundation/Cardinality.lean:81-87",
                "observations.index.morphism_index; #21 body",
            ],
        ),
        formal_question(
            "FQ-CLASSIFIER-LIFT",
            "lean-categories",
            "Structure on a point as a classifier lift with comparison",
            "For a classifier p : E -> C and an object x : 1 -> C, define a structure on x as a lift x~ : 1 -> E with an isomorphism/comparison p o x~ ~ x. State when cartesian transport or lifting along a morphism is asserted (only when required), and require structured algorithms to consume the selected lift rather than a same-named tag or existence predicate.",
            "Classifier-lift fixtures and construction classification #23",
            [
                "LeanCategories/CategoryTheory/OneCat/Classifier.lean:53-89 defines Classifier/forget/IsProperty/IsStructure",
                "LeanCategories/Catalogue/Registry/Entry.lean:83-93 defines LiftEntry separately for route evidence",
            ],
        ),
        formal_question(
            "FQ-CONSTRUCTIONS-CLASSIFIERS",
            "lean-categories",
            "Classifying-fibre interface for CartesianProducts, DualObjects, Filtered, Graded, Homsets, IsomorphicObjects, Metric, Quotients, Realizations, SignedTensorProducts, Subobjects, Subquotients, Super, TensorProducts, Topological and WithRealizations",
            "For each functorial construction in the pinned Sage source enumerate and classify its object/arrow hypotheses, parameters, variance, selected structure/lift, defining maps, universal data, coherent comparisons and lawful continuations at the formal owner; distinguish property classifiers, chosen structure classifiers and constructions. Record the exact missing input for each construction whose output data or classifier fibre is not yet formalized in lean-categories.",
            "Construction classification #23; #22 future execution",
            [
                "LeanCategories/CategoryTheory/OneCat/Classifier.lean:53-89",
                "LeanCategories/Catalogue/Semantics/LatticeRefinements.lean:38,115-120",
                "Snapshot constructions.json enumerated 17 loaded construction categories",
            ],
        ),
        formal_question(
            "FQ-STANDARD-R-N",
            "lean-categories",
            "General standard(R,n) constructor and coordinate order",
            "Replace any fixed rank-two fixture by a general standard(R,n) construction with parameters the base ring R and coordinate index/order data; test coordinate order and basis identification at the constructor, preserving the ordered basis and any dimension parameter separately from intrinsic form data. No such general standard(R,n) exists in the pinned Sage source; record the exact accepted declaration or missing formal input.",
            "Properties/presentations ruling #21 and re-observation of standard/rankTwo",
            [
                "Snapshot source search: no global rankTwo or standard(R,n) constructor in pin",
                "LeanCategories/Modules/Bilinear/Valued/Based.lean:88-104 defines standardIso/standardForm/gramMatrix for a chosen ordered basis",
                "observations.forms_lattices.ordered_basis_grams",
            ],
        ),
        formal_question(
            "FQ-MODULE-NEIGHBOURHOOD",
            "lean-categories",
            "Module-neighbourhood interface: base, actions, symmetry, morphisms and transport",
            "State for each module operation its base ring, left/right actions, symmetry hypotheses (left versus right versus symmetric bimodule), morphism conditions and parameter preservation, with no hierarchy edge equating Modules(R) and Bimodules(R,R) and with LeftModules(R) kept one-sided. Record the comparison/transport between rational bimodules and vector spaces when allowed; reject a parent lacking the two-sided interface.",
            "Module-neighbourhood ruling #21/#23; #22 acceptance",
            [
                "LeanCategories/Modules/Total.lean:55-118 records reindexing and underlying_obj_reindex",
                "LeanCategories/Catalogue/Registry/Entry.lean:529-536 distinguishes structural forgetful routes from parameter projections",
                "observations.module_neighbourhood; #22 body",
            ],
        ),
        formal_question(
            "FQ-UNDERLYING-OBJECT-FUNCTORS",
            "lean-categories",
            "Named forgetful/underlying-set routes and faithfulness claims",
            "For each structured category used here (Groups, Modules, Bimodules/LeftModules, formed/bilinear modules, lattices, finite/countable sets) register its named underlying-set functor and record separately the claims: transport along an isomorphism, (co)cartesian lifting, and faithfulness. Cardinality and the finite F_2 specimen must apply the selected underlying-set functor on the same object rather than call a same-named leaf method.",
            "Underlying objects ruling #21; cardinality composite fixture",
            [
                "LeanCategories/Catalogue/Registry/Entry.lean:529-536",
                "LeanCategories/Catalogue/Semantics/Foundation/PowerSets.lean:59-61,401-414",
                "LeanCategories/Catalogue/Semantics/Modules/Operations.lean:61",
                "LeanCategories/Catalogue/Semantics/Lattices/Valued/Catalogue.lean:45-48",
            ],
        ),
        formal_question(
            "FQ-MANY-TO-MANY-CORRESPONDENCE-SCHEMA",
            "cas-dsl",
            "Schema for many-to-many Sage callable/operation correspondence",
            "Retain the versioned many-to-many correspondence between inventory source rows and accepted mathematical operations, with each relation carrying its supported input fragment and disposition. No bijection to catalogue categories, category names, or name-equality merging is allowed; unresolved rows retain a precise question or exclusion.",
            "Classification accounting #19/#21/#23",
            [
                "data/sage-functionality/classification-v1/callable-correspondences.json",
                "Snapshot source-bindings stable IDs",
            ],
        ),
    ]


def formal_questions_json(questions):
    return {"schema": 1, "tuple": SAGE_TUPLE, "questions": questions}


def make_rulings():
    rulings = []

    def add(r):
        rulings.append(r)

    add(
        {
            "id": "R21-CARDINALITY",
            "issue": 21,
            "title": "Cardinality is one Core(Set) -> Disc(Card) operation inherited through the selected underlying-set functor",
            "statement": "Cardinality is the single mathematical operation card : Core(Sets) -> Disc(Card). Groups, modules, lattices and formed modules inherit this operation through their named underlying-set functor U; a Sage method .cardinality() is a fused realization of card o U on its supported fragment, never a new mathematical owner. The finite field F_2 specimen uses the actual object and its underlying-set projection: Set(GF(2)).cardinality() = 2, VectorSpace(GF(2), 3) cardinality = 2^3 = 8, and the same composite applies to finite modules and formed/lattice objects on the same object.",
            "hypotheses": "A structured object X with its selected underlying-set functor U_C : C -> Sets. A Sage .cardinality() row is classified only for the input fragment where it actually computes the cardinality of U_C(X) (finite or selected infinite family).",
            "classification": {
                "owner_operation": "fun.sets.cardinality / meth.cardinality",
                "source_target": "Core(Set) -> Discrete(Card)",
                "result_data": "A cardinal object; no chosen enumeration",
                "next_use": "Cardinal arithmetic/comparison and finite/countable admission; does not supply a ranking",
                "many_to_many": "Many Sage .cardinality entry points realize this one operation on their supported fragments; no per-category primitive owner is created.",
            },
            "accepted_declarations": [
                declaration(
                    "LeanCategories/Foundation/Cardinality.lean",
                    "LeanCategories.Foundation.cardinality",
                    "28-34",
                    "The underlying Core(Type) cardinality functor",
                ),
                declaration(
                    "LeanCategories/Catalogue/Semantics/Foundation/Cardinality.lean",
                    "CasCatalogue.Foundation.Cardinality.setsCardinality",
                    "81-87",
                ),
                declaration(
                    "LeanCategories/Catalogue/Semantics/Foundation/Cardinality.lean",
                    "normalized_registry .functor FunctorId.setsCardinality; normalized_registry .method meth.cardinality",
                    "155-174",
                ),
                declaration(
                    "LeanCategories/Catalogue/Registry/Entry.lean",
                    "FunctorEntry.structural",
                    "529-536",
                    "Only named underlying/forgetful routes inherit methods; parameter projections do not.",
                ),
            ],
            "formal_questions": [
                {
                    "id": "FQ-UNDERLYING-OBJECT-FUNCTORS",
                    "claim": "Record explicit underlying-set functor routes for each structured category listed above so inheritance is checked at the owner rather than by name.",
                }
            ],
            "evidence": [
                {
                    "kind": "sage_observation",
                    "locator": "data/sage-functionality/classification-v1/observations.json#cardinality",
                    "description": "Pinned Sage 11.0.beta5: Set(GF(2)) -> 2, VectorSpace(GF(2),3) -> 8 and Set(VectorSpace(...)) -> 8; finite Z/6 module rank 2 -> 36; free ZZ module -> +Infinity; FiniteEnumeratedSet -> 2.",
                },
                {
                    "kind": "sage_source",
                    "locator": "sage/sets/set.py:666; sage/modules/free_module.py:2655; sage/categories/finite_groups.py:81; sage/categories/modules_with_basis.py:1192",
                    "description": "Multiple source entry points with one mathematical operation; each row is retained under its stable inventory ID in callable-correspondences.json.",
                },
            ],
            "correspondence_operations": ["op.core_set_cardinality"],
        }
    )

    add(
        {
            "id": "R21-INDEX",
            "issue": 21,
            "title": "Morphism index is finite cokernel cardinality; enumeration lookup and relative index are different operations",
            "statement": "For an admissible module map f : M -> N, morphism index is |coker f| when finite, obtained from the cokernel object, its underlying-set functor and cardinality. Enumeration lookup index is the rank/unrank supplied by a chosen enumeration (EnumeratedSets.ParentMethods.rank/unrank; default rank may return None). Sage FreeModule_generic_pid.index_in is a relative index of embedded free modules/PID lattices: it equals the morphism index only for contained equal-rank integral lattices, can return a non-integer ratio 12/7 for non-contained equal-rank lattices, and returns +Infinity for a proper subspace over a field. These are not interchangeable operations.",
            "hypotheses": "Morphism index requires a module map with finite cokernel (or handles infinite/undefined cases distinctly); enumeration index requires a chosen enumeration/presentation; relative index requires the same ambient vector space and base ring/containment hypotheses.",
            "classification": {
                "owner_operation": "morphism-index composite (coker, U, cardinality)",
                "source_target": "admissible module maps -> Card when finite",
                "result_data": "cardinal of coker f; separate from a selected enumeration index",
                "next_use": "index of identity is 1, zero map has |N| when finite, nontrivial finite cokernel; relative index cannot be used as morphism index off its fragment",
            },
            "accepted_declarations": [
                declaration(
                    "LeanCategories/Catalogue/Semantics/Modules/Operations.lean",
                    "FunctorId.arrowsModulesCokernel; FunctorId.arrowsModulesCokernel registration",
                    "65,565",
                ),
                declaration(
                    "LeanCategories/Catalogue/Semantics/Modules/Operations.lean",
                    "CasCatalogue.Modules.Operations.cokernel_codomain_cardinality",
                    "533",
                ),
                declaration(
                    "LeanCategories/Catalogue/Semantics/Foundation/Rankings.lean",
                    "CasCatalogue.Foundation.Rankings.rankedFin / indexMap / nthMap",
                    "28-40,82-103",
                    "Selected enumeration index rows, distinct from morphism index.",
                ),
                declaration(
                    "LeanCategories/Foundation/Sets.lean",
                    "RankingData (rank, unrank, indexOf, nth, le)",
                    "127-170",
                ),
            ],
            "formal_questions": [
                {
                    "id": "FQ-MORPHISM-INDEX",
                    "claim": "Define the finite cokernel cardinality index operation and prove Mathlib-convention comparisons and identity/zero/nontrivial-cokernel equations.",
                }
            ],
            "evidence": [
                {
                    "kind": "sage_observation",
                    "locator": "data/sage-functionality/classification-v1/observations.json#index",
                    "description": "Pinned Sage: N.index_in(N)=1; diag(2,3) image index 6; A2_in_A1=12/7 and A1_in_A2=7/12 with discriminants 4 and 49/36; proper subspace of QQ^2 has index +Infinity; FiniteEnumeratedSets example rank(3)=2, rank(99)=None, unrank(99) raises ValueError; different enumerations of {1,2,3} give different ranks.",
                },
                {
                    "kind": "sage_source",
                    "locator": "sage/categories/enumerated_sets.py:762,793; sage/modules/free_module.py:4005,3557; sage/misc/functional.py:1661",
                    "description": "Name collision rank: enumeration lookup alias, FreeModule_generic.rank method and free function rank(matrix/module) are distinct rows/operations.",
                },
                {
                    "kind": "formal_boundary",
                    "locator": "Mathlib Submodule.index/AddSubgroup.index convention comparison requested in FQ-MORPHISM-INDEX",
                    "description": "The finite-cokernel index formulas are mathematically justified; the formal owner comparison is recorded as missing input rather than claimed as an accepted declaration.",
                },
            ],
            "correspondence_operations": [
                "op.morphism_index",
                "op.enumeration_lookup_index",
                "op.module_and_matrix_rank",
            ],
        }
    )

    add(
        {
            "id": "R21-AUT-ISOM",
            "issue": 21,
            "title": "Aut/Isom bitorsor actions and codomain-side transporter",
            "statement": "Aut(X) is the core automorphism-group functor and Isom(X,Y) (when inhabited) carries distinct left Aut(Y) postcomposition and right Aut(X) precomposition actions. The actions commute, each is free and transitive, and are not identified with one another; the historical Sage transporter was classified as codomain-side. O(L) is an automorphism group of a formed/lattice object, not a primitive node.",
            "hypotheses": "X and Y are objects of a fixed category C; Isom(X,Y) is the set/object of isomorphisms; Aut(X) = Isom(X,X). The actions are on the actual isomorphism data, not on carriers or names.",
            "classification": {
                "owner_operation": "Aut : Core(C) -> Grp and Isom(X,Y) bitorsor actions",
                "result_data": "automorphism group, left/right actions, transporter classified by codomain side",
                "next_use": "conjugation, stabilizers, isometry group as Aut of the formed object",
            },
            "accepted_declarations": [
                declaration(
                    "LeanCategories/Catalogue/Semantics/Algebra/Automorphisms.lean",
                    "CasCatalogue.Algebra.Automorphisms.automorphisms (Aut : Core(C) -> Grp)",
                    "82-100,336-370,549",
                ),
                declaration(
                    "LeanCategories/Catalogue/Semantics/Algebra/AutomorphismArrows.lean",
                    "forward, backward, forward_conjugate, backward_conjugate",
                    "44-82",
                ),
                declaration(
                    "LeanCategories/Catalogue/Semantics/Foundation/CoreIsomorphisms.lean",
                    "CasCatalogue.Foundation.CoreIsomorphisms.setsIso",
                    "42-45",
                ),
            ],
            "formal_questions": [
                {
                    "id": "FQ-ISOM-BITORSOR",
                    "claim": "Formalize the two commuting free/transitive Aut actions on Isom(X,Y) and distinguish the codomain-side transporter; O(L) is not a primitive node.",
                }
            ],
            "evidence": [
                {
                    "kind": "fixture",
                    "locator": "data/sage-functionality/classification-v1/observations.json#aut_isom_bitorsor",
                    "description": "Asymmetric fixture X={0,1,2}, Y={a,b,c}, f:0->a,1->b,2->c, alpha=(1 2) in Aut(X), beta=(a b) in Aut(Y): left beta o f = {0->b,1->a,2->c} differs from right f o alpha = {0->a,1->c,2->b}; the actions commute, each has trivial stabilizer of f and orbit size 6.",
                },
                {
                    "kind": "sage_source",
                    "locator": "sage/quadratic_forms/quadratic_form__automorphisms.py:288; sage/quadratic_forms/quadratic_form.py:465",
                    "description": "Sage QuadraticForm.automorphism_group is an automorphism/isometry group realization on the form presentation.",
                },
            ],
            "correspondence_operations": ["op.automorphism_group"],
        }
    )

    add(
        {
            "id": "R21-UNDERLYING-OBJECTS",
            "issue": 21,
            "title": "Underlying objects are named forgetful functors; transport, lifting and faithfulness are distinct claims",
            "statement": "Each structured category's underlying object is read through a specifically named forgetful functor. Transport along an isomorphism, (co)cartesian lifting along a structure map, and faithfulness of the forgetful functor are distinct mathematical claims; none is inferred from a same-named method, a class hierarchy edge, or an equal carrier. Parameter projections (fibre to base/value) are not underlying-set routes.",
            "hypotheses": "A structured category C with a declared structural functor U : C -> D; claims are checked at that declaration and its laws.",
            "classification": {
                "owner_operation": "named structural forgetful functors and their laws",
                "result_data": "selected functor, object/morphism action, faithfulness/lifting status where established",
                "next_use": "inherited cardinality, membership, morphism transport and comparison cells",
            },
            "accepted_declarations": [
                declaration(
                    "LeanCategories/Catalogue/Registry/Entry.lean",
                    "FunctorEntry.structural and its docstring distinguishing underlying/forgetful functors from parameter projections",
                    "529-536",
                ),
                declaration(
                    "LeanCategories/Catalogue/Semantics/Foundation/PowerSets.lean",
                    "FunctorId.booleanAlgebrasForget / linearOrdersForget / partialOrdersForget and registrations",
                    "59-61,401-414",
                ),
                declaration(
                    "LeanCategories/Catalogue/Semantics/Lattices/Valued/Catalogue.lean",
                    "FunctorId.latticeFormForget / integralLatticeForget",
                    "45-48",
                ),
                declaration(
                    "LeanCategories/Catalogue/Semantics/Modules/Operations.lean",
                    "FunctorId.subobjectsModulesForget",
                    "61",
                ),
            ],
            "formal_questions": [
                {
                    "id": "FQ-UNDERLYING-OBJECT-FUNCTORS",
                    "claim": "Register the remaining named underlying-set routes and keep transport, lifting and faithfulness as separate claims.",
                }
            ],
            "evidence": [
                {
                    "kind": "formal_boundary",
                    "locator": "data/sage-functionality/classification-v1/observations.json#cardinality",
                    "description": "F_2 specimen checks the actual object via Set(GF(2)) and Set(VectorSpace(GF(2),3)), not a category name or test-side replacement.",
                }
            ],
            "correspondence_operations": ["op.core_set_cardinality"],
        }
    )

    add(
        {
            "id": "R21-FORMS-LATTICES",
            "issue": 21,
            "title": "Forms and lattices: nondegenerate is not unimodular; Gram matrices require an ordered basis; isometry group is Aut",
            "statement": "Nondegeneracy (trivial left/right radical or bijective adjoint on the declared side) and unimodularity (perfectness/integral duality degree) are distinct properties. A Gram matrix requires an explicitly ordered basis/presentation; changing the ordered basis changes the matrix by congruence and does not change the intrinsic object or its discriminant. An isometry group is the automorphism group of the formed/lattice object, not a separate primitive node.",
            "hypotheses": "Base ring/field, module/lattice carrier, bilinear or quadratic form, chosen ordered basis for a coordinate Gram matrix; symmetries/nondegeneracy declared per side where relevant.",
            "classification": {
                "owner_operation": "intrinsic formed/lattice object; coordinate Gram matrix is presentation data; IsometryGroup = Aut of formed object",
                "result_data": "intrinsic form/module plus selected ordered basis and Gram matrix; nondegeneracy/unimodularity classifiers",
                "next_use": "isometries as automorphisms; discriminant/dual/quotient computations; no correctness from a bare numerical scalar",
            },
            "accepted_declarations": [
                declaration(
                    "LeanCategories/Modules/Bilinear/Valued/Fixed.lean",
                    "IsLeftNondegenerate, IsRightNondegenerate, IsNondegenerate",
                    "388-398",
                ),
                declaration(
                    "LeanCategories/Modules/Quadratic/Valued/Fixed.lean",
                    "IsNondegenerate",
                    "109-118",
                ),
                declaration(
                    "LeanCategories/Catalogue/Semantics/LatticeRefinements.lean",
                    "Classifiers bilUnimodular / bilEven / bilFinite / bilFree and unimodularClassifierDeclaration",
                    "32-38,91-120",
                ),
                declaration(
                    "LeanCategories/Modules/Bilinear/Valued/Based.lean",
                    "standardIso, standardForm, gramMatrix, gramMatrixFunctor",
                    "86-138",
                    "Gram matrix is defined from the selected ordered basis/coordinate presentation.",
                ),
                declaration(
                    "LeanCategories/Catalogue/Semantics/Lattices/Valued/Expressions.lean",
                    "UnimodularLattice, IntegralLattice, LatticeFormForget",
                    "15-75",
                ),
            ],
            "formal_questions": [
                {
                    "id": "FQ-STANDARD-R-N",
                    "claim": "General standard(R,n) with ordered coordinates replaces rank-two fixtures; coordinate order is tested at the constructor.",
                }
            ],
            "evidence": [
                {
                    "kind": "sage_observation",
                    "locator": "data/sage-functionality/classification-v1/observations.json#forms_lattices",
                    "description": "Pinned Sage: IntegerLattice([[1,0],[0,1]]).is_unimodular() True, [[2,0],[0,3]] False with Gram [4 0;0 9]; same lattice with B and BU (det U=1) yields Gram [1 0;0 1] vs [2 1;1 1], same volume/discriminant; zero Gram form has det 0; Q1/Q2 diagonal quadratic forms have different ordered Gram matrices and automorphism group order 4.",
                },
                {
                    "kind": "sage_source",
                    "locator": "sage/modules/free_module_integer.py:527; sage/quadratic_forms/quadratic_form.py:1187; sage/quadratic_forms/quadratic_form__automorphisms.py:288",
                    "description": "Sage is_unimodular uses volume==1 on an integer lattice; Gram_matrix is basis-dependent; automorphism_group returns matrix automorphisms of the form.",
                },
            ],
            "correspondence_operations": [
                "op.form_gram_matrix",
                "op.unimodular_lattice",
                "op.automorphism_group",
            ],
        }
    )

    add(
        {
            "id": "R21-PROPERTIES-PRESENTATIONS",
            "issue": 21,
            "title": "Finite/Countable are properties; FinEnum/Encodable/ranking are chosen presentations",
            "statement": "Finiteness and countability are property classifiers on sets (fibres are proposition-valued up to isomorphism). An enumerated set/FinEnum, an Encodable/AAC encoding, or a ranking are chosen presentations: they select an encoding/index map with actual data and laws. A chosen enumeration is not required to construct a countable carrier, does not change cardinality, and different enumerations of the same carrier are different objects/structures. A general standard(R,n) replaces rankTwo and tests coordinate order at the constructor.",
            "hypotheses": "Property classifiers use the full-subcategory/subobject property shadow; presentations carry their chosen encoding/ranking data and actual inverse law (decode2/realized positions where needed).",
            "classification": {
                "owner_operation": "clf.sets.finite, clf.sets.countable (properties); EnumeratedSets / RankingData / Encodable (selected presentations)",
                "result_data": "property witness vs chosen encoding/ranking with index/nth/order maps",
                "next_use": "ranking/nth only where presentation selected; cardinality/property do not choose a ranking; standard(R,n) constructor carries ordered parameters",
            },
            "accepted_declarations": [
                declaration(
                    "LeanCategories/CategoryTheory/OneCat/Classifier.lean",
                    "Classifier, Classifier.ofProperty, IsProperty, IsStructure",
                    "53-89",
                ),
                declaration(
                    "LeanCategories/Catalogue/Semantics/Foundation/Finiteness.lean",
                    "ClassifierId.setsFinite / prop.is_finite",
                    "16-39",
                ),
                declaration(
                    "LeanCategories/Foundation/Sets.lean",
                    "CountableSetCat, EnumeratedSetCat, RankingData, toEncodableFin/Nat",
                    "35-65,127-309",
                ),
                declaration(
                    "LeanCategories/Catalogue/Semantics/Foundation/Expressions.lean",
                    "CountableSets = .classifierTotal setsCountable; EnumeratedSets = .classifierTotal setsEnumerated",
                    "13-14",
                ),
                declaration(
                    "LeanCategories/Catalogue/Semantics/Foundation/CatalogueRegistration.lean",
                    "classifier registrations for setsFinite / setsCountable / setsEnumerated and finite/enumerated-to-countable functors",
                    "26-41,109-186",
                ),
            ],
            "formal_questions": [
                {
                    "id": "FQ-STANDARD-R-N",
                    "claim": "General standard(R,n) replaces rankTwo; coordinate order tested at the constructor.",
                }
            ],
            "evidence": [
                {
                    "kind": "sage_observation",
                    "locator": "data/sage-functionality/classification-v1/observations.json#index.enum_presentation_ranks",
                    "description": "FiniteEnumeratedSet([3,1,2]) and FiniteEnumeratedSet([1,2,3]) have different lists and different rank values for the same elements; rank can be None; unrank out of range raises ValueError.",
                },
                {
                    "kind": "sage_observation",
                    "locator": "data/sage-functionality/classification-v1/observations.json#module_neighbourhood.categories_basic",
                    "description": "Sage pinned source has Sets().Finite() and Sets().Enumerated() as distinct axioms/categories, Finite is not a subcategory of Enumerated, and has no Sets().Countable() method (recorded Sage discrepancy; formal owner has the countability classifier).",
                },
                {
                    "kind": "sage_observation",
                    "locator": "data/sage-functionality/classification-v1/observations.json#forms_lattices.ordered_basis_grams",
                    "description": "Ordered basis changes Gram matrix while preserving intrinsic lattice/discriminant.",
                },
            ],
            "correspondence_operations": [
                "op.enumeration_lookup_index",
                "op.properties_finite",
            ],
        }
    )

    add(
        {
            "id": "R21-WRONG-OPERATION",
            "issue": 21,
            "title": "A numerically right answer through the wrong operation is a defect; alternative algorithms need no new comparison",
            "statement": "Classification is by the selected mathematical operation, domain, parameters and result data. A numerically correct scalar obtained through a different operation or composite (e.g. relative index for cokernel cardinality off its contained-lattice fragment, a test-side cardinality call instead of the object's underlying-set projection, or class-name search instead of source evidence) is a defect. Alternative algorithms realizing the same fixed operation on the same fragment need no new operation/comparison; record the supported input fragment and result relation.",
            "hypotheses": "The fixed question/operation and admissible input fragment are known; compare via actual typed result and defining data, not printed names or scalar equality alone.",
            "classification": {
                "owner_operation": "operation identity plus supported input fragment",
                "result_data": "typed result and continuations; scalar-only answers insufficient for stronger claims",
                "next_use": "defect attribution distinguishes missing definition, inexpressible operation, missing realization and wrong result",
            },
            "accepted_declarations": [
                declaration(
                    "LeanCategories/Catalogue/Semantics/Modules/Operations.lean",
                    "cokernel_codomain_cardinality",
                    "533",
                    "Example of a checked result relation that must be applied to the actual cokernel object.",
                ),
                declaration(
                    "LeanCategories/Catalogue/Registry/Entry.lean",
                    "FunctorEntry.structural docstring rejecting parameter projection as method inheritance",
                    "529-536",
                ),
            ],
            "formal_questions": [],
            "evidence": [
                {
                    "kind": "fixture",
                    "locator": "data/sage-functionality/classification-v1/fixtures.json#assertions",
                    "description": "Named negative controls: relative index 12/7 is not a cardinal; FiniteEnumeratedSet ranks differ under re-enumeration; Q1/Q2 Gram matrices differ under coordinate order; candidate source rows retain non-construction dispositions.",
                }
            ],
            "correspondence_operations": ["op.morphism_index"],
        }
    )

    add(
        {
            "id": "R23-ALGEBRAS-FUNCTOR",
            "issue": 23,
            "title": "C.Algebras(R) is free R-linearization; Monoids.Algebras recognition distinguishes functor/adjunction existence from connected-base recognition",
            "statement": "C.Algebras(R) in Sage is the free R-linearization / algebra functorial construction on a multiplicative or additive base category C (e.g. Monoids -> Bialg_R for monoid algebras), not the category Alg(C) of algebra objects in C and not the ordinary associative unital algebra category Algebras(R) over R. For monoids, the monoid-algebra functor R[-] : Mon -> Bialg_R and its group-like adjacency/counit exist generally; the stronger recognition of the essential image by the group-like adjunction/counit requires actual connected-base hypotheses (nonzero commutative R with no nontrivial idempotents), with integral domains as a specialization. Over disconnected R the counit can fail to be an isomorphism even though R[M] is in the essential image. Record the exact formal input FQ-MONOID-ALGEBRA-RECOGNITION rather than conflating existence and recognition.",
            "hypotheses": "C a concrete category with multiplicative or additive structure and R a coefficient ring; object C.Algebras(R) is the free R-module on C with induced structure; monoid-algebra recognition needs nonzero connected R (no nontrivial idempotents) and M a monoid (or group specialization).",
            "classification": {
                "owner_operation": "free R-linearization functor R[-] (Algebras construction); monoid algebra R[-]: Mon -> Bialg_R; group-like adjunction/counit",
                "parameters": "base ring R (preserved, not default ZZ); base category C and its multiplicative/additive port; monoid M",
                "result_data": "free R-module with basis C, multiplication from C, unit, bialgebra coproduct/counit on monoid basis, augmentation, group-like unit/counit and transposes",
                "next_use": "coefficient inclusion, linear extension with colliding basis images, Hopf operations, transposes; recognition only under stated hypotheses",
                "dotted_receiver": "Monoids.Algebras is a class receiver/functor-value constructor, not a parsed dotted string; Monoids().Algebras(QQ) is a category instance.",
            },
            "accepted_declarations": [
                declaration(
                    "LeanCategories/Algebra/MonoidAlgebra.lean",
                    "MonoidAlgebra.augmentation, augmentation_single, augmentationIdeal",
                    "26-57",
                    "Defines coefficient-sum augmentation and ideal; does not by itself state the adjunction or recognition theorem.",
                ),
                declaration(
                    "LeanCategories/Catalogue/Semantics/Algebra/Algebras.lean",
                    "AlgebrasExpr / algebrasCategory (coslice K ↓ CommRing) and algebrasForget",
                    "16-84",
                    "This is the commutative K-algebra category family, distinct from Sage C.Algebras(R) free linearization.",
                ),
                declaration(
                    "LeanCategories/Catalogue/Semantics/Algebra/Automorphisms.lean",
                    "Aut and units constructions only",
                    "349-371",
                    "No monoid-algebra recognition theorem is in this file.",
                ),
            ],
            "formal_questions": [
                {
                    "id": "FQ-MONOID-ALGEBRA-RECOGNITION",
                    "claim": "State existence of the monoid-algebra functor/adjunction separately from essential-image recognition with connected/no-extra-idempotent nonzero R hypotheses and the F2xF2 separating counterexample.",
                }
            ],
            "evidence": [
                {
                    "kind": "sage_source",
                    "locator": "sage/categories/algebra_functor.py:467-490,640-668; sage/categories/monoids.py:484-529; sage/categories/algebra_functor.py:92-110",
                    "description": "Sage defines AlgebraFunctor/AlgebrasCategory as the free algebra functorial construction; the source explicitly notes Sets().example().algebra(QQ) is in Sets.Algebras(QQ) but not in Algebras(QQ).",
                },
                {
                    "kind": "sage_observation",
                    "locator": "data/sage-functionality/classification-v1/observations.json#constructions",
                    "description": "Pinned Sage: Monoids().Algebras(QQ) is a category with super categories BialgebrasWithBasis, Semigroups.Algebras, Magmas.Unital.Algebras; Sets().Algebras(QQ) has VectorSpaces.WithBasis super and its example is not in Algebras(QQ); MonoidAlgebras(QQ) is identical to Monoids().Algebras(QQ); Algebras(QQ) differs from UnitalAlgebras(QQ) and AssociativeAlgebras(QQ) (not a subcategory relation).",
                },
                {
                    "kind": "mathematical_proof",
                    "locator": "observations.constructions.monoid_algebra_counterexample",
                    "description": "Over R=F2xF2 with e=(1,0), f=(0,1) and C2={1,t}, x=e[1]+f[t] is group-like and not a basis element; [x]-e[[1]]-f[[t]] lies in ker c_B, so the evaluation counit is not an isomorphism. Over a nonzero commutative ring with no nontrivial idempotents, group-like coefficient equations force exactly one coefficient to be 1.",
                },
            ],
            "correspondence_operations": ["op.algebra_functor_value"],
        }
    )

    add(
        {
            "id": "R23-CLASSIFIER-LIFT",
            "issue": 23,
            "title": "Structures and construction objects are selected classifier lifts, not names or tags",
            "statement": "A structure on an object x : 1 -> C is a lift x~ : 1 -> E of x to a classifier p : E -> C together with comparison p o x~ ~ x. A property-valued classifier has proposition-valued (or full-subcategory) fibre; a chosen structure retains actual lift/comparison/coherence data. Cartesian transport or lifting is claimed only when the required cartesian condition is established. Structured algorithms are unavailable without the lift; a tag, class name, or same-spelled property on another host does not supply it.",
            "hypotheses": "Classifier p : E -> C over the host category C; point/object x; for structured classifications, actual lift and comparison.",
            "classification": {
                "owner_operation": "classifier total/forget plus lift/comparison data",
                "result_data": "lift x~ and comparison p o x~ ~ x; property vs chosen structure distinguished",
                "next_use": "transport/lifting only under declared cartesian hypotheses; no algorithm from bare tag",
            },
            "accepted_declarations": [
                declaration(
                    "LeanCategories/CategoryTheory/OneCat/Classifier.lean",
                    "Classifier, Classifier.forgetFunctor, IsProperty, IsStructure, isoOfIsProperty, eq_of_isStructure",
                    "53-125",
                ),
                declaration(
                    "LeanCategories/Catalogue/Registry/Entry.lean",
                    "LiftEntry and Certification of lifts",
                    "83-93",
                ),
            ],
            "formal_questions": [
                {
                    "id": "FQ-CLASSIFIER-LIFT",
                    "claim": "Define lift/comparison data for a structure on a point and cartesian transport/lifting hypotheses at the classifier owner.",
                }
            ],
            "evidence": [
                {
                    "kind": "sage_observation",
                    "locator": "data/sage-functionality/classification-v1/observations.json#module_neighbourhood.categories_basic",
                    "description": "Sage Finite and Enumerated are distinct classifier/full-subcategory-like categories; Facade is framework bookkeeping rather than a mathematical property.",
                }
            ],
            "correspondence_operations": [],
        }
    )

    add(
        {
            "id": "R23-MODULE-NEIGHBOURHOOD",
            "issue": 23,
            "title": "Module neighbourhood: base, actions, symmetry and morphisms per operation, with dotted receiver evidence",
            "statement": "For modules, state the base ring, left/right actions, symmetry hypotheses and morphism conditions per operation. No Sage hierarchy edge gives Modules(R) = Bimodules(R,R); LeftModules(R) stays one-sided; VectorSpaces(QQ) preserves its field parameter QQ. Modules(QQ) is in fact dispatched by Sage to VectorSpaces(QQ), while Modules(QQ, dispatch=False) still has super category Bimodules(QQ,QQ); Bimodules(R,R) has the two one-sided super categories. A noncommutative ring with rs != sr must be handled only on a provider with the two-sided interface; a twisted bimodule over QQ(i) with right action x·s = x sigma(s) (sigma conjugation) is not symmetric: i·1=i while 1·i=1·sigma(i)=-i. Rational bimodules are equivalent to rational vector spaces with a comparison map, but the transport is allowed only with that actual comparison (not by name equality).",
            "hypotheses": "Ring R (not assumed commutative), base module M, declared left/right actions (one-sided or commuting), symmetry condition rx=xr only where explicitly satisfied; fields for vector-space specialization.",
            "classification": {
                "owner_operation": "module/bimodule structure with base, port and symmetry; vector-space transport via comparison",
                "parameters": "base ring preserved: VectorSpaces(QQ) keeps QQ; LeftModules(R) one-sided; Modules(R) and Bimodules(R,R) distinct rows",
                "result_data": "selected actions, morphisms preserving the declared actions, comparison map for rational bimodule <-> vector space transport",
                "next_use": "no inference from hierarchy edge; reject parent lacking two-sided interface; twisted action not symmetric",
            },
            "accepted_declarations": [
                declaration(
                    "LeanCategories/Modules/Total.lean",
                    "ModulesOverRings.reindex, underlying_obj_reindex",
                    "55-118",
                ),
                declaration(
                    "LeanCategories/Catalogue/Semantics/Modules/Operations.lean",
                    "scalarAction, scalarAction_natural, scalarAction_reindex",
                    "90-121",
                ),
                declaration(
                    "LeanCategories/Catalogue/Semantics/Algebra/Ports.lean",
                    "additive versus multiplicative port discipline",
                    "20-35",
                ),
            ],
            "formal_questions": [
                {
                    "id": "FQ-MODULE-NEIGHBOURHOOD",
                    "claim": "State per-operation base/actions/symmetry/morphisms with no Modules(R)=Bimodules(R,R) hierarchy identity, one-sided LeftModules, field preservation and comparison-carrying rational bimodule transport.",
                }
            ],
            "evidence": [
                {
                    "kind": "sage_observation",
                    "locator": "data/sage-functionality/classification-v1/observations.json#module_neighbourhood",
                    "description": "Pinned Sage: Modules(QQ) is VectorSpaces(QQ) with base_ring QQ; Modules(QQ, dispatch=False) has super Bimodules(QQ,QQ); Modules(ZZ).super_categories() is [Bimodules(ZZ,ZZ)]; LeftModules(ZZ).super_categories() is [CommutativeAdditiveGroups()]; FreeAlgebra(QQ,2) has x*y != y*x and MatrixSpace(QQ,2) has E12*E21 != E21*E12, and modules over each are represented by Bimodules(R,R); quadratic field QQ(i) has nonsymmetric right action x·s=x sigma(s) with i·1=i != 1·i=-i.",
                },
                {
                    "kind": "sage_source",
                    "locator": "sage/categories/modules.py:33-180; sage/categories/left_modules.py:16-49; sage/categories/bimodules.py; sage/categories/algebra_functor.py:92-133",
                    "description": "Sage source explicitly warns that Modules over noncommutative rings is fuzzy, dispatches Modules(field) to VectorSpaces(field), and has LeftModules super CommutativeAdditiveGroups.",
                },
            ],
            "correspondence_operations": ["op.module_neighbourhood"],
        }
    )

    add(
        {
            "id": "R23-EXACT-HOSTS-AND-REOBSERVATIONS",
            "issue": 23,
            "title": "Same-spelled properties on different hosts; exact hosts and dotted-name re-observations",
            "statement": "Same-spelled properties on different hosts are distinct. Dotted Sage names are receiver evidence and are never parsed. Exact hosts in the pinned source: Cellular on finite dimensional algebras with basis (AssociativeUnitalAlgebras(R).WithBasis.FiniteRank in formal/host terminology; Sage call Algebras(R).FiniteDimensional().WithBasis().Cellular()); Stratified on graded Lie algebras (LieAlgebras(R).Graded().Stratified()); Supercocommutative on super coalgebras (Coalgebras(R).Super().Supercocommutative()); Supercommutative on super algebras (Algebras(R).Super().Supercommutative()); WellGenerated on finite complex reflection groups (ComplexReflectionGroups().Finite().WellGenerated()). Other re-observations: UnitalAlgebras(R) is nonassociative unital, not a subcategory of Algebras(R) (Algebras is a subcategory of UnitalAlgebras); FunctionFields has constant field QQ and no Sage transcendence_degree method although FunctionField(QQ,'t') is rational in one variable; Groupoid(G) is a parameterized category with underlying set G and super Sets, not a group category; KahlerAlgebras(R) is finite-dimensional graded algebras with basis plus Kahler package; MatrixAlgebras(R) is a plain category with super Algebras(R), and a MatrixSpace object is in Algebras(R) but not in MatrixAlgebras(R) (property vs presentation vs dimension distinction); DivisionRings() is Rings().Division() and Finite() equals Fields().Finite() by Wedderburn; order-distributivity on lattice posets is distinct from two-operation distributivity (Magmas & AdditiveMagmas).Distributive(); FiniteDimensional on modules is module-relative finite rank (not a property of the underlying set), and Monoids.Algebras is a functor value/class receiver, never parsed from a dotted name.",
            "hypotheses": "Pinned Sage 11.0.beta5 source revision de9e0b233fe5; exact host paths and category calls are recorded from source and runtime; formal host names must not substitute for the Sage receiver evidence.",
            "classification": {
                "owner_operation": "property classifiers and construction categories on their declared hosts",
                "result_data": "exact host category call, class/module, parent/super categories, and re-observed object membership/properties",
                "next_use": "fixtures assert exact host and property distinctions; no weaker rehosting or name parsing",
            },
            "accepted_declarations": [
                declaration(
                    "LeanCategories/Catalogue/Semantics/Foundation/Finiteness.lean",
                    "prop.is_finite classifier on Sets",
                    "28-39",
                ),
                declaration(
                    "LeanCategories/Modules/Mathlib.lean",
                    "finiteRank (free with finite basis index, not Module.Finite)",
                    "38,242-255",
                ),
                declaration(
                    "LeanCategories/Catalogue/Semantics/Foundation/Cardinality.lean",
                    "meth.cardinality owner Sets",
                    "172-174",
                ),
            ],
            "formal_questions": [],
            "evidence": [
                {
                    "kind": "sage_observation",
                    "locator": "data/sage-functionality/classification-v1/observations.json#constructions",
                    "description": "Pinned runtime exact hosts: Cellular -> sage.categories.finite_dimensional_algebras_with_basis.FiniteDimensionalAlgebrasWithBasis.Cellular; Stratified -> sage.categories.graded_lie_algebras.GradedLieAlgebras.Stratified; Supercocommutative -> sage.categories.coalgebras.Coalgebras.Super.Supercocommutative; Supercommutative -> sage.categories.supercommutative_algebras.SupercommutativeAlgebras (alias to Algebras(QQ).Super().Supercommutative()); WellGenerated -> sage.categories.finite_complex_reflection_groups.FiniteComplexReflectionGroups.WellGenerated; plus all re-observations listed in observations.constructions.",
                },
                {
                    "kind": "sage_source",
                    "locator": "sage/categories/finite_dimensional_algebras_with_basis.py:1571,2020; sage/categories/graded_lie_algebras.py:33-60; sage/categories/coalgebras.py:262-286; sage/categories/supercommutative_algebras.py:17-45; sage/categories/finite_complex_reflection_groups.py:85-142; sage/categories/unital_algebras.py:24-53; sage/categories/function_fields.py:19-75; sage/categories/groupoid.py:18-79; sage/categories/kahler_algebras.py:24-85; sage/categories/matrix_algebras.py:17-39; sage/categories/division_rings.py:16-80; sage/categories/sets_cat.py:266-330,521-560,803-842; sage/categories/objects.py:24-63; sage/categories/lattice_posets.py:124-140",
                    "description": "Source declaration sites and docstrings establish the exact hosts and receiver semantics.",
                },
                {
                    "kind": "math_counterexample",
                    "locator": "observations.constructions.monoid_algebra_counterexample",
                    "description": "Same-spelled Algebra vs Algebras and Functor/Recognition distinctions are separated by the disconnected-ring counterexample.",
                },
            ],
            "correspondence_operations": [
                "op.properties_finite",
                "op.algebra_functor_value",
            ],
        }
    )

    return rulings


def make_correspondences(rows):
    index = source_row_index(rows)
    operations = {}

    def add_op(op_id, statement, owner, accepted=None, formal=None, evidence=None):
        operations[op_id] = {
            "id": op_id,
            "statement": statement,
            "owner": owner,
            "accepted_declarations": accepted or [],
            "formal_questions": formal or [],
            "evidence": evidence or [],
            "callables": [],
        }

    def add_callable(op_id, row, fragment, disposition, note):
        operations[op_id]["callables"].append(
            {
                "source_id": row["id"],
                "source_path": row["source_path"],
                "line": row["line"],
                "qualified_binding": row["qualified_binding"],
                "kind": row["kind"],
                "module": row["module"],
                "supported_input_fragment": fragment,
                "disposition": disposition,
                "note": note,
            }
        )

    add_op(
        "op.core_set_cardinality",
        "Cardinality card : Core(Sets) -> Disc(Card); structured categories inherit via their underlying-set functor.",
        "LeanCategories.Foundation.cardinality / CasCatalogue.Foundation.Cardinality.setsCardinality",
        [
            declaration(
                "LeanCategories/Catalogue/Semantics/Foundation/Cardinality.lean",
                "setsCardinality; meth.cardinality",
                "81-87,172-174",
            )
        ],
        [],
    )
    for path, qual, kind, line, frag, disp, note in [
        (
            "sage/sets/set.py",
            "Set_object.cardinality",
            "method",
            666,
            "finite or selected infinite set parent; calls underlying object's cardinality",
            "fused-realization",
            "Composite with underlying-set functor of Set_object.",
        ),
        (
            "sage/modules/free_module.py",
            "FreeModule_generic.cardinality",
            "method",
            2655,
            "free module over a finite or selected infinite base ring; rank finite",
            "fused-realization",
            "Cardinality of underlying set of free module; +Infinity does not determine the infinite cardinal in general.",
        ),
        (
            "sage/categories/finite_groups.py",
            "FiniteGroups.ParentMethods.cardinality",
            "method",
            81,
            "finite group parent",
            "fused-realization",
            "Underlying set cardinality on finite groups.",
        ),
        (
            "sage/categories/modules_with_basis.py",
            "ModulesWithBasis.ParentMethods.cardinality",
            "method",
            1192,
            "module with basis over finite base ring",
            "fused-realization",
            "Underlying set cardinality; presentation basis is not a separate cardinal operation.",
        ),
        (
            "sage/categories/finite_enumerated_sets.py",
            "FiniteEnumeratedSets.ParentMethods.cardinality",
            "alias",
            169,
            "finite enumerated set; chosen enumeration only helps compute count",
            "fused-realization",
            "Alias of _cardinality_from_iterator; property cardinality, not presentation choice.",
        ),
    ]:
        row = pick(index, path, qual, kind, line)
        add_callable("op.core_set_cardinality", row, frag, disp, note)

    add_op(
        "op.morphism_index",
        "Morphism index |coker f| for admissible module maps with finite cokernel; geometrically the same operation on lattices where finite. Relative index and enumeration index are not this operation.",
        "lean-categories modules catalogue (formal question FQ-MORPHISM-INDEX)",
        [
            declaration(
                "LeanCategories/Catalogue/Semantics/Modules/Operations.lean",
                "arrowsModulesCokernel; cokernel_codomain_cardinality",
                "65,533,565",
            )
        ],
        ["FQ-MORPHISM-INDEX"],
    )
    # No Sage method is the general morphism-index operation; record the
    # relative index row with its narrower fragment and mismatch relation.
    row = pick(
        index,
        "sage/modules/free_module.py",
        "FreeModule_generic_pid.index_in",
        "method",
        4005,
    )
    add_callable(
        "op.morphism_index",
        row,
        "embedded free modules/lattices over same PID; equals quotient cardinality only when self is a contained equal-rank integral sublattice of other; non-contained inputs return rational ratio; proper field subspace returns +Infinity",
        "not-morphism-index-off-fragment",
        "Relative lattice index; must not be used as morphism index for arbitrary module maps.",
    )

    add_op(
        "op.enumeration_lookup_index",
        "Rank/unrank lookup index from a chosen enumeration/presentation, not morphism index and not module rank.",
        "RankingData / EnumeratedSetCat.indexMap/nthMap",
        [
            declaration(
                "LeanCategories/Catalogue/Semantics/Foundation/Rankings.lean",
                "rankedFin, rankedCountable, indexMap, nthMap, leMap",
                "28-40,82-160",
            )
        ],
        [],
    )
    for path, qual, kind, line, frag, disp, note in [
        (
            "sage/categories/enumerated_sets.py",
            "EnumeratedSets.ParentMethods.rank",
            "alias",
            793,
            "enumerated set with selected iterator/enumeration; missing element may return None",
            "fused-realization",
            "Alias of _rank_from_iterator; does not require finite/injective enumeration in all cases.",
        ),
        (
            "sage/categories/enumerated_sets.py",
            "EnumeratedSets.ParentMethods.unrank",
            "alias",
            762,
            "selected enumeration; index in 0..n-1 for finite set",
            "fused-realization",
            "Alias of _unrank_from_iterator; uses selected enumeration.",
        ),
        (
            "sage/categories/finite_enumerated_sets.py",
            "FiniteEnumeratedSets.CartesianProducts.ParentMethods.rank",
            "method",
            725,
            "finite enumerated Cartesian product with selected factor enumerations",
            "fused-realization",
            "Selected presentation of product; not module/morphism index.",
        ),
        (
            "sage/categories/finite_enumerated_sets.py",
            "FiniteEnumeratedSets.CartesianProducts.ParentMethods.unrank",
            "method",
            780,
            "finite enumerated Cartesian product",
            "fused-realization",
            "Inverse of selected product ranking.",
        ),
        (
            "sage/sets/finite_enumerated_set.py",
            "FiniteEnumeratedSet.rank",
            "method",
            241,
            "finite set with explicit ordered list / chosen enumeration",
            "fused-realization",
            "Explicit selected enumeration.",
        ),
    ]:
        try:
            row = pick(index, path, qual, kind, line)
        except SystemExit:
            if path.endswith("finite_enumerated_set.py"):
                matches = index.get((path, qual), [])
                if matches:
                    row = matches[0]
                else:
                    continue
            else:
                continue
        add_callable("op.enumeration_lookup_index", row, frag, disp, note)

    add_op(
        "op.module_and_matrix_rank",
        "Rank of a module/basis or matrix; shares the name rank with enumeration lookup but is a distinct operation and receiver.",
        "lean-categories Modules rank/cardinality interface",
        [],
        ["FQ-UNDERLYING-OBJECT-FUNCTORS"],
    )
    for path, qual, kind, line, frag, disp, note in [
        (
            "sage/modules/free_module.py",
            "FreeModule_generic.rank",
            "method",
            3557,
            "free module/vector space with basis; returns module rank",
            "distinct-operation",
            "Not enumeration rank.",
        ),
        (
            "sage/misc/functional.py",
            "rank",
            "function",
            1661,
            "matrix/module-like objects with a rank method; dispatches to receiver",
            "distinct-operation",
            "Global free function with same name as enumeration rank.",
        ),
        (
            "sage/categories/modules_with_basis.py",
            "ModulesWithBasis.ParentMethods.rank",
            "method",
            1479,
            "module with basis; rank via basis cardinality",
            "distinct-operation",
            "Module rank, not enumeration lookup.",
        ),
    ]:
        try:
            row = pick(index, path, qual, kind, line)
        except SystemExit:
            matches = [r for r in index.get((path, qual), []) if r["kind"] == kind]
            if not matches:
                continue
            row = matches[0]
        add_callable("op.module_and_matrix_rank", row, frag, disp, note)

    add_op(
        "op.automorphism_group",
        "Automorphism/isometry group of an object; an isometry group is Aut of the formed/lattice object, not a primitive node.",
        "CasCatalogue.Algebra.Automorphisms.Aut",
        [
            declaration(
                "LeanCategories/Catalogue/Semantics/Algebra/Automorphisms.lean",
                "automorphisms (Aut)",
                "82-100,549",
            )
        ],
        ["FQ-ISOM-BITORSOR"],
    )
    for path, qual, kind, line, frag, disp, note in [
        (
            "sage/quadratic_forms/quadratic_form.py",
            "QuadraticForm.automorphism_group",
            "lazy-binding",
            465,
            "quadratic form with base ring/integral Gram form",
            "fused-realization",
            "Lazy binding to quadratic_form__automorphisms.automorphism_group.",
        ),
        (
            "sage/quadratic_forms/quadratic_form__automorphisms.py",
            "automorphism_group",
            "function",
            288,
            "quadratic form; returns matrix group preserving form",
            "fused-realization",
            "Isometry group realized as matrix automorphism group.",
        ),
    ]:
        row = pick(index, path, qual, kind, line)
        add_callable("op.automorphism_group", row, frag, disp, note)

    add_op(
        "op.form_gram_matrix",
        "Coordinate Gram matrix of a bilinear/quadratic form with respect to an explicitly ordered basis/presentation.",
        "LeanCategories.Modules.Bilinear.Valued.Based.gramMatrix + quadratic fixed-value interface",
        [
            declaration(
                "LeanCategories/Modules/Bilinear/Valued/Based.lean",
                "standardIso, standardForm, gramMatrix",
                "86-138",
            )
        ],
        ["FQ-STANDARD-R-N"],
    )
    for path, qual, kind, line, frag, disp, note in [
        (
            "sage/quadratic_forms/quadratic_form.py",
            "QuadraticForm.Gram_matrix",
            "method",
            1187,
            "quadratic form whose doubled Hessian is integral over base ring; uses default ordered variables",
            "presentation-data",
            "Gram matrix is basis/coordinate dependent.",
        ),
        (
            "sage/quadratic_forms/quadratic_form.py",
            "QuadraticForm.Hessian_matrix",
            "method",
            1137,
            "quadratic form with ordered variables",
            "presentation-data",
            "Hessian is 2*Gram; not intrinsic form.",
        ),
        (
            "sage/modules/free_module.py",
            "FreeModule_generic.gram_matrix",
            "method",
            3161,
            "free module with bilinear form and selected basis",
            "presentation-data",
            "Depends on selected basis.",
        ),
    ]:
        row = pick(index, path, qual, kind, line)
        add_callable("op.form_gram_matrix", row, frag, disp, note)

    add_op(
        "op.unimodular_lattice",
        "Unimodularity property of an integral lattice/form (perfect pairing/unit volume), distinct from nondegeneracy.",
        "lean-categories unimodular classifier / bilUnimodular",
        [
            declaration(
                "LeanCategories/Catalogue/Semantics/LatticeRefinements.lean",
                "bilUnimodular; unimodularClassifierDeclaration",
                "38,115-120",
            )
        ],
        ["FQ-STANDARD-R-N"],
    )
    row = pick(
        index,
        "sage/modules/free_module_integer.py",
        "FreeModule_submodule_with_basis_integer.is_unimodular",
        "method",
        527,
    )
    add_callable(
        "op.unimodular_lattice",
        row,
        "integer lattice with selected basis; volume()==1",
        "fused-realization",
        "Volume-one check is a special lattice realization of unimodularity; nondegenerate is a separate property.",
    )

    add_op(
        "op.algebra_functor_value",
        "Free R-linearization / algebra functor value C.Algebras(R), including monoid algebra Bialg_R and its group-like adjunction; not Alg(C) and not ordinary Algebras(R).",
        "AlgebrasCategory / MonoidAlgebra formal owner",
        [
            declaration(
                "LeanCategories/Algebra/MonoidAlgebra.lean",
                "augmentation, augmentationIdeal",
                "26-57",
            )
        ],
        ["FQ-MONOID-ALGEBRA-RECOGNITION"],
    )
    for path, qual, kind, line, frag, disp, note in [
        (
            "sage/categories/algebra_functor.py",
            "AlgebrasCategory",
            "constructor",
            640,
            "base category C with additive or multiplicative structure and coefficient ring R",
            "fused-realization",
            "Functorial construction category C.Algebras(R); receiver class.",
        ),
        (
            "sage/categories/algebra_functor.py",
            "AlgebraFunctor",
            "constructor",
            467,
            "fixed ring R; object G in C",
            "fused-realization",
            "AlgebraFunctor creates the free R-linearization; receiver/functor value.",
        ),
        (
            "sage/categories/monoids.py",
            "Monoids.Algebras",
            "constructor",
            484,
            "Monoids category and base ring R; monoid algebra bialgebra",
            "fused-realization",
            "Dotted name receiver evidence; class receiver / functor value, never parsed.",
        ),
        (
            "sage/categories/monoids.py",
            "Monoids.Algebras.ParentMethods.is_field",
            "method",
            506,
            "monoid algebra over a field with basis cardinality one",
            "compatibility-only",
            "Convenience property test; not the algebra construction.",
        ),
    ]:
        row = pick(index, path, qual, kind, line)
        add_callable("op.algebra_functor_value", row, frag, disp, note)

    add_op(
        "op.properties_finite",
        "Finiteness property classifier on sets/objects; distinct from an enumerated/encodable/ranking presentation. is_finite methods are fused tests of the property.",
        "ClassifierId.setsFinite / prop.is_finite",
        [
            declaration(
                "LeanCategories/Catalogue/Semantics/Foundation/Finiteness.lean",
                "setsFinite; prop.is_finite",
                "16-39",
            )
        ],
        ["FQ-UNDERLYING-OBJECT-FUNCTORS"],
    )
    for path, qual, kind, line, frag, disp, note in [
        (
            "sage/categories/finite_sets.py",
            "FiniteSets.ParentMethods.is_finite",
            "method",
            58,
            "finite set category; property is_finite True",
            "fused-realization",
            "Property test, not presentation.",
        ),
        (
            "sage/categories/sets_cat.py",
            "Sets.Infinite.ParentMethods.is_finite",
            "method",
            1912,
            "infinite set category; property is_finite False",
            "fused-realization",
            "Property test.",
        ),
        (
            "sage/categories/modules_with_basis.py",
            "ModulesWithBasis.ParentMethods.is_finite",
            "method",
            1234,
            "module with basis; finiteness depends on basis/ring cardinality",
            "fused-realization",
            "Property test of underlying set; does not select enumeration.",
        ),
    ]:
        row = pick(index, path, qual, kind, line)
        add_callable("op.properties_finite", row, frag, disp, note)

    add_op(
        "op.module_neighbourhood",
        "Module/vector-space/bimodule categories and operations with base, action side, symmetry and morphism conditions.",
        "lean-categories modules family + FQ-MODULE-NEIGHBOURHOOD",
        [],
        ["FQ-MODULE-NEIGHBOURHOOD"],
    )
    for path, qual, kind, line, frag, disp, note in [
        (
            "sage/categories/modules.py",
            "Modules",
            "constructor",
            33,
            "base ring R (commutative or not), dispatch field to VectorSpaces; left/right action assumptions",
            "receiver-evidence",
            "Parameter-preserving; Modules(field) dispatches to VectorSpaces(field).",
        ),
        (
            "sage/categories/left_modules.py",
            "LeftModules",
            "constructor",
            16,
            "base ring, one-sided left action only",
            "receiver-evidence",
            "Do not equate with Bimodules(R,R) or Modules(R).",
        ),
        (
            "sage/categories/bimodules.py",
            "Bimodules",
            "constructor",
            24,
            "left ring R and right ring S; two-sided actions",
            "receiver-evidence",
            "No hierarchy edge gives Modules(R) = Bimodules(R,R).",
        ),
        (
            "sage/categories/vector_spaces.py",
            "VectorSpaces",
            "constructor",
            27,
            "field base, preserves base field QQ",
            "receiver-evidence",
            "VectorSpaces(QQ) keeps QQ.",
        ),
    ]:
        try:
            row = pick(index, path, qual, kind, line)
        except SystemExit:
            continue
        add_callable("op.module_neighbourhood", row, frag, disp, note)

    return {
        "schema": 1,
        "tuple": SAGE_TUPLE,
        "many_to_many": True,
        "operation_identity_rule": "Relations use stable source IDs and explicit supported fragments; name equality never merges rows and no category bijection is asserted.",
        "operations": operations,
    }


# Curated mathematical classification of the 17 loaded functorial construction
# families and framework/functor candidates.  Every entry states hypotheses,
# source/target/parameters, result/use and formal status.
CONSTRUCTION_FAMILIES = {
    "Algebras": {
        "disposition": "classified",
        "source": "algebraic/multiplicative or additive base category C with base ring R (e.g. Monoids, Sets, Groups, AdditiveSemigroups)",
        "target": "C-algebras over R (free R-linearization); for Monoids the monoid algebra Bialg_R",
        "parameters": "base ring R retained, base category/port selection (additive versus multiplicative), optional category argument when both ports exist",
        "hypotheses": "C has the chosen additive or multiplicative structure; R is a ring (commutative where the algebra/bialgebra structure requires it). Monoid-algebra recognition additionally requires actual connected/no-nontrivial-idempotent nonzero coefficient hypotheses, not arbitrary R.",
        "variance": "covariant functorial construction; also a functor class on objects and morphisms",
        "result_data": "free R-module with basis C, induced multiplication, unit, bialgebra coproduct/counit on monoid elements, augmentation, coefficient inclusion, transpose maps; C.Algebras(R) is not Alg(C) and not the ordinary associative-unital Algebras(R) category",
        "next_use": "monoid/group algebra operations, coproduct/antipode tests, transposes, basis-linear maps, group-like elements; recognition only under the stated hypotheses",
        "accepted_declarations": [
            declaration(
                "LeanCategories/Algebra/MonoidAlgebra.lean",
                "augmentation, augmentationIdeal",
                "26-57",
            ),
            declaration(
                "LeanCategories/Catalogue/Semantics/Algebra/Algebras.lean",
                "algebrasCategory/algebrasForget",
                "61-84",
            ),
        ],
        "formal_questions": ["FQ-MONOID-ALGEBRA-RECOGNITION"],
        "reobservations": [
            "constructions.Algebras_QQ",
            "constructions.UnitalAlgebras_QQ",
            "constructions.Monoids_Algebras_QQ",
            "constructions.Sets_Algebras_QQ",
            "constructions.MonoidAlgebras_alias_identity",
        ],
    },
    "CartesianProducts": {
        "disposition": "classified",
        "source": "category C with products/families over an index object or finite set",
        "target": "category C^J (Cartesian products) with projections and pairing",
        "parameters": "index set/family J and base category C; component parameters retained",
        "hypotheses": "C admits the required (finite/family) products; index/arity and factor objects are declared; for modules/rings the base and operations are componentwise",
        "variance": "covariant t-structure construction",
        "result_data": "product object, canonical projections, universal pairing/mediator, componentwise structure and morphism action",
        "next_use": "projection equations, product mediator, componentwise equality/cardinality; retains factor projections",
        "accepted_declarations": [],
        "formal_questions": ["FQ-CONSTRUCTIONS-CLASSIFIERS"],
        "reobservations": [],
    },
    "DualObjects": {
        "disposition": "classified",
        "source": "monoidal/closed category C with declared dual/rigidity data",
        "target": "category of objects equipped with a chosen dual, evaluation and coevaluation",
        "parameters": "base category and monoidal structure; chosen dual object and pairing maps",
        "hypotheses": "At least the monoidal/closed/rigid structure needed for evaluation/coevaluation and triangle identities; a bare category name does not supply duality",
        "variance": "covariant category construction; dual operation on objects is constrained by the chosen dual structure",
        "result_data": "dual object, evaluation/coevaluation or pairing, transposes and duality isomorphisms",
        "next_use": "closed-category transposes, dual morphisms, reflexivity comparisons; no primitive dual node by name",
        "accepted_declarations": [],
        "formal_questions": ["FQ-CONSTRUCTIONS-CLASSIFIERS"],
        "reobservations": [],
    },
    "Filtered": {
        "disposition": "classified",
        "source": "base category C with selected filtration (indexed family of subobjects/associated graded)",
        "target": "filtered objects of C (regressive construction changing base to filtered objects)",
        "parameters": "filtration index/order, filtered components/subobjects, base category and coefficient parameters",
        "hypotheses": "Actual filtration structure (monotone/indexed subobjects or filtration maps) is part of the object; property/name does not supply it",
        "variance": "regressive covariant construction",
        "result_data": "classified fibre lift together with selected filtration and inclusion/transition maps, filtered morphisms",
        "next_use": "associated graded, filtered morphisms/limits; only when the filtration lift exists",
        "accepted_declarations": [],
        "formal_questions": ["FQ-CONSTRUCTIONS-CLASSIFIERS", "FQ-CLASSIFIER-LIFT"],
        "reobservations": [],
    },
    "Graded": {
        "disposition": "classified",
        "source": "base category C with grading by a declared group/monoid index",
        "target": "graded objects of C (regressive construction)",
        "parameters": "grading index monoid/group and grading degree data; base category",
        "hypotheses": "Chosen graded decomposition / degree action compatible with C structure; not inferred from object name",
        "variance": "regressive covariant construction",
        "result_data": "graded object with degree pieces/projections, grading-compatible morphisms, graded tensor/product laws where declared",
        "next_use": "graded multiplication, degree shifts, signed symmetry and graded morphisms",
        "accepted_declarations": [
            declaration(
                "LeanCategories/Modules/Graded.lean",
                "graded module structures",
                None,
                "Existing graded module formal owner for the module case.",
            ),
            declaration(
                "LeanCategories/Catalogue/Semantics/Foundation/Catalogue.lean",
                "ClassifierId.setsGraded",
                "20",
            ),
        ],
        "formal_questions": ["FQ-CONSTRUCTIONS-CLASSIFIERS"],
        "reobservations": [],
    },
    "Homsets": {
        "disposition": "classified",
        "source": "category C with declared Hom objects/internal hom or homsets category",
        "target": "Homsets(C) category whose objects are morphism objects/homsets",
        "parameters": "source/target objects or Hom parameters; base category and coefficient parameters",
        "hypotheses": "Actual internal-hom/mapping-object structure or declared Hom category; import convention and enrichment hypotheses must be stated",
        "variance": "constructs a category of morphism/hom objects, respecting variance in source/target",
        "result_data": "Hom object/space, evaluation/composition maps, currying/uncurrying where closed; morphisms between Hom objects",
        "next_use": "mapping-space objects, adjunction transposes, functor category/action; no bare Hom naming",
        "accepted_declarations": [],
        "formal_questions": ["FQ-CONSTRUCTIONS-CLASSIFIERS"],
        "reobservations": [],
    },
    "IsomorphicObjects": {
        "disposition": "classified",
        "source": "base category C and a choice of isomorphism class/object",
        "target": "category of objects isomorphic to the chosen/base object (regressive construction)",
        "parameters": "selected isomorphism/witness object or base object; base category parameters",
        "hypotheses": "An actual chosen isomorphism witness/presentation or declared class; existence of an isomorphism not silently replaced by a same-name tag",
        "variance": "regressive covariant construction",
        "result_data": "object with selected isomorphism(s) to base object and compatible morphisms; classifier lift/comparison",
        "next_use": "transport of operations along the chosen isomorphism and comparisons; preserve witness data",
        "accepted_declarations": [
            declaration(
                "LeanCategories/Catalogue/Semantics/Foundation/CoreIsomorphisms.lean",
                "setsIso, finRevIso, finRevCore",
                "42-68",
            ),
        ],
        "formal_questions": ["FQ-CONSTRUCTIONS-CLASSIFIERS", "FQ-CLASSIFIER-LIFT"],
        "reobservations": [],
    },
    "Metric": {
        "disposition": "classified",
        "source": "underlying object X in C with selected metric/distance structure",
        "target": "metric objects of C (regressive construction)",
        "parameters": "base category/underlying structure, metric values/rings, distance function parameters",
        "hypotheses": "Actual distance map with identity of indiscernibles/symmetry/triangle (or declared pseudometric variants) and compatibility with C structure; metric is structure on underlying object, not topology by name",
        "variance": "regressive covariant construction",
        "result_data": "selected distance map and metric axioms/lift, compatible morphisms (isometries/nonexpansive maps per host)",
        "next_use": "distances, completeness/limits, isometry groups (as Aut), metric lifting only with the structure lift",
        "accepted_declarations": [],
        "formal_questions": ["FQ-CONSTRUCTIONS-CLASSIFIERS"],
        "reobservations": [],
    },
    "Quotients": {
        "disposition": "classified",
        "source": "base category C object with an equivalence relation/congruence/quotient data",
        "target": "quotient objects of C (regressive construction)",
        "parameters": "base category/object, relation/congruence or subobject, quotient presentation parameters",
        "hypotheses": "Actual relation/congruence or quotient map with kernel/descent conditions; quotient object is defined with its projection",
        "variance": "regressive covariant construction",
        "result_data": "quotient object, projection map, universal descent/factorization and congruence compatibility",
        "next_use": "quotient computations, descent of morphisms, exactness/cokernels; preserve projection map",
        "accepted_declarations": [
            declaration(
                "LeanCategories/Catalogue/Semantics/Modules/Operations.lean",
                "quotientsModulesProjection, quotientsModulesCodomain",
                "66-67,565-590",
            ),
        ],
        "formal_questions": ["FQ-CONSTRUCTIONS-CLASSIFIERS"],
        "reobservations": [],
    },
    "Realizations": {
        "disposition": "classified",
        "source": "intrinsic object/category with one or more selected realization presentations",
        "target": "category of realizations of a base object/category",
        "parameters": "intrinsic object/category, presentation data, canonical comparison maps",
        "hypotheses": "Actual realization maps/comparisons between presentation and intrinsic object; no ontology identification by label",
        "variance": "regressive covariant construction",
        "result_data": "realization object, canonical maps/isomorphisms to intrinsic object, compatibility laws",
        "next_use": "use presentation-specific computation, then transport result via selected comparisons",
        "accepted_declarations": [],
        "formal_questions": ["FQ-CONSTRUCTIONS-CLASSIFIERS"],
        "reobservations": [],
    },
    "SignedTensorProducts": {
        "disposition": "classified",
        "source": "graded/super category C with declared parity/grading and sign rule",
        "target": "signed tensor products/sign-twisted symmetric monoidal structure",
        "parameters": "grading/parity, sign character, base category and tensor parameters",
        "hypotheses": "Graded/super structure and parity data with the specified Koszul sign convention; not an unsigned ordinary tensor fallback",
        "variance": "covariant monoidal construction",
        "result_data": "signed tensor object, bilinear/multilinear map, symmetry/braiding with parity sign, induced morphism action",
        "next_use": "super/graded multiplication, exterior/tensor relations, characteristic-two boundaries; preserves sign law",
        "accepted_declarations": [],
        "formal_questions": ["FQ-CONSTRUCTIONS-CLASSIFIERS"],
        "reobservations": [],
    },
    "Subobjects": {
        "disposition": "classified",
        "source": "base category C object B and a monomorphism/subobject datum",
        "target": "category of subobjects of C (regressive construction)",
        "parameters": "ambient object B, inclusion/mono map or subobject presentation",
        "hypotheses": "Actual monomorphism/inclusion with subobject structure; Sets().Facade() is realization evidence for Subobjects(Sets) compatibility, not an ontology identification",
        "variance": "regressive covariant construction",
        "result_data": "subobject object, mono inclusion into ambient, factorizations, pullback restrictions",
        "next_use": "membership/containment of subobjects, image/kernel subobjects, subobject transport; preserve inclusion",
        "accepted_declarations": [
            declaration(
                "LeanCategories/Catalogue/Semantics/Modules/Operations.lean",
                "subobjectsModulesForget, subobjectsModulesDomain",
                "61-63,611",
            ),
        ],
        "formal_questions": ["FQ-CONSTRUCTIONS-CLASSIFIERS"],
        "reobservations": [
            "constructions.Sets_Facade",
            "constructions.Subobjects_Sets",
        ],
    },
    "Subquotients": {
        "disposition": "classified",
        "source": "base category C object with subobject/quotient data",
        "target": "category of subquotients of C (regressive construction)",
        "parameters": "ambient object, subobject and quotient/congruence data, maps",
        "hypotheses": "Actual subobject/quotient pair with compatible maps; subquotient is not merely a subset label",
        "variance": "regressive covariant construction",
        "result_data": "subquotient object and inclusion/projection/factorization maps",
        "next_use": "filtration/series, descent and induction; preserve both maps",
        "accepted_declarations": [],
        "formal_questions": ["FQ-CONSTRUCTIONS-CLASSIFIERS"],
        "reobservations": ["constructions.Subobjects_Sets_supers"],
    },
    "Super": {
        "disposition": "classified",
        "source": "base category C with parity/grading by Z/2 and super symmetry structure",
        "target": "super objects of C (covariant construction), with parity decomposition and super signs",
        "parameters": "base category, parity/grading, super tensor/commutativity data",
        "hypotheses": "Actual Z/2 grading and compatible parity/symmetry structure; Supercommutative/Supercocommutative live on their exact hosts and are not generic aliases",
        "variance": "covariant construction",
        "result_data": "super object (even/odd pieces), parity projections, signed multiplication/braiding and compatible morphisms",
        "next_use": "super algebras/coalgebras/modules, parity computations, exact-host properties; same-spelled properties elsewhere distinct",
        "accepted_declarations": [],
        "formal_questions": ["FQ-CONSTRUCTIONS-CLASSIFIERS"],
        "reobservations": [
            "constructions.exact_hosts.Supercommutative",
            "constructions.exact_hosts.Supercocommutative",
        ],
    },
    "TensorProducts": {
        "disposition": "classified",
        "source": "monoidal/symmetric category or module category with base ring/actions",
        "target": "tensor product objects of C (covariant construction)",
        "parameters": "base ring/module parameters, tensor factors/arity, symmetry/braiding hypotheses",
        "hypotheses": "Actual monoidal structure (or relative tensor over a base ring with balanced actions); universal multilinear map is part of the structure",
        "variance": "covariant monoidal construction, functorial in factors (with symmetry for unordered factors)",
        "result_data": "tensor object, universal bilinear/multilinear map, induced morphisms, associativity/symmetry/unit comparisons where declared",
        "next_use": "tensor-map continuations, base change, algebras/modules tensor; retain universal map and comparisons",
        "accepted_declarations": [
            declaration(
                "LeanCategories/Catalogue/Semantics/Modules/Operations.lean",
                "module tensor/quotient interfaces",
                "23-44,565-590",
            ),
        ],
        "formal_questions": ["FQ-CONSTRUCTIONS-CLASSIFIERS"],
        "reobservations": [],
    },
    "Topological": {
        "disposition": "classified",
        "source": "underlying object X in C with selected topology/open-set structure",
        "target": "topological objects of C (regressive construction)",
        "parameters": "base category/underlying structure, topology/open sets or neighborhood basis parameters",
        "hypotheses": "Actual topology (open sets/closure/interior axioms) compatible with C structure; topological space structure is not a metric or scheme by name",
        "variance": "regressive covariant construction",
        "result_data": "selected topology lift, continuous morphisms, constructions/limits respecting topology where declared",
        "next_use": "continuity, limits/products/final topology; algorithm requires topology lift; metric and topology distinct structures",
        "accepted_declarations": [
            declaration(
                "LeanCategories/Catalogue/Semantics/Algebra/Series.lean",
                "HausdorffTopologicalMonoids and forgetful functor",
                "75-150,444-455",
            ),
        ],
        "formal_questions": ["FQ-CONSTRUCTIONS-CLASSIFIERS"],
        "reobservations": [],
    },
    "WithRealizations": {
        "disposition": "classified",
        "source": "intrinsic object/category with multiple selected realizations/presentations",
        "target": "category carrying its realizations and comparisons",
        "parameters": "intrinsic object, realization family/presentations, comparison maps",
        "hypotheses": "Actual realization maps and comparison coherence; realizations are not identified with the intrinsic object by name",
        "variance": "regressive covariant construction",
        "result_data": "realization category/object with selected comparisons between realizations",
        "next_use": "compute in a realization and transport via comparison; retain selected maps",
        "accepted_declarations": [],
        "formal_questions": ["FQ-CONSTRUCTIONS-CLASSIFIERS"],
        "reobservations": [],
    },
}

FRAMEWORK_CLASSES = {
    "FunctorialConstructionCategory",
    "CovariantFunctorialConstruction",
    "CovariantConstructionCategory",
    "RegressiveCovariantConstructionCategory",
    "MultivariateConstructionFunctor",
    "AlgebraFunctor",
    "CartesianProductFunctor",
    "TensorProductFunctor",
    "SignedTensorProductFunctor",
    "DualFunctor",
}

CLASS_TO_FAMILY = {
    "AlgebrasCategory": "Algebras",
    "CartesianProductsCategory": "CartesianProducts",
    "DualObjectsCategory": "DualObjects",
    "FilteredModulesCategory": "Filtered",
    "GradedModulesCategory": "Graded",
    "HomsetsCategory": "Homsets",
    "HomsetsOf": "Homsets",
    "IsomorphicObjectsCategory": "IsomorphicObjects",
    "MetricSpacesCategory": "Metric",
    "QuotientsCategory": "Quotients",
    "RealizationsCategory": "Realizations",
    "SignedTensorProductsCategory": "SignedTensorProducts",
    "SubobjectsCategory": "Subobjects",
    "SubquotientsCategory": "Subquotients",
    "SuperModulesCategory": "Super",
    "TensorProductsCategory": "TensorProducts",
    "TopologicalSpacesCategory": "Topological",
    "WithRealizationsCategory": "WithRealizations",
}


def classify_construction_row(row, snapshot_constructions):
    qualified = row["qualified_binding"]
    simple = qualified.split(".")[-1]
    family = CLASS_TO_FAMILY.get(simple)
    if family is None and qualified.endswith("Category"):
        for name in CONSTRUCTION_FAMILIES:
            if qualified.startswith(name):
                family = name
                break
    if family is not None:
        return {
            "source_id": row["id"],
            "qualified_binding": qualified,
            "source_path": row["source_path"],
            "line": row["line"],
            "kind": row["kind"],
            "disposition": "classified",
            "construction_family": family,
            "formal_questions": CONSTRUCTION_FAMILIES[family]["formal_questions"],
            "note": "Classifies the construction-family receiver/class; see construction_families for hypotheses/result/next use.",
        }
    if simple in FRAMEWORK_CLASSES:
        return {
            "source_id": row["id"],
            "qualified_binding": qualified,
            "source_path": row["source_path"],
            "line": row["line"],
            "kind": row["kind"],
            "disposition": "classified-framework",
            "construction_family": None,
            "formal_questions": ["FQ-CLASSIFIER-LIFT"],
            "note": "Framework base/functor class for functorial construction categories (classifier/lift/transport machinery), not a separate mathematical operation.",
        }
    # Remaining doc-mention candidates are explicitly excluded from the
    # mathematical construction surface with their reason retained.
    reason = "not a functorial construction declaration; matched only by a docstring mention or Sage coercion/C3 framework role"
    if simple in {
        "CommutativeAdditiveGroups",
        "LieConformalAlgebras",
        "CartesianProduct_iters",
    }:
        reason = "documentation mention of a construction-related concept; the class is not a functorial construction category"
    if simple == "CmpKey":
        reason = "C3 comparison key helper in sage.misc.c3_controlled; docstring mentions functorial construction machinery only"
    return {
        "source_id": row["id"],
        "qualified_binding": qualified,
        "source_path": row["source_path"],
        "line": row["line"],
        "kind": row["kind"],
        "disposition": "excluded",
        "construction_family": None,
        "formal_questions": [],
        "note": reason,
    }


def classify_attachment(row, attachment, snapshot_constructions):
    qualified = attachment["qualified_binding"]
    source_path = attachment["source_path"]
    simple = qualified.split(".")[-1]
    family = None
    for name in CONSTRUCTION_FAMILIES:
        if f".{name}" in qualified or qualified.startswith(name):
            family = name
            break
    if qualified in {
        "CommutativeAdditiveGroups",
        "LieConformalAlgebras",
        "CartesianProduct_iters",
        "CmpKey",
    }:
        return {
            "source_id": row["id"],
            "qualified_binding": qualified,
            "source_path": source_path,
            "line": row["line"],
            "kind": row["kind"],
            "raw_spellings": attachment.get("raw_spellings", []),
            "normalized_spellings": attachment.get("normalized", []),
            "disposition": "excluded",
            "construction_family": None,
            "formal_questions": [],
            "note": "Docstring mention of a construction-related concept; the class is not a functorial construction category or receiver variant.",
        }
    if (
        qualified in FRAMEWORK_CLASSES
        or qualified.startswith("FunctorialConstructionCategory.")
        or qualified.startswith("CovariantFunctorialConstruction.")
        or qualified.startswith("CovariantConstructionCategory.")
        or qualified.startswith("RegressiveCovariantConstructionCategory.")
    ):
        return {
            "source_id": row["id"],
            "qualified_binding": qualified,
            "source_path": source_path,
            "line": row["line"],
            "kind": row["kind"],
            "raw_spellings": attachment.get("raw_spellings", []),
            "normalized_spellings": attachment.get("normalized", []),
            "disposition": "classified-framework",
            "construction_family": family,
            "formal_questions": ["FQ-CLASSIFIER-LIFT"],
            "note": "Framework implementation of functorial construction categories (category_of/enlargement/representation); see the classifier-lift obligation.",
        }
    if qualified in CLASS_TO_FAMILY or qualified in {
        "AlgebrasCategory",
        "RealizationsCategory",
        "HomsetsOf",
        "CartesianProductsCategory",
        "DualObjectsCategory",
        "FilteredModulesCategory",
        "GradedModulesCategory",
        "IsomorphicObjectsCategory",
        "MetricSpacesCategory",
        "QuotientsCategory",
        "SignedTensorProductsCategory",
        "SubobjectsCategory",
        "SubquotientsCategory",
        "SuperModulesCategory",
        "TensorProductsCategory",
        "TopologicalSpacesCategory",
        "WithRealizationsCategory",
    }:
        name = CLASS_TO_FAMILY.get(qualified, qualified)
        return {
            "source_id": row["id"],
            "qualified_binding": qualified,
            "source_path": source_path,
            "line": row["line"],
            "kind": row["kind"],
            "raw_spellings": attachment.get("raw_spellings", []),
            "normalized_spellings": attachment.get("normalized", []),
            "disposition": "classified",
            "construction_family": name,
            "formal_questions": CONSTRUCTION_FAMILIES.get(name, {}).get(
                "formal_questions", []
            ),
            "note": "Construction category class/receiver; see the named family classification for hypotheses, result data and next use.",
        }
    if qualified in {
        "AlgebraFunctor",
        "CartesianProductFunctor",
        "TensorProductFunctor",
        "SignedTensorProductFunctor",
        "DualFunctor",
    }:
        mapping = {
            "AlgebraFunctor": "Algebras",
            "CartesianProductFunctor": "CartesianProducts",
            "TensorProductFunctor": "TensorProducts",
            "SignedTensorProductFunctor": "SignedTensorProducts",
            "DualFunctor": "DualObjects",
        }
        name = mapping[qualified]
        return {
            "source_id": row["id"],
            "qualified_binding": qualified,
            "source_path": source_path,
            "line": row["line"],
            "kind": row["kind"],
            "raw_spellings": attachment.get("raw_spellings", []),
            "normalized_spellings": attachment.get("normalized", []),
            "disposition": "classified",
            "construction_family": name,
            "formal_questions": CONSTRUCTION_FAMILIES[name]["formal_questions"],
            "note": "Functor object/class implementing the named construction; receiver evidence.",
        }
    if qualified.startswith("ConstructionFunctor.") or qualified.startswith(
        "MultivariateConstructionFunctor"
    ):
        return {
            "source_id": row["id"],
            "qualified_binding": qualified,
            "source_path": source_path,
            "line": row["line"],
            "kind": row["kind"],
            "raw_spellings": attachment.get("raw_spellings", []),
            "normalized_spellings": attachment.get("normalized", []),
            "disposition": "compatibility-only",
            "construction_family": None,
            "formal_questions": [],
            "note": "Sage pushout/coercion ConstructionFunctor machinery; not a functorial construction category or mathematical universal construction.",
        }
    if (
        qualified.endswith("SubcategoryMethods." + str(simple))
        or ".SubcategoryMethods." in qualified
    ):
        method_name = qualified.rsplit(".", 1)[-1]
        family = method_name if method_name in CONSTRUCTION_FAMILIES else family
        disposition = (
            "classified-receiver-variant" if family else "unresolved-formal-input"
        )
        note = (
            "Subcategory method exposing the named dotted construction/receiver on the category."
            if family
            else "Subcategory receiver method whose construction name does not match a loaded family; formal classification input required."
        )
    elif qualified.endswith(".default_super_categories"):
        disposition = "classified-framework-hook"
        family = family or next(
            (
                name
                for name in CONSTRUCTION_FAMILIES
                if name.lower() in source_path.lower()
            ),
            None,
        )
        note = "Defines super-category enlargement/specialization for the construction category; framework rule, not a separate mathematical operation."
    elif qualified.endswith(".construction") or simple == "construction":
        disposition = "compatibility-only"
        note = "Returns a Sage (functor, arguments) construction descriptor used by pushout/coercion; it is compatibility/data-serialization evidence, not the mathematical construction result or universal map."
    elif (
        qualified.startswith("FunctorialConstructionCategory.")
        or qualified.startswith("CovariantFunctorialConstruction.")
        or qualified.startswith("CovariantConstructionCategory.")
        or qualified.startswith("RegressiveCovariantConstructionCategory.")
    ):
        disposition = "classified-framework"
        family = family or "Algebras" if "Algebra" in qualified else family
        note = "Framework implementation of construction categories (classifier/category_of/enlargement); see family classification and classifier-lift obligation."
    elif qualified.startswith("AlgebraFunctor.") or qualified.startswith(
        "AlgebrasCategory."
    ):
        disposition = "classified"
        family = "Algebras"
        note = "Implementation detail of the Algebras functorial construction; receiver evidence."
    elif qualified.startswith("CartesianProductFunctor.") or qualified.startswith(
        "CartesianProduct."
    ):
        disposition = (
            "compatibility-only" if qualified.endswith("construction") else "classified"
        )
        family = "CartesianProducts"
        note = "Cartesian product construction/functor evidence; construction() methods remain compatibility-only descriptors."
    elif qualified in {
        "AlgebraFunctor",
        "CartesianProductFunctor",
        "TensorProductFunctor",
        "SignedTensorProductFunctor",
        "DualFunctor",
    }:
        family = {
            "AlgebraFunctor": "Algebras",
            "CartesianProductFunctor": "CartesianProducts",
            "TensorProductFunctor": "TensorProducts",
            "SignedTensorProductFunctor": "SignedTensorProducts",
            "DualFunctor": "DualObjects",
        }[qualified]
        disposition = "classified"
        note = "Functor object/class implementing the named construction; receiver evidence."
    elif family is not None and simple in CONSTRUCTION_FAMILIES:
        disposition = "classified-receiver-variant"
        note = "Receiver/function named for the matched construction family; see family classification."
    elif qualified.startswith("sets_cat.Sets.") or qualified.startswith("Sets."):
        disposition = "classified-receiver-variant" if family else "compatibility-only"
        note = "Sage Sets receiver variant; named family from method/attachment; pushout construction descriptors are compatibility-only."
    elif (
        simple in {"additional_structure"}
        or "RingHomomorphism_from_base.__init__" in qualified
        or "_element_constructor_" in simple
    ):
        disposition = "excluded"
        note = "Docstring mention of functorial construction; the method itself is generic structure/admission machinery, not a construction attachment."
    elif (
        qualified.endswith("__init__")
        or qualified.endswith("_repr_")
        or qualified.endswith("__call__")
        or qualified.endswith("common_base")
        or qualified.endswith("pushout")
    ):
        disposition = "excluded"
        note = "Docstring mentions functorial constructions/pushout; the method is generic representation, coercion or pushout compatibility, not a mathematical construction declaration."
    elif qualified.endswith("__classcall_private__"):
        disposition = "excluded"
        note = "Sage Modules field dispatch method; its docstring mentions a future functorial construction, but it dispatches Modules(field) to VectorSpaces(field)."
    else:
        disposition = "unresolved-formal-input"
        note = "Source row has a raw construction spelling or category_of attachment but no exact construction-family mapping; retained as precise unresolved formal input."
    raw = attachment.get("raw_spellings", [])
    return {
        "source_id": row["id"],
        "qualified_binding": qualified,
        "source_path": source_path,
        "line": row["line"],
        "kind": row["kind"],
        "raw_spellings": raw,
        "normalized_spellings": attachment.get("normalized", []),
        "disposition": disposition,
        "construction_family": family,
        "formal_questions": ["FQ-CONSTRUCTIONS-CLASSIFIERS"]
        if disposition == "unresolved-formal-input"
        else [],
        "note": note,
    }


def build(snapshot: Path):
    snapshot = find_snapshot(snapshot)
    tuple_data = load_json(snapshot / "tuple.json")
    rows = load_jsonl_gz(snapshot / "source-bindings.jsonl.gz")
    constructions = load_json(snapshot / "constructions.json")
    index = source_row_index(rows)
    questions = make_formal_questions()
    rulings = make_rulings()
    correspondences = make_correspondences(rows)

    class_rows = []
    for row in constructions.get("construction_classes", []):
        if "id" not in row:
            matches = index.get((row["source_path"], row["qualified_binding"]), [])
            row = {**row, "id": matches[0]["id"] if matches else None}
        class_rows.append(classify_construction_row(row, constructions))

    attachment_rows = []
    for attachment in constructions.get("source_attachments", []):
        matches = index.get(
            (
                next(
                    (
                        r["source_path"]
                        for r in rows
                        if r["id"] == attachment["source_id"]
                    ),
                    None,
                ),
                attachment["qualified_binding"],
            )
        )
        row = next((r for r in rows if r["id"] == attachment["source_id"]), None)
        if row is None:
            raise SystemExit(
                f"attachment source row missing: {attachment['source_id']}"
            )
        attachment_rows.append(classify_attachment(row, attachment, constructions))

    class_ids = {row["id"] for row in constructions.get("construction_classes", [])}
    listing_class_ids = {row["source_id"] for row in class_rows}
    attachment_ids = {row["source_id"] for row in attachment_rows}
    loaded = constructions.get("loaded_construction_classes", {})
    family_records = []
    for name in sorted(loaded):
        family = CONSTRUCTION_FAMILIES.get(name)
        if family is None:
            family_records.append(
                {
                    "name": name,
                    "disposition": "unresolved-formal-input",
                    "formal_questions": ["FQ-CONSTRUCTIONS-CLASSIFIERS"],
                    "note": "Loaded construction family lacks curated mathematical classification; retained unresolved.",
                    "loaded_classes": loaded[name],
                }
            )
        else:
            family_records.append(
                {
                    "name": name,
                    "disposition": family["disposition"],
                    "loaded_classes": loaded[name],
                    **{k: v for k, v in family.items() if k != "disposition"},
                }
            )
    dispositions = Counter(row["disposition"] for row in class_rows)
    attachment_dispositions = Counter(row["disposition"] for row in attachment_rows)
    all_accounted = (
        listing_class_ids >= class_ids
        and {row["source_id"] for row in attachment_rows} >= attachment_ids
        and all(row["disposition"] for row in class_rows + attachment_rows)
        and len(family_records) == len(loaded)
        and all(record["disposition"] for record in family_records)
    )
    construction_classification = {
        "schema": 1,
        "tuple": SAGE_TUPLE,
        "source_snapshot": snapshot.name,
        "construction_families": family_records,
        "construction_classes": class_rows,
        "attachments": attachment_rows,
        "accounting": {
            "loaded_construction_count": len(loaded),
            "source_class_candidates": len(class_rows),
            "source_attachments": len(attachment_rows),
            "source_class_dispositions": dict(sorted(dispositions.items())),
            "attachment_dispositions": dict(sorted(attachment_dispositions.items())),
            "every_construction_accounted": bool(all_accounted),
        },
    }

    # Cross-check every correspondence row exists and count coverage.
    op_ids = set(correspondences["operations"])
    for op_id, op in correspondences["operations"].items():
        for callable_row in op["callables"]:
            if callable_row["source_id"] not in {r["id"] for r in rows}:
                raise SystemExit(
                    f"correspondence source id missing: {callable_row['source_id']}"
                )
    referenced_ids = {
        callable_row["source_id"]
        for op in correspondences["operations"].values()
        for callable_row in op["callables"]
    }
    source_observed = [r for r in rows if r["status"] == "source-observed"]
    excluded = [r for r in rows if r["status"] == "excluded"]
    counts = (
        load_json(snapshot / "counts.json")
        if (snapshot / "counts.json").is_file()
        else {}
    )
    accounting = {
        "schema": 1,
        "inventory_snapshot": snapshot.name,
        "tuple": SAGE_TUPLE,
        "source_revision_realised": tuple_data.get("source_commit"),
        "inventory_bindings": {
            "total": len(rows),
            "source_observed": len(source_observed),
            "excluded": len(excluded),
        },
        "classification_coverage": {
            "curated_operations": len(correspondences["operations"]),
            "curated_rulings": len(rulings),
            "formal_questions": len(questions),
            "referenced_source_rows": len(referenced_ids),
            "unclassified_source_observed_rows": len(source_observed)
            - len({r["id"] for r in source_observed} & referenced_ids),
            "full_source_row_classification": False,
            "note": "Only the named #21 rulings, the #23 construction surface and their callables are classified here; every other source row remains an explicit unclassified backlog, not a claimed parity coverage result.",
        },
        "construction_coverage": construction_classification["accounting"],
        "inventory_completeness": counts.get("completeness"),
        "execution_scope": {
            "issue": 22,
            "executed": False,
            "note": "#22 execution is not delivered or claimed here; this artifact is inventory + mathematical/construction classification only.",
        },
        "remaining_gaps": [
            "#22: real Sage/backend execution reports and separated provenance for B0 K1-K14 and classified Sage computations are not delivered.",
            "Full per-row mathematical classification of every source-observed inventory row is not delivered; only named rulings/callables and construction classes/attachments are classified/accounted here, with the remainder explicit backlog.",
            "Formal input questions FQ-* remain owned by lean-categories.",
            "Any unresolved inventory files or runtime bindings remain explicit blockers in counts.json completeness, not a complete claim.",
        ],
    }

    fixtures = {
        "schema": 1,
        "tuple": SAGE_TUPLE,
        "assertions": [
            {"path": "module_neighbourhood.Modules_QQ_is_VS", "expected": True},
            {
                "path": "module_neighbourhood.VectorSpaces_QQ_base_ring",
                "expected": "Rational Field",
            },
            {
                "path": "module_neighbourhood.noncomm.FreeAlgebra.rs_ne_sr",
                "expected": True,
            },
            {
                "path": "module_neighbourhood.noncomm.MatrixSpace.rs_ne_sr",
                "expected": True,
            },
            {
                "path": "module_neighbourhood.nonsymmetric.not_symmetric",
                "expected": True,
            },
            {
                "path": "module_neighbourhood.nonsymmetric.Modules_K_is_VS",
                "expected": True,
            },
            {"path": "cardinality.Set_GF2_card", "expected": 2},
            {"path": "cardinality.Set_V_F2_3_card", "expected": 8},
            {"path": "cardinality.nat_card_2_3", "expected": 8},
            {"path": "cardinality.FiniteEnumeratedSet_card", "expected": 2},
            {"path": "cardinality.FreeModule_Zmod6_2_card", "expected": 36},
            {"path": "index.A2_in_A1", "expected": "12/7"},
            {"path": "index.A1_in_A2", "expected": "7/12"},
            {"path": "index.N_index_in_N", "expected": "1"},
            {"path": "index.W_in_V", "expected": "+Infinity"},
            {"path": "index.image_index_in_N", "expected": "6"},
            {"path": "index.enum_rank_3", "expected": "2"},
            {"path": "index.enum_rank_missing", "expected": "None"},
            {"path": "index.enum_presentation_ranks.E_rank_1", "expected": "1"},
            {"path": "index.enum_presentation_ranks.E2_rank_1", "expected": "0"},
            {"path": "index.module_rank_N", "expected": "2"},
            {"path": "forms_lattices.Lunit_unimodular", "expected": True},
            {"path": "forms_lattices.L2_unimodular", "expected": False},
            {"path": "forms_lattices.ordered_basis_grams.different", "expected": True},
            {
                "path": "forms_lattices.ordered_basis_grams.same_discriminant",
                "expected": True,
            },
            {"path": "forms_lattices.Q1_Q2_gram_equal", "expected": False},
            {"path": "forms_lattices.Q1_aut_order", "expected": "4"},
            {"path": "forms_lattices.Qzero_det", "expected": "0"},
            {"path": "forms_lattices.Qdeg_det", "expected": "0"},
            {"path": "aut_isom_bitorsor.left_ne_right", "expected": True},
            {"path": "aut_isom_bitorsor.commute_equation", "expected": True},
            {"path": "constructions.UnitalAlgebras_is_sub_Algebras", "expected": False},
            {"path": "constructions.Algebras_is_sub_UnitalAlgebras", "expected": True},
            {"path": "constructions.MonoidAlgebras_alias_identity", "expected": True},
            {
                "path": "constructions.Monoids_Algebras_QQ.class",
                "expected": "Monoids.Algebras_with_category",
            },
            {
                "path": "constructions.Monoids_dot_Algebras.is_category_instance",
                "expected": False,
            },
            {
                "path": "constructions.Sets_Algebras_QQ.repr",
                "expected": "Category of set algebras over Rational Field",
            },
            {
                "path": "constructions.set_example_algebra.in_Algebras_QQ",
                "expected": False,
            },
            {
                "path": "constructions.MatrixAlgebras_QQ.supers.0.repr",
                "expected": "Category of algebras over Rational Field",
            },
            {"path": "constructions.MatrixSpace_QQ_2.in_Algebras", "expected": True},
            {
                "path": "constructions.MatrixSpace_QQ_2.in_MatrixAlgebras",
                "expected": False,
            },
            {"path": "constructions.MatrixSpace_QQ_2.dimension", "expected": 4},
            {
                "path": "constructions.FunctionField.constant_field",
                "expected": "Rational Field",
            },
            {
                "path": "constructions.FunctionField.category.repr",
                "expected": "Category of function fields",
            },
            {"path": "constructions.Groupoid.supers.0", "expected": "Category of sets"},
            {
                "path": "constructions.KahlerAlgebras_QQ.supers.0.repr",
                "expected": "Category of finite dimensional graded algebras with basis over Rational Field",
            },
            {"path": "constructions.DivisionRings.eq_Rings_Division", "expected": True},
            {
                "path": "constructions.DivisionRings.Finite_eq_Fields_Finite",
                "expected": True,
            },
            {
                "path": "constructions.FiniteDimensional.Module_QQ_is_finite_set",
                "expected": False,
            },
            {
                "path": "constructions.exact_hosts.Cellular.module",
                "expected": "sage.categories.finite_dimensional_algebras_with_basis",
            },
            {
                "path": "constructions.exact_hosts.Stratified.module",
                "expected": "sage.categories.graded_lie_algebras",
            },
            {
                "path": "constructions.exact_hosts.Supercocommutative.module",
                "expected": "sage.categories.coalgebras",
            },
            {
                "path": "constructions.exact_hosts.Supercommutative.module",
                "expected": "sage.categories.supercommutative_algebras",
            },
            {
                "path": "constructions.exact_hosts.WellGenerated.module",
                "expected": "sage.categories.finite_complex_reflection_groups",
            },
            {
                "path": "constructions.exact_hosts.Cellular.class",
                "expected": "FiniteDimensionalAlgebrasWithBasis.Cellular_with_category",
            },
            {
                "path": "constructions.exact_hosts.Stratified.class",
                "expected": "GradedLieAlgebras.Stratified_with_category",
            },
            {
                "path": "constructions.same_spelling.Finite_on_Sets.module",
                "expected": "sage.categories.finite_sets",
            },
            {
                "path": "constructions.same_spelling.Finite_on_Monoids.module",
                "expected": "sage.categories.finite_monoids",
            },
            {
                "path": "constructions.same_spelling.Distributive_on_MagmasAndAdditive.module",
                "expected": "sage.categories.distributive_magmas_and_additive_magmas",
            },
            {
                "path": "constructions.same_spelling.Distributive_on_LatticePosets.module",
                "expected": "sage.categories.lattice_posets",
            },
        ],
        "mathematical_fixtures": {
            "monoid_algebra_counterexample": {
                "coefficient_ring": "F_2 x F_2",
                "monoid": "C_2",
                "x": "e[1] + f[t]",
                "coproduct": "x tensor x",
                "counit": "e + f = 1",
                "kernel_element": "[x] - e[[1]] - f[[t]]",
                "conclusion": "monoid algebra functor/adjunction exists but the evaluation counit is not an isomorphism over disconnected R",
            },
            "aut_isom_bitorsor": "left beta o f differs from right f o alpha on asymmetric labels; both actions commute and have trivial stabilizer on Isom(X,Y)",
            "cardinality_underlying_set": "F_2 specimen: Set(GF(2)) = 2 and Set(VectorSpace(GF(2),3)) = 8 = 2^3 through the actual underlying-set projection",
        },
    }

    category_sample = load_json(snapshot / "category-runtime-sample.json")
    historical_anchors = {
        "schema": 1,
        "source_of_historical_anchors": "dzackgarza/cas-dsl#20 acceptance (historical Sage 10.9 census regression anchors)",
        "historical_10_9_anchors": {
            "functorial_construction_classes": 17,
            "related_rows": 193,
            "attachments": 148,
            "categories": 74,
        },
        "pinned_11_0_beta5": {
            "loaded_construction_classes": len(
                constructions.get("loaded_construction_classes", {})
            ),
            "defined_constructions": len(
                constructions.get("defined_constructions", {})
            ),
            "source_class_candidates": len(
                constructions.get("construction_classes", [])
            ),
            "source_attachments": len(constructions.get("source_attachments", [])),
            "source_tags": len(constructions.get("source_tags", [])),
            "category_sample_instances": category_sample.get("probe", {}).get(
                "category_sample_count"
            ),
        },
        "comparison": "The 17-class anchor is preserved. The raw observer's row/attachment/category counts are not compared as equal to the historical research extraction: the pin moved to Sage 11.0.beta5, this observer counts AST/Cython source bindings and raw spelling/category_of attachments on its own explicit boundary, and it does not import the retired 10.9 research manifest. Every 11.0 construction class/attachment is dispositioned in constructions-classification.json.",
    }

    outputs = {
        "historical-anchors.json": historical_anchors,
        "rulings.json": {
            "schema": 1,
            "inventory_snapshot": snapshot.name,
            "tuple": SAGE_TUPLE,
            "lean_categories_revision": LEAN_REVISION,
            "rulings": rulings,
        },
        "formal-questions.json": formal_questions_json(questions),
        "callable-correspondences.json": {
            **correspondences,
            "inventory_snapshot": snapshot.name,
        },
        "constructions-classification.json": construction_classification,
        "accounting.json": accounting,
        "fixtures.json": fixtures,
    }
    CLASSIFICATION.mkdir(parents=True, exist_ok=True)
    for name, data in outputs.items():
        (CLASSIFICATION / name).write_text(
            json.dumps(data, indent=2, sort_keys=True) + "\n"
        )
        print(f"wrote {name}")
    return snapshot


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--snapshot", type=Path, default=None)
    args = parser.parse_args()
    build(args.snapshot)


if __name__ == "__main__":
    main()
