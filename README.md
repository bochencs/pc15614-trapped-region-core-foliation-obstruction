# PC-15614: Topological Obstruction to Selecting a Quasi-Local Horizon Boundary Through a Trapped-Region Core

Complete negative resolution of **PC-15614** (*Selecting a quasi-local boundary through a trapped-region core*, Bengtsson–Senovilla 2011 / Senovilla 2014 / Ashtekar–Krishnan 2025 Open Issue 12).

## Main Result (`PROOF.md`)

We construct an explicit smooth ($C^\infty$), axisymmetric, asymptotically flat, globally hyperbolic dynamical black-hole spacetime satisfying the null energy condition ($R_{ab} k^a k^b \ge 0$ for all null vectors $k^a$) in which **no** Bengtsson–Senovilla core of the connected future-trapped region $T$ can have a smooth quasi-local horizon as its boundary—ruling out any general intrinsic selection mechanism (whether via the stability operator or otherwise):

1. **Three-Center Dynamical Merger with NEC & Global Hyperbolicity:** Early static-time barriers strictly confine early future-trapped surfaces to three disjoint axisymmetric balls; later infall and conformal contraction place all three early trapped regions into a **single connected component** $T$ of the future-trapped region, while preserving smoothness across all collars and the rotation axis as well as nonnegative null Ricci curvature in every null direction.
2. **Three-Ends Foliation Contradiction:** Minimality and the Bengtsson–Senovilla excision-access condition force any smooth core boundary to lie inside $\overline{T}$, and a topological separation argument forces a **single connected component** of that boundary to enter all three disjoint past balls arbitrarily far back in time (yielding at least three distinct past ends). Compact-leaf foliation theory proves that any connected smooth 3-manifold foliated by compact connected 2-dimensional leaves (marginally trapped surfaces) has **at most two ends**, giving a contradiction before any stability-operator choice can be made.

**Explicit scope note:** The counterexample models dynamical infall around three pre-existing black holes with stress tensor $T_{ab} = G_{ab}/(8\pi)$ obeying the null energy condition; a selection theorem restricted to wholly untrapped initial epochs, a prescribed matter field model, or branched/nonsmooth horizon replacements remains a separate question.

## Contents

- `PROOF.md`: Complete, self-contained proof.
- `PC15614.lean`: Lean 4.35.0 / Mathlib v4.35.0 companion formalizing 7 core lemmas (excision, separation, and curvature/conformal inequalities) with `-DwarningAsError=true`, zero `sorry`, and standard axioms `[propext, Classical.choice, Quot.sound]` only.
- `verify_pc15614.py`: Standard-library offline verifier checking 96 rational metric jets and conformal transforms, 288 null directions, 10,000 transition/switch cases, 14,010 graph cuts, and negative controls.
- `outputs/verification_output.txt`: Recorded verification transcript.
- `trace/session_trace.jsonl` & `AI_TRAJECTORY.md`: Redacted chronological UTC session trajectory.
- `SHA256SUMS.txt`: File integrity manifest.

## Reproducibility

```sh
sh check_lean.sh
python3 -I -B verify_pc15614.py
shasum -a 256 -c SHA256SUMS.txt
```
