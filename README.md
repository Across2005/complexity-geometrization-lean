# complexity-geometrization-lean

Lean formalization code for the paper:

**The Geometrization of Computational Complexity: A Physical Reinterpretation of P vs NP via Emergent Spacetime and Tensor Networks**

Author: Yue Zheng (Civil Aviation University of China, Tianjin, China; ORCID 0009-0001-6730-0935).

This repository contains only the Lean formalization skeleton for the paper above; the manuscript itself is not included.

## Repository layout

- `Complexity.lean` — the Lean skeleton, with every declaration classified (see below).
- `verify/verify_complexity.py` — evaluates the Schmidt-rank bound D >= exp(cN) at the system sizes quoted in the paper.
- `verify/verify_complexity.out` — the captured output of that script, as deposited.
- `lean-toolchain` — the pinned toolchain (Lean 4.36.0).

Run the verification from the repository root:

    python verify/verify_complexity.py

## Status disclosure

Every declaration in `Complexity.lean` falls into exactly one of three classes.

**Machine-checked (Lean, exit code 0).** Four arithmetic facts: `exp_growth`, `bond_ratio`, `vol_bond` (powers of two, including 2^10 = 1024) and `exp_dominates_linear : N + 1 <= 2^N`, a discrete proxy for the exponential cost.

**Placeholder (not proved).** Lemma 1, the Schmidt-rank bound S <= ln D (standard: Vidal, PRL 91, 147902; Verstraete-Cirac, PRB 73, 094423; Schollwöck, Ann. Phys. 326, 96), is declared as `placeholder_lemma1_schmidt_bound` with a gap note. **No continuum claim of the paper is represented here as a machine proof.** Mathlib is not available for this project.

**Cited inputs and labelled conjectures (axioms, not proofs).** `peps_contraction_hardness` (Schuch et al.; Haferkamp et al.: contracting 2D PEPS of constant bond dimension is #P-hard in the worst case and average-case hard), `area_law` (Eisert-Cramer-Plenio, RMP 82, 277), `complexity_volume` (Postulate 1), and Conjectures 1-4 of the paper (`conjecture1_dictionary`, `conjecture2_connectivity`, `conjecture3_physical_emergence`, `conjecture4_protection_lock`).

The numerical evaluation of Lemma 1 is done by the script in `verify/`; its output is deposited with it. The covariant entropy bound is not used as a quantitative input in the paper.

## Relation to OpenAI's openai/math releases (checked 2027-01-01)

OpenAI maintains a public collection of mathematical manuscripts and Lean formalizations produced by an unnamed internal model (the `openai/math` repository; families are listed in its `CONTENTS.md`, releases in `history.md`). OpenAI states that these are raw research data rather than polished papers and notes that some unformalized results may contain issues; press coverage of the 26 October 2026 company statement reports that OpenAI is not submitting these results to a journal. In the release log, three manuscripts were withdrawn on 2026-10-07 after a sign error and 14 other manuscripts were revised. Everything quoted below is therefore cited as an unrefereed preprint with its formalization status stated explicitly.

No declaration in this repository is a consequence of those results, and none of them is imported here as a proof.

### Items checked against this repository

This repository is the one most exposed to the openai/math releases, and the relation is the opposite of a dependency: the relevant OpenAI results are neighbouring work, not inputs to any declaration here.

- Family 378, "The Exponential Time Hypothesis is False" (2026-10-26, Lean-formalized): exact counting of satisfying assignments of a canonically encoded fixed-width k-CNF in subexponential time and polynomial space; the case of 3-SAT refutes ETH. An independent working group led by Impagliazzo, Paturi and Williams is examining the result. This concerns Turing-machine time complexity, whereas Conjecture 3 of the manuscript is a statement about physical resources and is explicitly not a resolution of P vs NP; the two must not be conflated.
- Family 379, "Euclidean geometry in the asymptotic spectrum of tensors", whose seven manuscripts include the matrix multiplication exponent nine fourths, the separation of Valiant's hierarchy and circuit lower bounds for the permanent and the Hamiltonian cycle, and family 380, whose two manuscripts give strongly polynomial linear programming (Smale's ninth problem) and the disproof of the polynomial Hirsch conjecture; both families have listed Lean formalizations (`lean/docs/379.md`, `lean/docs/380.md`). These give formal treatments of tensor geometry and of circuit lower bounds that sit close to the manuscript's heuristic dictionary. None of them establishes that dictionary, which remains labelled a conjecture here.
- Family 265 (as of 2027-01-01 no Lean formalization listed in OpenAI's `lean/docs` catalogue, no `265.md`) supplies a two-dimensional area law and a PEPS bond-dimension bound, i.e. the closest published statement to Lemma 1. Because it is not formalized, `axiom area_law` and the placeholder status of `placeholder_lemma1_schmidt_bound` are unchanged.
- Family 390, on the failure of weak and strong cosmic censorship, is unrelated to the claims made in this file.

## Citation and identifier

The paper of this repository is deposited on aiXiv. The links below are the ones aiXiv itself provides for that record.

- Paper page (aiXiv): https://aixiv.online/abs/2701.00010
- PDF of the deposited version: https://aixiv.online/pdf/2701.00010v2
- LaTeX source of the deposited version: https://aixiv.online/src/2701.00010v2
- BibTeX: https://aixiv.online/bibtex/2701.00010
- Deposited version: v2; content hash of the deposited LaTeX source: `sha256:a693ab9258f60af2bf5948d216d998b5917ed376648b1bd2a13b9ead2344d356`
- Primary category: quant-ph

aiXiv does not expose a DOI field for this record at the time of writing, so the identifier of the deposit is its aiXiv number; the links above are the canonical ones, and the version hash is the immutable evidence of the deposited bytes.

```bibtex
@misc{zheng2027aixiv270100010,
  title         = {The Geometrization of Computational Complexity: A Physical Reinterpretation of P vs NP via Emergent Spacetime and Tensor Networks},
  author        = {Yue Zheng},
  year          = {2027},
  eprint        = {2701.00010},
  archivePrefix = {aiXiv},
  primaryClass  = {quant-ph},
  url           = {https://aixiv.online/abs/2701.00010},
  note          = {aiXiv:2701.00010v2, sha256:a693ab9258f60af2…. Code: https://github.com/Across2005/complexity-geometrization-lean}
}
```

The repository code and the deposited paper are kept in step: the scripts in `verify/` are the ones quoted in the paper, and the Lean file carries the same three-way classification (machine-checked, explicitly labelled placeholder, cited input).

## Build

Toolchain: Lean 4.36.0 (see `lean-toolchain`). No Mathlib required for the skeleton.

    lean Complexity.lean
