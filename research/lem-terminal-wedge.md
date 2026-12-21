---
id: L-TERMINAL-WEDGE
status: proved
statement: "For a compressible k≥2 set S inside a congruence class and b≥1, c(S)≤b+Σ_{|D|≥k}(binom(|D|−k+2,2)−τ_D(b)), where τ_D is wedge rank of pairs merged by depth b in general position in dimension |D|−k+2."
requires: [D-ACTIONS]
---

# Terminal kernels refine Frankl compression at every rank

[Route](main-quotients.md) · Uses [D-ACTIONS](def-actions.md)

<a id="direct-attack-terminal-kernel-frankl"></a>
<a id="direct-attack-terminal-kernel-frankl--terminal-kernels-refine-frankl-compression-at-every-rank"></a>

Date: 2026-09-30. **PROVED (paper)** for arbitrary finite alphabets.
The proof is a refinement of the established skew set-pair / Frankl
argument; publication priority is **OPEN**, not asserted. Finite checks
below are **COMPUTATIONALLY VERIFIED** in their stated scope. No Lean
or **FORMALLY VERIFIED** claim and no new unrestricted n-only bound.

<a id="direct-attack-terminal-kernel-frankl--1-general-terminal-wedge-bound"></a>
## 1. General terminal-wedge bound

Let theta be any congruence, and S a compressible k-set inside one
class, k>=2. For a class D of size s>=k set d_D=s-k+2 and
T_D=binom(d_D,2). For an integer b>=1 let F_D(b) be the pairs in D
which some word of length <=b merges.

Choose vectors v_q in a d_D-dimensional space, independently for each
class, such that EVERY d_D of its state vectors are independent.
Let tau_D(b) be the dimension of the span of v_p wedge v_q over
{p,q} in F_D(b). Then

    c(S) <= b + sum_(D: |D|>=k) [T_D-tau_D(b)].             (1)

Any such choice of vectors is valid. One may maximize the wedge
ranks over generic vectors for a stronger bound; choosing them does
not require them to be a representation of the letter actions.

Proof. Let w be a shortest compressing word of length L. For each
preterminal image S_i after i letters, pull back the final merged
pair to a pair P_i subset S_i; all earlier prefixes are injective on
S. For j<i one has P_i NOT subset S_j. Otherwise the prefix ending
at S_j followed by the suffix beginning at S_i would compress S
earlier. This argument remains valid when those two images lie in
the same class and the subsequence skips visits to other classes.

If L<=b, (1) is immediate. If L>b, keep the L-b indices
i=0,...,L-b-1. None of their S_i contains a pair in F_D(b): a word
of length <=b merging that pair would finish strictly before L.
For the subsequence in D put B_i=D\S_i, of size s-k=d_D-2, and
define a functional on wedge^2 V_D by

    phi_i(x)=x wedge (wedge_(q in B_i) v_q),

using any fixed volume form. The diagonal phi_i(v_(P_i)) is nonzero,
because the d_D involved state vectors are distinct and independent.
For j<i in this subsequence, P_i meets B_j, so phi_j(v_(P_i))=0.
This triangular evaluation matrix has nonzero diagonal. Thus the
phi_i are independent.

Every B_i hits every pair in F_D(b), since S_i avoids those pairs.
Hence phi_i annihilates their entire wedge span. The dimension of
this annihilator is T_D-tau_D(b), bounding the number of retained
indices in D. Sum over D and add the b omitted indices. This proves
(1). In particular, the subtraction concerns all EARLY images, not
only the last pair phase, and the final b indices are charged.
