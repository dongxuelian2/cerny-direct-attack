---
id: L-ADJACENT-SUPPORT
status: proved
statement: "In the strongly connected synchronizing defect-m setting m≥2, h≥1, c(S)≥h+m+1, α(P_{h+ℓ})=n−m, d=m−τ(P_h)≥1, 1≤ℓ≤min(m−1,2d), core plus omitted isolates number ≤2m+ℓd−1."
requires: [L-MULTIPLE-HOLES, L-NEAR-NEIGHBOURS]
---

# Strict bounds on named states in short layer windows

[Route](main-transversals.md) · Uses [L-MULTIPLE-HOLES](lem-multiple-holes.md), [L-NEAR-NEIGHBOURS](lem-near-neighbours.md)

<a id="problem4-adjacent-layer-ten-named-support"></a>
In a strongly connected synchronizing automaton, let
m≥2, n≥m+2, h≥1, |S|=n−m, c(S)≥h+m+1.
Take 1≤ℓ≤m−1 such that the independent set size of the later layer P_(h+ℓ) is n−m; let the vertex cover number of the earlier layer G=P_h be t and d=m−t≥0. D represents all the largest independent set families in the later layer, while I₀, A₀, and W remain as before. If d≥1 and ℓ≤2d, then

$$
 \boxed{|W|\le2m+\ell d-1.}                       \tag{AMH}
$$

When d=0 already exists and is stronger than |W|≤2m, the formula involving the subtraction of one should not be applied.
This is a general analytic conclusion that holds for any codimension and does not depend on the classification of finite graphs.

The S at depth ≤m seem independent within G, and their union covers Q. Therefore, every vertex in G belongs to an independent set of size at least n−m. The S at depth ≤m−ℓ all seem to be contained within D, hence a=|A₀|≤ℓ.
Let the intersection and union of B=(⋃D)\I₀, p=|I₀∩V(G)|, Hajnal be denoted by (INR).

$$
 |B|\le2(m-a),\qquad p\le a(d+1),\qquad |W|=a+|B|+p.
$$

If a<ℓ, then |W|≤2m+(ℓ−1)d≤2m+ℓd−1.
If a=ℓ and |B|<2(m−a), then the integerity property also provides the desired bound.
Only a=ℓ and |B|=2(m−a) remain. The number of independent sets in the later layer with respect to B is m−a, and the maximum set covers B.
I₀ does not have any later-layer edges with B. The perfect matching theorem for semi-density graphs ensures that there exist m−a matching edges on B.
Split U=Q\A₀ using these edges and the single-point block of I₀; all rows of D will form intersection sets.
For the remaining codimension k=|U|−(n−m)=m−a=m−ℓ≥1, the actual image of the total length ≤k still lies within D.
Therefore, the unique exit theorem and (PED) apply; in this case, J=I₀ also holds.

Each non-isolated G in I₀ can only be adjacent to A₀; hence p≤∑_(v∈A₀)|N_G(v)∩I₀|≤a(a+1)/2. Therefore

$$
 |W|\le2m-a+\frac{a(a+1)}2
       =2m+\frac{\ell(\ell-1)}2
       \le2m+\ell d-1,
$$

In the final step, the integers d≥1 and 1≤ℓ≤2d are used. This also indicates that it is sufficient to exclude only those extreme variable supports that exceed the original rough boundary; it is not required that all later-layer graphs possess matching cross-sectional partitions.

**Two consequences of a codimension five.** Use h=10, ℓ=1 for sixteen-step candidates and h=9, ℓ=2 for fifteen-step candidates. At n≥11 the bound C₄≤11 gives late independence number n−5. Since C₃≤9 gives t≥4, we have d∈{0,1}. The two cases yield respectively

$$
 c(S)\ge16\Longrightarrow |W|\le10,\qquad
 c(S)\ge15\Longrightarrow |W|\le11.                \tag{AMH5}
$$

