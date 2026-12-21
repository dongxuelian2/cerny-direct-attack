---
id: T-LARGE-COVER
status: proved
statement: "In synchronizing n≥2m,m≥13,h≥1, if τ(P_h)≥m then every (n−m)-set compresses within h+2m−3."
requires: [T-SUBDIVISION-REDUCTION, L-SUBDIVISION-RANK]
---

# A stronger cover bound at every codimension m ≥ 13

[Route](main-cover.md) · Uses [T-SUBDIVISION-REDUCTION](thm-subdivision-reduction.md), [L-SUBDIVISION-RANK](lem-subdivision-rank.md)

<a id="problem4-large-codimension-cover-improvement"></a>

**Analytic proof; all short-pair graphs, for any finite alphabet.** Let m≥13, n≥2m; the automata are synchronizing, and |S|=n−m. For any h≥1,

$$
 \boxed{\tau(P_h)\ge m\quad\Longrightarrow\quad
          c(S)\le h+2m-3.}\tag{LCI}
$$

Equivalently, if c(S)≥L and h=L−2m+2≥1, then τ(P_h)≤m−1.
Compared with the existing h+2m−2, this one**infinite codimension, all graphs** The covering tangent point is advanced by one layer.
The separation of reset rows under semi-density ensures that this theorem requires only synchronization, rather than strongly connectedness.
It remains a conditional compression bound and is not an exact formula for F(n,s,r); nor has the same strengthening for m=6, … ,12 been proved in this section.

**Proof.** When the vertex cover number exceeds m, a short-pair can be directly found within S; therefore, it only needs to be equal to m.
Suppose c(S)≥h+2m−2. After the preceding cycle exclusions the core G0 has N=2m−2 vertices and contains a spanning totally odd subdivision H of K4. By (SDE2) every letter has corank at most one.
For (K4D2), the unique omission output x for each singular letter f satisfies L_β(x)≤1.
Let J denote the isolated vertex of the original graph; its coordinates are all equal to one in the largest row, and it can be restored using the kernel row without increasing the corank.

The well-proven theorem of three-loss rank, stated in Pin, states that for any automaton containing words with a rank at most n−3, there exist words whose length is at most nine. Synchronization ensures the existence of such words; this theorem does not require the automaton to be strongly connected – see Pin [In *On two combinatorial problems arising from automata theory*, at the beginning of section 3](https://www.irif.fr/~jep/PDF/TwoCombinatorial.pdf) for details, which explicitly states that the k≤3 case of the general rank problem has been proven. The nine-step proof is also outlined in [Page 2 of the paper by Szykuła](https://arxiv.org/pdf/1702.05455).
This classic theorem is an external input and will not be re-proven in this section.

In such a nine-step word, extract the prefix w that first results in a corank of at least three.
Each letter has a corank of at most one, hence δ(w)=3; its last letter f must be singular.
If b=|w|≤9 is written, then Qw⊆Qf is also true, and Qw has exactly two fewer points than Qf.
w The rank of the input row is maintained to be at least

$$
 d_w\ge2m-2-b\ge2m-11.\tag{LCIa}
$$

Indeed, all S images of length ≤2m−3−b remain the largest independent set, and this remains true even after adding w.
The separation of rows by half-density reset provides a lower bound on the input rank. In particular, Qw must not omit any points from J.

Let x denote the omission output of f, namely v=β(x). This can be divided into two cases: L_v=0 and 1.

**L_v=0.** At this point, x=v and H−x are exactly C_(2m−3). The other two omitted points both lie on the cycle.
At most t maximum independent t-sets of C_(2t+1) avoid two distinct vertices. Take t=m−2 to bound the output row rank of w by m−2. Extra edges of the original graph can only shrink this family.

**L_v=1.** Among the three associated paths of v, exactly one has a length of three, while the others have a length of one.
x is either v or the unique internal point assigned to v on this three-edge path. In both cases, H−x contains the subgraph H0=C_(2m−5) ⊔ K2: when v is removed, a two-point tail path connected to a cycle is left; when the aforementioned internal point is removed, the edge formed by v and another internal point remains.
The independent set of H0 is equal to that of m−2, which is the same as the tight core. Therefore, all the output rows belong to the maximum row family of H0.

The other two omissions cannot simultaneously be the two endpoints of K2; otherwise, the independent set size will decrease.
If one cycle vertex and one endpoint are omitted, the maximum number of cycles that can be used is at most m−2, and the choice of endpoint is unique.
If two dots are omitted, at most m−3 circles of the largest size can be used, and choosing either endpoint will only add one additional independent difference direction. Therefore, in both cases, the rank of the output row is at most m−2.

In summary, the row rank of the output of w is at most m−2, and the dimension of the null space of this transformation is exactly three; therefore

$$
 d_w\le(m-2)+3=m+1.
$$

This contradicts d_w≥m+2 given by (LCIa) at m≥13, thus proving (LCI).

It is proved that the use of the last letter of an actual word and its image does not require that this image be closed with respect to other letters.
The value 13 is derived from the nine-step corank reduction theorem and the two-omission counting method; it is not claimed to be optimal. If only the successive 1+3+6=10 step boundaries of Frankl–Pin are used, the same proof yields a weaker threshold value 14.
The exact extreme values that remain undetermined include m=4,q≥14 and m=5,q=15; this theorem neither rules out these small codimensions nor provides a construction for matching all parameters in the case of large codimensions.

**Finite implementation control.**`check_odd_subdivision_deletion.cpp` Traverse all 1715 labeled hexagonal subdivision length vectors of m=4, … ,10, regenerate 63774 maximum independent sets, and check the row rank after 27452 deletions as well as 2300844 tight equivalence relations. In each case, (K4D) holds true.
For all these small parameters, equality holds as well; however, this paper does not claim any stronger general equality based on this observation.
Within the same domain of complete lengths, specify another first omitted point x that satisfies L_β(x)≤1, and then iterate through the other two points; for all three-point omission checks using 235788, the rank of the output rows shall be at most m−2.
The first omission is part of the counting process; therefore, this does not represent the number of sets with three unmarked elements.
The rank of the module 1000000007 is precisely as follows: the largest relevant integral subexpression defined by Hadamard does not exceed 8^9=134217728 and is less than the modulus. This check does not replace the analytic proof for (K4D) or (LCI), nor is it an exhaustive enumeration of the automaton domain of m≥13.

```sh
python3 run.py script scripts/problem4/check_odd_subdivision_deletion.cpp 10 4
```

## Verification sources

- [check_odd_subdivision_deletion.cpp](../scripts/problem4/check_odd_subdivision_deletion.cpp)
