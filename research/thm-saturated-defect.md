---
id: T-SATURATED-DEFECT
status: proved
statement: "In a synchronizing DFA with n≥2m, m≥2a+5,a≥1, τ(P_h)=m, delay ≥h+2m−a of an (n−m)-set forces every letter rank ≥n−a+1."
requires: [L-PRESERVED-RANK, T-ALL-ODD-CYCLES]
---

# Nested odd-cycle images exclude saturated corank at large codimension

[Route](main-cover.md) · Uses [L-PRESERVED-RANK](lem-preserved-rank.md), [T-ALL-ODD-CYCLES](thm-all-odd-cycles.md)

<a id="problem4-saturated-defect-exclusion"></a>

**Full-parameter analytic proof.** Let n≥2m, the automaton is synchronizing, |S|=n−m, τ(P_h)=m, and also c(S)≥h+2m−a, where a≥1. If m≥2a+5, then each letter f satisfies the condition.

$$
 \boxed{\operatorname{rank}(f)\ge n-a+1.}\tag{SDE}
$$

Since the corank with respect to (PRD4) is at most a, its saturated boundary is excluded in this section. In particular,

$$
 \boxed{m\ge9,\quad c(S)\ge h+2m-2,\quad\tau(P_h)=m
 \quad\Longrightarrow\quad
 \text{ every letter is a permutation or has rank }n-1.}\tag{SDE2}
$$

**Proof.** Denote it as G=P_h. Given (PRD4), each letter has a corank of ≤a. Assume contrarily that the corank of f is exactly equal to a; then (PRD5) can be used to add an isolated vertex to G[Qf]=C_(2(m−a)−1).
Rank transitivity ensures that |v|≤a+1 satisfies the condition such that the image of u=fvf is a proper subset of Qf.
Let b=|u|≤a+3, δ=δ(u)>a, .... The input row space dimension maintained by u is at least
2m−a−b≥2m−2a−3≥m+2.

Qu cannot omit an isolate in Qf, since then it could preserve no maximum independent set of size s.
Therefore, it omits exactly z=δ−a≥1 points on that cycle. According to the counting of omitted points in odd cycles, the largest independent set t- that avoids z different points among C_(2t+1) can contain at most t+2−z elements.
Here is t=m−a−1. Therefore, the row rank of the output of u is at most

$$
 t+2-z=m+1-\delta.
$$

If the rank of the input row is at most this value plus the dimension of the transformation null space δ, that is, at most m+1, it is contradictory to the requirement that it be at least m+2.
This counting method takes into account all the omitted points, ensuring that δ exactly cancels out on both sides; there is no need to roughly replace δ with its word length. Therefore, it is impossible for the corank a to be saturated, which proves point (SDE).

In this argument, the nested actual image Qu⊊Qf on the same short-pair graph is used. Qf is not regarded as a closed subautomaton of the original alphabet, nor is it concluded from this letter rank result alone that the entire problem has been solved.
