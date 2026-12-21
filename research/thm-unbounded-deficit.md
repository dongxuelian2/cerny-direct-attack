---
id: T-UNBOUNDED-DEFICIT
status: proved
statement: "For every fixed integer a≥1 there exists M(a) such that for synchronizing n≥2m,m≥M(a),h≥1, τ(P_h)≥m implies c(S)≤h+2m−a−1 for every (n−m)-set."
requires: [L-RESET-SEPARATION, L-PRESERVED-RANK, L-COMMON-ESCAPE]
---

# An unbounded additive improvement in the cover bound

[Route](main-cover.md) · Uses [L-RESET-SEPARATION](lem-reset-separation.md), [L-PRESERVED-RANK](lem-preserved-rank.md), [L-COMMON-ESCAPE](lem-common-escape.md)

<a id="problem4-unbounded-cover-deficit"></a>

**The analytic proof relies on the existing α-critical finite basis theorem.** For each fixed integer a≥1, there exists an integer M(a) that depends solely on a, such that the synchronizing automatons of all m≥M(a) and n≥2m, as well as the set containing |S|=n−m, all satisfy the condition. For any h≥1,

$$
 \boxed{\tau(P_h)\ge m\quad\Longrightarrow\quad
       c(S)\le h+2m-a-1.}\tag{UCD}
$$

In other words, the additive improvement of the unified coverage bound with respect to h+2m increases indefinitely as m grows.
Neither strongly connectedness nor S reachability is a necessary condition; it is the separation of semi-dense reset rows that ensures the required increase in rank.
**This section provides a very explicit recursive formula for general M(a), but there is no suitable small threshold for computation, nor is there a matching lower bound or an exact F formula provided.** In the previous section, M(2)≤13 was presented independently; the asymptotic conclusion here cannot replace this explicit small threshold.

