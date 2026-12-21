---
id: L-PREFIX-TARGET
status: proved
statement: "If |v|=ℓ≥1, R_{2ℓ}⊆C and (Cv)∩C⊆{A}, then Sv=A=Av."
requires: [L-PREFIX-GROWTH]
---

# A single target at the entrance

[Route](main-short-pairs.md) · Uses [L-PREFIX-GROWTH](lem-prefix-growth.md)

<a id="problem4-prefix-single-target"></a>
Let $v$ be a word over the original alphabet with $\ell=|v|\ge1$. Suppose $R_{2\ell}\subseteq\mathcal C$ and $(\mathcal Cv)\cap\mathcal C\subseteq\{A\}$. Then $Sv=A\in R_\ell$ since $S,Sv\in\mathcal C$. Also $Av=A$, since $Av=Sv^2\in R_{2\ell}\subseteq\mathcal C$.

An empty intersection is therefore impossible. Only the identities of the actual prefixes matter. Neither synchronization nor strong connectivity is needed. The weaker condition $R_\ell\subseteq\mathcal C$ alone does not ensure $Av=A$.
