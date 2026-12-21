---
id: L-HEAD-DIAGONAL
status: proved
statement: "For a shortest compression of a k-set with hole sets B_i and suffix-merged pairs P_i, if dim T_{B_i∪P_i}=dim T_{B_i}≥h₀ at every step then c(S)≤binom(n−k−h₀+2,2)."
requires: [D-RADICAL-HEAD]
---

# Conditional quotient Frankl obstruction

[Route](main-e2.md) · Uses [D-RADICAL-HEAD](def-radical-head.md)

**Conditional quotient Frankl obstruction.** Along a shortest compression of a $k$-set ($r=n-k$) with prefix images $S_i$, hole complements $B_i=Q\setminus S_i$, $h_i=\dim T_{B_i}$, and suffix-merged pairs $\{p_i,q_i\}\subset S_i$, the exterior-product triangular proof in $\mathbb C^Q/T$ yields compression bound $\binom{r-h_0+2}{2}$ whenever $\dim T_{B_i\cup\{p_i,q_i\}}=h_i\ge h_0$ for all $i$. When that diagonal survival condition fails, two exact metric controls refute unconditional $n\mapsto d$ or $n\mapsto d+1$ Pin–Frankl substitution: Probe-1's ternary $n=6,d=4$ word $c$ has image $\{0,2,4,5\}$ taking length $3>1=\binom{4-4+2}{2}$ to compress, and the $4$-cube copy image has size $4$ taking length $4>3=\binom{4-4+3}{2}$ to compress.