The original problem truly requires these two improvements q≥16 and q≥15, which in turn ensure the satisfaction of n≥17 and n≥16.
In particular, all 81 -class static graphs belonging to the sixteen-step candidate N(G)=11 were simultaneously ruled out through analytic proof; as a result, the remaining static graphs in the earlier layer belonged at most to the 4143 -class. This conclusion also ruled out the possibility involving N(G)<11, due to the omission of the isolated vertex.
In the domain of |W|=11, the naming number is not confused with the non-isolated support number.
For this step, only the support bound is provided separately; for [11:00 domain check](calc-eleven-exclusion.md#problem4-five-fifteen-eleven-excluded) and [Theorem of Fourteen Steps for the Whole Domain](thm-five-exact.md#problem4-five-exact-fourteen), the exclusion of cases with codimension five has been completed, but the exact form of the complete Problem 4 expression remains uncertain.

For example, with m=5, L=16, h=10, H=11, the bound C₄≤11 makes the late family D the full family of maximum independent (n−5)-sets. Then R=L−H−1=4 gives a≤1, so the coarse bound (MH4) reads |W|≤14. For L=15 the coarse bound is eighteen.
These two rough estimates have been improved by (MH5) to 11 and 12, respectively; for general parameters, the minimum bounds can still be obtained according to the respective assumptions in (MH2), (MH3), and (MH5), without arbitrarily using the bounds derived from the later layer.

`check_low_cover_support.cpp` checks all 59,809 pairs of nested labeled graphs G⊆H on one to five vertices. It constructs I₀,A₀ from the maximum independent sets of H and checks (MH3) for each pair.
The conclusions regarding general parameters are derived from the aforementioned proofs involving adjacency and the maximum intersection set.

**Single-step representation for any common number of isolated vertices.** Let b=|W| be given, and fix an actual letter f.
G contains P₁, therefore the isolated vertices of G do not collide with each other or with any other inputs; all the kernel blocks within W are subsets of the clique of G. f is injective on any maximum independent set of G, so its global corank is at most t.
Let κ J₀ inputs enter W. Their images are all contained within each Df; due to h<H, each Df remains an independent set of G within graph (n−m)-, hence κ≤α(G[W])=b−t.

The remaining |J₀|−κ common inputs correspond to distinct states in J₀, and there are no other preimages.
By removing these inputs and their corresponding outputs, we are left with b named inputs, κ auxiliary inputs, and b+κ outputs; the auxiliary inputs inject into W in a one-to-one manner. Each of the finite portions in the D rows contains b−m points, and all κ auxiliary inputs are additionally included. The desired outcome is an independent set of G, which, within this framework of finite outputs, contains b+κ−m points, with at most d named or auxiliary isolated vertices being omitted. At most d auxiliary outputs may be missing in the entire letter image, since any actual configuration Df will omit at most d G isolated vertices.

Therefore, for fixed m and (MH2), a finite set of graphs, a family of named sets, cycle kernels, and single-step output domains can be obtained.
The maximum frame size is at most 2b−t, and it does not increase with the original n. When J₀ is empty, the entire actual state set is used; if it is non-empty, a single common member column is sufficient to check the static row rank. However, in general, it is not possible to determine the closure of a family of sets based on only one common element. Additional distinctions must be made within the closure.
|J₀|=0,1, … ,d and |J₀|≥d+1; these represent a finite number of categories, and such representation does not violate the principle of finiteness.
In particular, when the finite row space is empty, this constant member column must still be retained; non-zero actual rows cannot be regarded as zero rows.

Specifically, in H_D, there are no edges within J₀, and the way its points are adjacent to W is exactly the same. A permissible target can omit at most d J₀ points; if |J₀|≥d+1, it must retain at least one common point, and thus always satisfy the same W—J₀ independence condition. If |J₀|≤d, then targets that omit all common points must also be examined; this case should not be confused with the former. This restriction applies only to the conditions for static set families and does not allow the merging of common states during actual continuous operations.

**Range correction.** In the previous version, the term “a list of common members” was used simultaneously for both the row rank of general multi-deficient graphs and their closures, which was an overly broad formulation. For example, taking Q={a,b,u,v} and G with only the edges ab and D={{u,v}}, then H_D represents the graph formed by all pairs of points except uv, and D happens to be its largest independent set.
If u,v is directly combined into a single common element, the target base size decreases from two to one, and all target single elements will incorrectly be regarded as additional targets. This static illustration demonstrates that it is necessary to retain the category of quantities; it does not constitute a counterexample to the synchronizing automaton, nor does it deny the applicability of the specific single-gap reduction using N−3≥2 mentioned above.

This necessary one-step reduction handles any number of holes. Whether the dynamic constraints can be excluded or realized at arbitrary codimension is separate. Independent normalization of auxiliary input and output labels precludes direct composition. Two-letter tests must restore the identity of each actual isolate. No complete enumeration for general m, new uniform numerical upper bound or matching lower bound follows here. The reduction settles the static question of whether the label count must grow with n for multiple holes. The shared identities needed for bounded mixed words are supplied by (BW1)–(BW2) below.
The issues of global exclusion and practical implementation for infinite lengths have not yet been resolved.

`check_low_cover_support.cpp` Directly generate families of maximum independent sets on all 33867 graphs with at most six vertices labeled, and verify that the strengthened conditions contained in (MH1) include those involving a; ensure that any existing star families that also satisfy these conditions are retained.
This finite control does not replace any of the aforementioned parameter proofs.

## Verification sources

- [check_low_cover_support.cpp](../scripts/problem4/check_low_cover_support.cpp)
