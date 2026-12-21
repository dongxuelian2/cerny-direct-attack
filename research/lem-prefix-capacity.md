---
id: L-PREFIX-CAPACITY
status: proved
statement: "If R_d lies in an s-set family and all but at most d rows X in it satisfy |Xv|<s or c(Xv)≤b for the same word v and b≥0, then c(S)≤d+|v|+b in a synchronizing DFA."
requires: [L-PREFIX-GROWTH]
---

# Exit capacity of actual prefixes

[Route](main-short-pairs.md) · Uses [L-PREFIX-GROWTH](lem-prefix-growth.md)

<a id="problem4-prefix-exit-capacity"></a>
Let $|S|=s\ge2$ in a synchronizing automaton. Suppose $R_d\subseteq\mathcal E$ for a finite family $\mathcal E$ of $s$-sets. Fix an actual word $v$ of length $\ell$ and an integer $b\ge0$. If all but at most $d$ rows $X\in\mathcal E$ satisfy $|Xv|<s$ or $c(Xv)\le b$, then
$$
                         c(S)\le d+\ell+b.             \tag{PFX-hit}
$$

If compression occurs by depth $d$ we are done. Otherwise (PFX) gives $|R_d|\ge d+1$, so some actual image is a good row. Append $v$, then use at most $b$ more letters to compress if necessary.

Likewise, if $c(S)>d$ and $R_dv\subseteq\mathcal F$, at least $d+1$ rows of $\mathcal E$ must map into $\mathcal F$ under $v$. This allows genuine external neighbours. Static safe rows need not occur as actual prefixes, and the full cost $\ell$ of $v$ must be charged.
