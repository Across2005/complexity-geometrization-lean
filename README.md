# complexity-geometrization-lean

Lean formalization code for the paper:

**The Geometrization of Computational Complexity: A Physical Reinterpretation of P vs NP via Emergent Spacetime and Tensor Networks**

Author: Yue Zheng (Civil Aviation University of China, Tianjin, China; ORCID 0009-0001-6730-0935).

This repository contains only the Lean formalization skeleton for the paper above; the manuscript itself is not included.

## Status disclosure

A (machine-proved nat skeleton): exponential bond-dimension growth. C (axiom): covariant area law. Lemma 1 (S <= ln D) and the dictionary / physical no-go are NOT Lean-proved here (numeric / labelled-conjecture status in the paper).

- A class: self-contained Lean-core proofs (nat / definitional skeleton), machine-checked.
- B class: `sorry` placeholders with explicit gap notes; not machine-proved.
- C / D class: `axiom` declarations for cited physical inputs and labelled conjectures; not proofs.

## Build

Toolchain: Lean 4.36.0 (see `lean-toolchain`). No Mathlib required for the skeleton.

    lean Complexity.lean

