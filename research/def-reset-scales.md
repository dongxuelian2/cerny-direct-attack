---
id: D-RESET-SCALES
status: proved
statement: "In an extracted strongly connected synchronizing sequence, α is the minimum limiting rank density attainable in o(n³) letters, m=1−d(0+) is the stable density and b_* the infimum of the limiting minimum rank densities at in letters over fixed positive integers i. Then α≤m≤b_*."
requires: [D-RESET-PROFILE]
---

# Linear, subquadratic and subcubic rank densities

[Route](main-kernel.md) · Uses [D-RESET-PROFILE](def-reset-profile.md)

Use right actions and count original letters. A unique sink component
can be reached in at most $n(n-1)$ letters. Hence work on strongly
connected sequences, passing to subsequences for the stated limits.

| Symbol | Meaning |
|---|---|
| $\mu(x,y),\tau(S)$ | Shortest merger of two states, and shortest strict size decrease of $S$ |
| $E_i,G_i$ | Simple graph of pairs with $\mu\le i$, and its complement |
| $D(L),d(t)$ | Maximum defect within $L$ letters, and the limiting value of $D(\lfloor tn^2\rfloor)/n$ |
| $c,m,A$ | $c=d(0+)$, $m=1-c$, $A=Qv$ with $|v|=o(n^2)$ and $|A|/n\to m$ |
| $H_t,f(t)$ | $E_{\lfloor tn^2\rfloor}[A]$ and the common limiting degree divided by $n$ at regular times |
| $b_*$ | Infimum over fixed $i$ of the limiting minimum rank density within $in$ letters |
| $\alpha$ | Minimum limiting rank density attainable in $o(n^3)$ letters on the extracted sequence |
| $\kappa_j$ | First positive limiting density of distinct ordered $j$-tuples of $A$ merged by one word of length $\le tn^2$ |
| $\kappa,k,D_*$ | $\kappa=\kappa_2\le k=c^2/2$ and $D_*=\sup_j(\kappa_{j+1}-\kappa_j)$ |
| $L(s)$ in [Theorem XV](thm-rank-interpolation.md) | Limiting minimum cost in units of $n^3$ to attain rank density $\le s$ |

The three ranks satisfy $\alpha\le m\le b_*$. A word attaining
$\alpha$ can have length much larger than $n^2$. In [Theorem VIII](thm-one-ninth.md)
the scalar $L$ denotes $\kappa_3$. In [Lemma 9](lem-rooted-thinning.md) the symbol $T$
denotes a different threshold based on independent sets.
All statements about fixed powers take the tuple size fixed before
the limit in $n$.
