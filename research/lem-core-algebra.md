---
id: L-CORE-ALGEBRA
status: proved
statement: "Simple synchronizing automata with original coranks ≤1 act irreducibly on the augmentation module. In simple former rank two, the core span is Hom(H,V) and dim R(A)=(n−1)d+dim R_T."
requires: [T-SIMPLE-HYBRID]
---

# Open Problem 8.1: irreducibility, cut duality, and quadratic reducible E_2

[Route](main-e2.md) · Uses [T-SIMPLE-HYBRID](thm-simple-hybrid.md)

<a id="direct-attack-rv26-open-problem-81"></a>

RV26 Open Problem 8.1 asks whether every simple minimum-state counterexample
is irreducible (`R(A) = End(V)`, equivalently `h = 0` in `E_2`).

<a id="direct-attack-rv26-open-problem-81--corank-and-cut-duality"></a>
### 4.1 Corank-1 irreducibility, support obstructions, and exact rank-2 algebra

1. **Corank-<=1 irreducibility.** Every simple synchronizing DFA whose letters
   all have rank `>= n-1` is irreducible: any nonzero proper invariant subspace
   `L subset V` defines a congruence `p ~ q iff delta_p - delta_q in L`,
   which equals `Delta_Q` by simplicity, so `L` excludes all roots `delta_p - delta_q`.
   Every transformation of rank `>= n-1` acts invertibly on `L`; synchronization
   therefore forces `L` to admit a killing letter of rank `<= n-2`. More
   strongly, on any real invariant subspace of minimum nonzero support `u`,
   every killing letter has defect at least `ceil(u/2)` (`>= 2`).
2. **Cut-space duality and support constraints.** For any simple former-rank-`r`
   DFA, define the core-fibre indicator span `W_F = span{1_F : F a core fibre} subset C^Q`.
   Since `(v*k)_p = sum_{q in p k^{-1}} v_q` for `k in K`, cut annihilators
   give `T = V cap W_F^perp`, `dim W_F = d + 1`, and separating core fibres
   (including `p,q` separated by some fibre). In particular, support size `3`
   in `T` is impossible for every `h >= 1` (a `3`-vector has no proper nonempty
   zero-sum part), and support size `4` forces `(1,1,-1,-1)` up to scaling
   and permutation. If every state is a singleton core fibre, `T=0` and rank-2
   implies irreducibility. Complete reachability also implies irreducibility
   directly (every co-singleton rank-`(n-1)` image maps into every proper
   invariant subspace invertibly), yet complete reachability leaves singleton
   core fibres optional: on `n=4`, `a=(0,3,1,2)`, `b=(1,1,3,2)`,
   `c=(0,0,1,3)`, `d=(0,2,0,0)` is irreducible in `E_2`, completely reachable
   (`15` nonempty subsets), and has singleton core fibres strictly `{1,2,3}`.
3. **Exact rank-2 algebra.** In simple former rank two, `B = <K>` equals
   `Hom(H,V)` (maps killing `T`), so `dim R(A) = (n-1)d + dim R_T`. When `h=1`,
   `Jac(R(A)) = Hom(H,T)` satisfies `Jac(R)^2 = 0` and `dim R(A) = (n-1)d + 1`.
