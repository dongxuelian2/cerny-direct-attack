---
id: T-SHORT-RETURNS
status: proved
statement: "Along a strongly connected synchronizing sequence take A=Qv with |v|=o(n²) and D(2|v|+k)−(n−|A|)=o(n) for every k=o(n²). Let ρ_K(A) be the minimum rank on A of products (including the identity) of words u with 1≤|u|≤K and Au⊆A. If lim_{K→∞} limsup_{n→∞} ρ_K(A)/n=0 then rt=o(n³)."
requires: [L-STABLE-OBSTRUCTION, D-RESET-PROFILE]
---

# Short returns and long excursions

[Route](main-subcubic.md) · Uses [L-STABLE-OBSTRUCTION](lem-stable-obstruction.md), [D-RESET-PROFILE](def-reset-profile.md)

Here is a consequence which also applies when short words have linear
corank. On an image $A=Qv$, take as letters all words of lengths $1$
through $K$ mapping $A$ into $A$. Write $\rho_K(A)$ for the minimum rank
on $A$ of their products, including the identity.

**Theorem.** Suppose $|v|=o(n^2)$ and
$D(2|v|+k)-(n-|Qv|)=o(n)$ for every $k=o(n^2)$. If
$$
\lim_{K\to\infty}\limsup_{n\to\infty}\rho_K(Qv)/n=0,
$$
then every set of linear size compresses in $o(n^2)$ letters and
$\operatorname{rt}=o(n^3)$.

*Proof.* Otherwise take the sets $S_n$ above along a subsequence.
The assumed stability gives the same bound on $b(k)$, so the matching
argument gives the same sparse graph on $A$ at some fixed $\tau<T/2$.
Let $h$ be its number of edges, hence $h=o(n^2)$. Choose integers
$K_n\to\infty$ slowly enough that $K_n(h+1)\le\tau n^2$.
Form a directed graph on unordered distinct pairs in $A$ and a terminal
vertex. A word of length $1$ through $K_n$ gives an arc whenever it
maps both endpoints into $A$, or merges them anywhere (an arc to the
terminal). The word may depend on the pair, and its action on the
remaining states is unrestricted.

Any pair reaching the terminal does so in at most $h$ arcs. Otherwise
the final $h+1$ arcs of a shortest path start at $h+1$ distinct pairs
in $A$, each mergeable within $\tau n^2$ original letters. This contradicts
the definition of $h$. Thus every pair in $S_nv$ is unable to reach the
terminal, since $|v|+\tau n^2<Tn^2$ eventually. In particular every
product of return letters is injective on $S_nv$. This forces
$\rho_{K_n}(A)\ge\varepsilon n$, contradicting the iterated limit by
monotonicity in $K$. The greedy estimate gives the reset bound. $\square$

This argument also proves an unconditional necessary condition for
$\operatorname{rt}=\Omega(n^3)$. After subsequence extraction, take the
sets $S_n$ supplied by the greedy estimate and any images $Qv$ of
asymptotically maximal subquadratic-length corank as above. Every word
merging any pair in $S_nv$ must have a gap longer than $K_n$ between
visits of the pair to $(Qv)^2$, counting time zero and the first merger
as visits. The unrestricted subcubic question includes the cost of these
excursions. [Rodaro and Venturi, Question 8.1](https://arxiv.org/abs/2612.02285)
asks whether every simple minimum-state counterexample to the quadratic
bound must be irreducible.
