---
id: T-CYCLE-CORANK-ONE
status: proved
statement: "For synchronizing P_h=C_{2k+1} plus isolates with k≥3 and a corank-one letter, every (n−k−1)-set compresses within h+k+2."
requires: [L-REFLECTION-DOMAIN]
---

# A uniform improvement with a corank-one letter

[Route](main-odd-cycles.md) · Uses [L-REFLECTION-DOMAIN](lem-reflection-domain.md)

<a id="problem4-odd-cycle-rank-one-letter-bound"></a>

**According to the analytic proof, for all k≥3, all n, and h.** If a synchronizing automaton satisfies condition P_h=C_(2k+1) with an isolated vertex, and its alphabet contains letters of rank n−1, then any set S of size n−k−1 will also satisfy the condition.

$$
 \boxed{c(S)\le h+k+2.}\tag{OC-R2}
$$

No assumptions regarding strongly connectedness, reachability of S, or any protected state are required. If we assume the contrary and exceed this limit, we will enter the situation where equality holds for (OC-D). A corank-one binary letter can only belong to t=1 or t=k in (OC-P3), hence their common domain is continuous. However, the linear and interleaved distance arrangements have already been ruled out by the aforementioned analytic proofs, resulting in a contradiction. Since we do not employ the remaining reflection reduction for k≥5 here, it is indeed the case that k=3 and 4 are covered.
For any alphabet with corank, further arguments regarding reflection interleaving and the seven-cycle property are required; the assumption about the rank of letters in (OC-R2) cannot be simply discarded based on the proofs in this section alone.
