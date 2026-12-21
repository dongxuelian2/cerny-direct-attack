---
id: L-UNIVERSAL-BOUNDS
status: proved
statement: "For 1≤|A|=r<|S|=n−m in a strongly connected synchronizing DFA, ac(S,A)≤min(n−r,binom(m+2,2)). The binomial term bounds c(S) even without strong connectivity. Neither bound needs reachability."
requires: [D-AVOID-COMPRESS]
---

# The two universal upper bounds

[Route](main-problem4.md) · Uses [D-AVOID-COMPRESS](def-avoid-compress.md)

The Szykuła avoid-or-compress lemma applies when some $z$ has $A\nsubseteq Sz$. In the strongly connected synchronizing case take a reset word and append a path from its image to a point outside $A$. The lemma gives $\operatorname{ac}(S,A)\le n-r$. Separately, Frankl–Pin gives $c(S)\le\binom{m+2}{2}$ by synchronization, and $\operatorname{ac}(S,A)\le c(S)$.

See the statement and the references to Szykuła, Frankl and Pin in the [paper](../papers/problem4/main.tex). The $n-r$ term allows success by omission without any rank loss. It cannot be applied to pure compression.
