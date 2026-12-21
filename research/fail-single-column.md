---
id: F-SINGLE-COLUMN
status: refuted
statement: "For n≥4 the n-cycle with 0→1 fold, S=Q∖{0} and mark n−1 has ac=3 although all mark preimages through n−2 are singletons in S."
requires: [D-AVOID-COMPRESS]
---

# What a single protected preimage column misses

[Route](main-cover.md) · Uses [D-AVOID-COMPRESS](def-avoid-compress.md)

<a id="problem4-single-protected-column-blindness"></a>
Even if all pre-images use the same set of original letters, tracking only the pre-images of the protected state will not reveal any collisions in other places. Take m=1, n≥4, and a as examples of full-state cycles; b merely sends 0 to 1 and S=Q\{0}=Qb, while the protected state is p=n−1.
For all |u|≤n−2,

$$
 {\bf1}_{u^{-1}(p)}=e_{n-1-|u|_a}.
$$

These pre-images are always single points within S, and the coordinate of the hole is always zero; for different root numbers, the row rank of the pre-images reaches n−1.
Reading backwards to 1, n−2 a s are required; there is no opportunity to read b and branch within the budget. Therefore, this formula covers all actual mixed words. The automaton is strongly connected and synchronizing, S is reachable, but ac(S,{p})=3:
Within two steps, the hole can only be located at 0, 1, or 2, while a²b has already been compressed.
More precisely, the first detection time of a single-target anomaly is

$$
 t_p:=\min\{|u|:|S\cap u^{-1}(p)|\ne1\}=n-1,
 \qquad \operatorname{ac}(S,\{p\})=3.
$$

The preimage formula provides a lower bound for t_p, while the preimage {0} of a^{n−1} gives an upper bound.
Therefore, the duration during which the single-objective pre-image satisfies the condition of having a unique S root does not have an upper bound that depends solely on m.
Even if this condition allows for the retraction of identical letters, it cannot replace the global non-compression constraint; it must also take into account information regarding the non-confluence of fibres at other output points.

**Independent control.** check_uniform_static_barrier.py checks each of the 21, 165, 1365 initial sets for (m,n,h)=(2,7,2),(3,11,4),(4,15,6) in detail. The integrity of the entire protection scheme is verified using the actual subset BFS. The independent set BFS is used to reconstruct P_h, and the sizes of the safe families 4, 7, 11, as well as the row ranks 4, 6, 8, are obtained through rational elimination.
The original conjugate deletion words were also checked point by point. This control does not replace any parameter proof of (RC1).
For each identical m, when n=4m and 4m+2 are taken respectively, the nine parameter domains collectively exhaust all 7088 initial sets, and the rank of the safe family always remains at n−2m+1. All 78 safe initial sets are actually constructed and used to generate deletion words starting from Q, including cases where hole segments cross the state zero.
For the example of a single protected column, compare n=4, … ,16 with the actual preimage BFS and the independent subset BFS:
In all 13 examples, it was observed that t_p=n−1, ac=3, the rank of the pre-image row family n−1, the boundary of n=4 that covers t_p=ac, and the subsequent strict separation were all satisfied.

## Verification sources

- [check_uniform_static_barrier.py](../scripts/problem4/check_uniform_static_barrier.py)
