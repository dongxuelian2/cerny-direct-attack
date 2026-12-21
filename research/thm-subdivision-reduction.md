---
id: T-SUBDIVISION-REDUCTION
status: proved
statement: "In synchronizing n≥2m,m≥8, if τ(P_h)=m and some (n−m)-set has delay ≥h+2m−2, the core has 2m−2 vertices with a spanning all-odd K₄ subdivision, possibly with extra edges."
requires: [T-NEAR-RANK, T-SATURATED-DEFECT, T-ALL-ODD-CYCLES]
---

# Removing three cycle types from the near-maximum rank classification

[Route](main-cover.md) · Uses [T-NEAR-RANK](thm-near-rank.md), [T-SATURATED-DEFECT](thm-saturated-defect.md), [T-ALL-ODD-CYCLES](thm-all-odd-cycles.md)

<a id="problem4-near-maximal-cycle-family-exclusion"></a>

**Analytic proof.** Suppose m≥8, n≥2m, the automaton is synchronizing, |S|=n−m, τ(P_h)=m, and also c(S)≥h+2m−2. Then the row rank of the maximum independent set of P_h must be equal to that of 2m−2, and its non-isolated tight core can only belong to the first category mentioned above.**A core consisting of 2m−2 points that generate all odd K4 subdivisions.** All cases involving odd cycles with chords, odd cycles with K2, and classes that allow edge crossings were excluded.
In this case, additional edges of the first type are still allowed, and it is not mistakenly reduced to a bare subdivision graph.

When the row rank is ≤2m−3, the exit bound for the largest row family obtained by resetting row separation becomes contradictory.
When the row rank is 2m−1, it forms a odd cycle; (OC-ALL) determines c(S)≤h+m+1<h+2m−2. Therefore, only when the rank is 2m−2 does it fall into one of the four categories of kernels. Each letter ensures that the row rank is at least 2m−3; thus, the corank due to (PRD2) can be at most two.
Any omitted output cannot be an isolated vertex, since all maximum independent sets necessarily contain it.

**A cycle with a chord of length three is added.** All its maximum rows are also the maximum rows of the original C_(2m−1).
Each singular letter can retain at most m+1 members from this cycle family; therefore, the row rank it maintains is also at most m+1, which contradicts the required value of 2m−3>m+1. This exclusion actually holds for the case of m≥5.

**Cycles with edges and edge-crossings.** First, ignore the cross-edge to obtain H=C_(2m−3)∪K2, with endpoints u and v.
If the circled letter x is omitted, the maximum number of rows projected onto this circle is at most m−1; adding the option to select an endpoint only provides one additional difference direction e_u−e_v, resulting in an output row rank of ≤m. On the other hand, this value should be at least 2m−5>m (or m≥6 ), which is contradictory. Therefore, any singular letter can only be omitted in cases where u or v are involved.
It is not possible to omit both at the same time, otherwise the independent set size will decrease; therefore, its corank is one, meaning that only one of them can be omitted.
The output-induced graph contains C_(2m−3) with an isolated vertex added, which is precisely excluded by (OI) when a=2, p=c=1, and m≥8 are considered.

None of the three categories contain strange letters, while a synchronizing alphabet must necessarily include such letters. Therefore, only the first category remains.
This is a structural exclusion that applies to any alphabet, any number of isolated vertices, and any codimension. However, this section alone is not sufficient to rule out the first category of cases or to reduce the upper bound on the target value by even one. The subsequent step (LCI) is completed when m≥13 is satisfied, but still, no matching lower bound for the original problem has been obtained.