**External mathematical input.** Both the connected graphs without isolated vertices α-critical that satisfy the fixed defect δ, and the connected graphs that satisfy property δ=0, consist only of the graph K2 within a finite family of graphs.
The finite basis theorem is proved in Lovász and can be verified in Lipták–Lovász,.
[*Facets with Fixed Defect of the Stable Set Polytope*, Theorem 5](https://citeseerx.ist.psu.edu/document?doi=c4425177bf3185442a4b55623eedf7189d77f9c3&repid=rep1&type=pdf),
as well as Doignon–Fiorini–Joret [Section 6](https://gjoret.be/papers/facets-JMP.pdf).
We apply this theorem only to connected components, and it is correct to assert that any number of K2 components with fixed defects also have a finite number of base graphs. The following bounds on the number of components serve to rule out such possibilities.

**Step 1: The rank bound for deleting arbitrary vertices in a base graph.** (K4D) It actually applies to any simple base graph B without isolated vertices and its fully odd subdivision H. Let l_e denote the logarithm of the number of additional vertices added to each edge, L_v represent the sum of the associated edges l_e, and N=|V(H)| refer to the vertex assignment β, which is the same as in the previous section. Then

$$
 \operatorname{rank}\{\chi_I:I\in\mathcal I_{\max}(H),x\notin I\}
 \le N-1-L_{\beta(x)}.\tag{UCD1}
$$

This explains the only necessary modification required for its promotion. Let T denote a selection of independent vertices in the base graph, and let e_B(T) represent the number of edges induced by this selection. By counting along each possible path, the total number of such edges will not exceed ∑l_e+|T|−e_B(T)≤∑l_e+α(B), and this maximum value can be achieved by selecting the largest independent set in the base graph.
Each path under the equality holds must reach its own upper limit, and B[T] can only consist of a match followed by an isolated vertex.
If a connected component contains at least three vertices, then its independent set size is strictly greater than the number of vertices minus the number of edges. This would lead to α(B)>|T|−e_B(T), which is a contradiction. Therefore, when both ends of a particular subdivision path are selected, these two ends will not have any other selected adjacent vertices in T.

This is precisely the condition used in (K4D) 's proof by tight-pair graph method: when avoiding a branch point, select the paired internal points on its associated path; when avoiding an internal point, if one endpoint is chosen, the other endpoint must also be selected, so neither endpoint can be chosen simultaneously for other associated paths. The same L_β(x) mutually disjoint tight-pair graphs, together with x=0, yield L_β(x)+1 independent homogeneous equations, thus proving (UCD1).

**Step 2: The near-extreme value graph has a base graph of bounded size only.** Suppose there exists a counterexample sequence for m→∞ that satisfies both τ(P_h)=m and c(S)≥h+2m−a; in cases where the vertex cover number is greater than m, the problem has already been directly simplified.
Let the row ranks of all maximum independent sets be denoted as D. Due to the separation caused by semi-density reset rows, the orbital rank of the short image gradually increases during the period when it belongs to the maximum row family, forcing D≥2m−a to change accordingly.

U and B0=N_I(U) that use the proof based on tight exchange. Only the coordinates in V=U∪B0 change;
The remainder can be divided into the constant coordinate J and the constant zero coordinate Z. Let t=|U|, b=|B0|, N=t+b be
The independent set of the induced graph G[V] is b. All the maximum rows in the induced graph correspond exactly to the maximum rows in the original graph. Moreover, the fixed coordinates can be recovered from the variable coordinates; therefore, the row rank remains D.

If the same proof for the matching of tight sets holds for t=b, it contradicts the case for D≤t+1≤m+1 and D≥2m−a in the context of m>a+1. Therefore, b<t ...

$$
 2m-a\le D\le N\le2m-1,\quad
 1\le N-2b=t-b\le a,\quad |Z|=m-t\le a.\tag{UCD2}
$$

Remove non-critical edges from G[V] to obtain graph H that generates α-critical, without changing the independent set size b.
H There are no isolated vertices; otherwise, that coordinate would always be equal to one among all the largest rows in the original graph, violating the definition of V.
If H has c components, and each component contains a fixed number of rows as well as c−1 independent homogeneous relations, then it follows that D≤N−c+1, and consequently c≤a. The sum of the non-negative defects in each connected component is at most a.

Applying the finite basis theorem to at most a components respectively, it can be shown that H is a completely odd subdivision of the bounded-size basis graph B; the upper bound on the number of vertices in this basis graph depends solely on a. By making finite selections and then taking subsequences, B can be determined.
Take another subsequence such that for each edge in the base graph, either l_e remains constant or tends to infinity.
At least one of them tends to infinity, because of N≥2m−a→∞.

**Step 3: Omissions of words with bounded word length can only occur within a fixed and finite set.** For any fixed ell≥1, there exists a sufficiently large m such that (PRD4) holds. For any word |u|=ell, the corresponding input subfamily maintains a rank of at least 2m−a−ell, and it also satisfies δ(u)≤a+ell−1. Therefore, the rank of the output row is at least 2m−2a−2ell+1. If u omits the variable vertex x, then (UCD1) and N≤2m−1 provide a solution.

$$
 L_{\beta(x)}\le2a+2\ell-3.\tag{UCD3}
$$

The constant element in J must not be omitted, because u still retains at least one maximum independent set.
Let E represent Z plus all the vertices assigned to all bounded L_v. Since the size of each assignment class is 1+L_v, |E| has a constant upper bound e that is independent of the sequence order; however, the sizes of the remaining assignment classes L_v tend to infinity. Furthermore, because at least one of L_v tends to infinity, |Q\E| is ultimately at least equal to two.

Fix T=T(e), where T(e) is defined by (CIE). For sufficiently large sequence terms, all unbounded L_v values exceed 2a+2T−3, and also m≥a+T+2. Therefore, (UCD3) ...
**Applicable to words of all word lengths ≤T** and explain it in detail.

$$
 Q\setminus E\subseteq Qu\qquad(|u|\le T).\tag{UCD4}
$$

This does not only apply to taking subsequences from a pre-selected finite set of words; the inequality depends solely on the word length, and therefore holds uniformly for the entire alphabet of this automaton and all these words.

**Step 4: The contradiction between the common image core and synchronization.** Take R=Q\E; |R|≥2 is already known.
(CIE) It can be guaranteed that there exists an actual word with a length at most T(|E|)≤T(e) such that omitting one of the points in R leads to a direct contradiction with (UCD4). Since no counterexample sequence exists, this proves (UCD). This polynomial bound replaces the weaker argument that directly counted at most 2^e possible images and then removed duplicate prefixes.

**Remove the explicit threshold for the subsequence.** The above proof of compactness can be quantified. First, select an integer K=K(a) such that all base graphs B generated in the second step contain at most K vertices. Define an integer recursive sequence

$$
 R_0=0,\qquad e_i=a+K(1+R_i),\qquad T_i=e_i^2-e_i+2,\qquad
 R_{i+1}=2a+2T_i\quad(0\le i<K),
$$
$$
 \boxed{M(a)=a+K(1+R_K)+2.}\tag{UCD-M}
$$

This number constitutes a sufficient threshold for (UCD) and (UCD-G). The proof does not require taking limits on the sequence of automata: for any hypothetical counterexample involving m≥M(a), the second step still leads to the same conclusion regarding the existence of a bounded base graph.
Since each assignment class constitutes a split of the tight core, N=∑_(v∈B)(1+L_v)≥2m−a, there must be at least one L_v>R_K. At most, the remaining K−1 branch points cannot fill all K non-overlapping intervals (R_i,R_(i+1)]; therefore, one of these intervals must be empty.

Fix such an i, and place the assignment classes of Z and all L_v≤R_i into E; then
|E|≤a+K(1+R_i). All other assignment classes satisfy L_v>R_(i+1)=2a+2T_i.
And m≥M(a)≥a+T_i+2. Therefore, (UCD3) simultaneously rules out the possibility of omission Q\E for words of all word lengths ≤T_i. At least one high- L_v assignment class remains in Q\E, so |Q\E|≥2;
However, (CIE) within a length of T(|E|)≤T(e_i)=T_i will inevitably lead to omissions, which is contradictory.

K itself can also provide a completely explicit but quite large upper bound. Here, existing quantitative results regarding finite bases are utilized.
**It is not the case that this paper newly proves the finite basis theorem of α-critical or its graph theory constants.**.
It is clearly stated in [*Facets with Fixed Defect of the Stable Set Polytope*, on page 15 of the author’s manuscript, in the quantitative paragraph following proof Theorem 11](https://www.researchgate.net/publication/225143346_Facets_with_fixed_defect_of_the_stable_set_polytope) of Lipták–Lovász that for the connected α-critical graph of the defect δ≥1, the number of vertices with a degree of at least three is at most 2^(8δ²+1). This conclusion is derived from the upper bound 2^(8δ²) on the cycle rank on page 455 of Lovász–Plummer, *Matching Theory*,. Therefore, for all 1≤δ≤a, the same value can be uniformly applied.

$$
 C=2^{8a^2+1}.
$$

Doignon–Fiorini–Joret [Reduction before section Theorem 6 of chapter 4](https://arxiv.org/pdf/0809.3724) It is stated that, except for K3, if a connected base graph with an extremely fine odd subdivision contains r vertices with degree at least three, then it can contain at most binom(r,2) vertices of degree two. Vertices of degree two are not adjacent to each other, and different vertices of degree two cannot have the same pair of adjacent vertices. For components with zero defect value, a separate value of K2 is used.
Considering at most a components from the second step, it is thus feasible to choose

$$
 \boxed{K(a)=a(C+1)^2,\qquad C=2^{8a^2+1}.}\tag{UCD-K}
$$

(UCD-K) and (UCD-M) specify full-parameter thresholds that only involve integer addition, multiplication, and exponentiation, eliminating the need to exhaustively list finite bases first. Each step in the recursive process results in only a quadratic increase in complexity, but the number of steps itself in K is extremely large.
This upper bound is still extremely rough and far inferior to the explicit threshold 13 used in a=2. Its purpose is to eliminate the non-quantitative steps in general existence proofs, rather than to provide a feasible search scale.

It is also possible to compress the recursion into a three-layer exponential tower. Let E_1(x)=2^x and E_(j+1)(x)=2^(E_j(x)) denote the respective sequences; then the above selection satisfies

$$
 \boxed{M(a)\le E_3(21a^2+2)\qquad(a\ge1).}\tag{UCD-Q}
$$

Indeed, log_2 K≤log_2 a+16a²+4≤21a², therefore K≤2^(21a²).
And K≥16, a≤K. Let B=2(a+K)^2+2a+5≤16K²≤2^K.
Recursively obtaining 1+R_(i+1)≤B(1+R_i)^2, we then have 1+R_K≤B^(2^K−1). From this, we get M(a)≤a+K·B^(2^K−1)+2≤E_2(3K). Finally, 3K≤2^(21a²+2) is obtained, leading to (UCD-Q).

Therefore, when m≥E_3(23), it can be explicitly taken.

$$
 a=\left\lfloor\sqrt{\frac{\log_2\log_2\log_2 m-2}{21}}\right\rfloor\ge1,
$$

Substitute it back into (UCD). This represents an additive improvement with a growth rate of at least triple logarithmic square root; the constant and initial threshold values have been specified. However, it is still far from being a fixed-proportion improvement like 2m or an exact upper bound like Problem 4.

**Finite control with the general deletion point lemma.** For all simple base graphs with two to five vertices and no isolated vertices in the `--general` mode that use the same C++ source code, all length vectors with total subdivision vertex pairs ranging from zero to two were enumerated for each graph. A total of 20276 graphs, 87433 maximum independent sets, 169746 occurrences of rank reduction after vertex deletion, and 450160 tight equivalence relations were examined, and all of them satisfied condition (UCD1); however, in only 826 cases did the equality holds in the rank bound, which prevented the incorrect generalization of the equivalence relation observed in K4 to any base graph.

```sh
python3 run.py script scripts/problem4/check_odd_subdivision_deletion.cpp --general 4
```

**Abstract version in the form of a family of sets.** The same argument also leads to a more general conclusion regarding exit. Suppose G represents any point graph of n, τ(G)=m, n≥2m; in any synchronizing automaton, let S be a maximum independent set of G, and define e_G(S) as the shortest word length that prevents S·u from becoming the maximum independent set of G again (a decrease in length also counts as an exit). For each fixed a, sufficiently large values of m will uniformly satisfy this condition.

$$
 e_G(S)\le2m-a-1.\tag{UCD-G}
$$

The proof simply involves replacing the aforementioned counter hypothesis with e_G(S)≥2m−a: all previous actual images of length ≤2m−a−1 still belong to the same family of maximum independent sets. The increase in orbit rank results in exactly the same (UCD2)–(UCD4) as given by (PRD), and it is not necessary for G to be a short-pair graph or to have a restricted letter kernel. The remaining arguments regarding the finite bases and the core of common images hold verbatim. For G=P_h, at most h steps are required after exit to perform compression, thus (UCD-G) implies (UCD).**The explicit threshold 13 has only been proven for the short-pair graph theorem in the previous section; it has not been extended to any automaton (UCD-G).**

This proof does not use finite-sample extrapolation m, nor does it consider single-step anonymous output as an iterable state.
It utilizes real image families of Q·u, the existing finite basis theorem, as well as the aforementioned quantifiable argument regarding core omissions. The conclusion represents only an asymptotic improvement in the upper bound of conditional coverage; it should not be interpreted as a fixed-proportion improvement of c(S)≤h+(2−ε)m, let alone as a complete solution to Problem 4.

**Why hasn’t an exact bound been determined yet?** For example, to exclude targets c(S)≥3m and (UCD), for any fixed a, it is only when m is sufficiently large that τ(P_(m+a))≤m−1 can be achieved. In this case, although the size of S remains the same as that of n−m, it contains at least one less element than the maximum independent set of the short-pair graph. The upper bound on the row rank of the maximum independent set mentioned above cannot be applied to these non-maximum independent sets; moreover, it is not appropriate to simply replace m with m−1 and then proceed with the iteration.
These branches with low vertex cover numbers and the corresponding avoid-or-compress constructions remain the fundamental gaps in the solution of the fully parametric problem.

## Verification sources

- [check_odd_subdivision_deletion.cpp](../scripts/problem4/check_odd_subdivision_deletion.cpp)
