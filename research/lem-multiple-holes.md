---
id: L-MULTIPLE-HOLES
status: proved
statement: "In a strongly connected synchronizing DFA with c(S)≥L, |S|=n−m≥2, 1≤h<H<L, h≤L−m−1,C_{m−1}≤H, let D be the P_H-independent (n−m)-sets and a=n−|∪D|. Then n−|∩D|≤2m−a."
requires: [L-ADJACENT-DEFECT, L-LOW-COVER]
---

# Omission in late layers and a one-step reduction for multiple holes

[Route](main-transversals.md) · Uses [L-ADJACENT-DEFECT](lem-adjacent-defect.md), [L-LOW-COVER](lem-low-cover.md)

<a id="problem4-multiple-hole-finite-reduction"></a>

**A proposition stated in writing; does not assume the presence of a single gap.** Suppose a strongly connected synchronizing automaton has |S|=n−m≥2, c(S)≥L, and there exists an integer 1≤h<H<L that satisfies h≤L−m−1 and C_(m−1)≤H.
Let G=P_h, t=τ(G), D be all the independent sets of P_H in graph (n−m)-, and let J be the set of isolated vertices of G.
Let a denote the number of states that do not appear in any member of D, and let Z denote the union of all isolated vertices G that are omitted in some member of D. Then

$$
 \boxed{|Z|\le |Q\setminus\bigcap D|\le2m-a\le2m.}\tag{MH1}
$$

In particular, this tag boundary does not depend on the number of maximum sets of G, and it is also allowed for a row of D to omit more than two isolated vertices of G. The argument here makes use of a classic inference based on the inequality that the intersection of maximum independent sets of Hajnal is not equal to their union; this is not a new graph theory inequality. For a more rigorous proof regarding row rank, refer to [row space of the largest independent set](lem-short-span.md#problem4-short-pair-span--2-rank-of-maximum-independent-sets).
The direct proof and the application of the short-pair graph are presented below.

Since C_(m−1)≤H and P_H do not contain an independent set of size n−m+1, and S is independent within P_H, it follows that τ(P_H)=m and D constitute its entire set of maximum independent sets. Fixing I∈D, let C=Q\I and |C|=m be defined accordingly.
Every other maximal set can be uniquely represented as (I\N_I(T))∪T, where the elements in T⊆C are independent of each other.
|N_I(T)|=|T|. Let U denote the union of all these tight exchange sets T, B=N_I(U).
If A is the union of several tight exchange sets that have already been selected, then A∩T is independent, and the maximality of I can be established accordingly.
|N_I(A∩T)|≥|A∩T|. Thus, the submodularity of the neighborhood is established.

$$
 |N_I(A\cup T)|-|A\cup T|\le |N_I(A)|-|A|.
$$

By induction starting from the empty set, we obtain |B|≤|U|. Moreover, since ⋂D=I\B and ⋃D=I∪U, therefore
|Q\⋂D|=m+|B|≤m+|U|=2m−a, prove (MH1). m disjoint edges plus an isolated vertex
Provide graph-theoretic examples where equality holds for 2m; this does not constitute an extreme value construction for a synchronizing automaton.

**Used in conjunction with the support boundary of the earlier layer.** The non-isolated support of V by (LCS2) and G satisfies the condition.
|V|≤t(m−t+2). Therefore, the fixed-named state set W=V∪Z satisfies the requirement.

$$
 \boxed{|W|\le t(m-t+2)+2m-a
 \le\left\lfloor\frac{(m+2)^2}{4}\right\rfloor+2m.}\tag{MH2}
$$

Every state of the remainder J₀=Q\W belongs to every row of D. Since G has independence number n−t, each such row omits at most d=m−t isolates of G. The actual images of S through depth L−H−1 lie in D, so rank(D)≥min{L−H,n} and a≤max{0,m−(L−H−1)}. The rank bound uses successive growth of the actual image space under strong connectivity and synchronization. The union bound uses the fact that in a strongly connected graph the reachable union gains at least one point per step until it covers Q.
