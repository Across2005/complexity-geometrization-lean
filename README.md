# complexity-geometrization-lean

Lean formalization code for the paper:

**The Geometrization of Computational Complexity: A Physical Reinterpretation of P vs NP via Emergent Spacetime and Tensor Networks**

Author: Yue Zheng (Civil Aviation University of China, Tianjin, China; ORCID 0009-0001-6730-0935).

This repository contains only the Lean formalization skeleton for the paper above; the manuscript itself is not included.

## Status disclosure

A (machine-proved nat skeleton): exponential bond-dimension growth. B (sorry): Lemma 1 (S <= ln D implies D >= e^S; numeric-checked in the paper, not Lean-proved). C (axiom): covariant area law. D (axiom, labelled conjecture / postulate): physical no-go (physical P != NP), Complexity = Volume. The dictionary / physical no-go are NOT Lean-proved here.

- A class: self-contained Lean-core proofs (nat / definitional skeleton), machine-checked.
- B class: `sorry` placeholders with explicit gap notes; not machine-proved.
- C / D class: `axiom` declarations for cited physical inputs and labelled conjectures; not proofs.

## Relation to OpenAI's openai/math releases (checked 2027-01-01)

OpenAI maintains a public collection of mathematical manuscripts and Lean formalizations produced by an unnamed internal model (the `openai/math` repository; families are listed in its `CONTENTS.md`, releases in `history.md`). OpenAI states that these are raw research data rather than polished papers and notes that some unformalized results may contain issues; press coverage of the 26 October 2026 company statement reports that OpenAI is not submitting these results to a journal. In the release log, three manuscripts were withdrawn on 2026-10-07 after a sign error and 14 other manuscripts were revised. Everything quoted below is therefore cited as an unrefereed preprint with its formalization status stated explicitly.

No declaration in this repository is a consequence of those results, and none of them is imported here as a proof.

### Items checked against this repository

This repository is the one most exposed to the openai/math releases, and the relation is the opposite of a dependency: the relevant OpenAI results are neighbouring work, not inputs to any declaration here.

- Family 378, "The Exponential Time Hypothesis is False" (2026-10-26, Lean-formalized): exact counting of satisfying assignments of a canonically encoded fixed-width $k$-CNF in subexponential time and polynomial space; the case of 3-SAT refutes ETH. An independent working group led by Impagliazzo, Paturi and Williams is examining the result. This concerns Turing-machine time complexity, whereas Conjecture 2 of the manuscript is a statement about physical resources and is explicitly not a resolution of P vs NP; the two must not be conflated.
- Family 379, "Euclidean geometry in the asymptotic spectrum of tensors", whose seven manuscripts include the matrix multiplication exponent nine fourths, the separation of Valiant's hierarchy and circuit lower bounds for the permanent and the Hamiltonian cycle, and family 380, whose two manuscripts give strongly polynomial linear programming (Smale's ninth problem) and the disproof of the polynomial Hirsch conjecture; both families have listed Lean formalizations (`lean/docs/379.md`, `lean/docs/380.md`). These give formal treatments of tensor geometry and of circuit lower bounds that sit close to the manuscript's heuristic dictionary. None of them establishes that dictionary, which remains labelled a conjecture here.
- Family 265 (as of 2027-01-01 no Lean formalization listed in OpenAI's `lean/docs` catalogue, no `265.md`) supplies a two-dimensional area law and a PEPS bond-dimension bound, i.e. the closest published statement to Lemma 1. Because it is not formalized, `axiom area_law` and the class-B status of `lemma1_bond` are unchanged.
- Family 390, on the failure of weak and strong cosmic censorship, is unrelated to the claims made in this file.

## Build

Toolchain: Lean 4.36.0 (see `lean-toolchain`). No Mathlib required for the skeleton.

    lean Complexity.lean

