---
id: Q-FAST-ONSET
status: conjectured
statement: "For every hypothetical strongly connected synchronizing sequence with rt≥δn³ and fixed δ>0, a stable-image extraction has, for every ε>0, a continuity time 0<t<ε with liminf |E_{⌊tn²⌋}[A]|/n²>0."
requires: [D-RESET-PROFILE, T-SMALL-CORANK, L-STABLE-OBSTRUCTION, T-BATCH-THRESHOLDS]
---

# Can internal fast edges have zero onset time?

[Route](main-subcubic.md) · Uses [D-RESET-PROFILE](def-reset-profile.md), [T-SMALL-CORANK](thm-small-corank.md), [L-STABLE-OBSTRUCTION](lem-stable-obstruction.md), [T-BATCH-THRESHOLDS](thm-batch-thresholds.md)

This is a sufficient route to $R_n=o(n^3)$. If every set of fixed positive density compresses in $o(n^2)$ uniformly, greedily descend to $\varepsilon n$ states and pay at most $\binom n2$ per remaining drop. Then let $\varepsilon$ tend to zero. Conversely, cubic delay forces an $\Omega(n^2)$ compression time on a positive-density set along a subsequence.

[The stable-image reduction](lem-stable-obstruction.md) forces $0<c<1$ and an initial positive-length interval with $f=0$ in that situation. At the same time the full graph has at least $\lfloor tn^2\rfloor$ edges for sufficiently small fixed $t>0$. Producing $f(t)>0$ arbitrarily early contradicts this by the [multiscale matching argument](thm-small-corank.md). The estimate $\kappa_2\le c^2/2$ in [T-BATCH-THRESHOLDS](thm-batch-thresholds.md) only bounds the onset from above. A single early edge from [stable image compression](lem-image-compression.md) does not suffice.

Let $t_*=\sup\{t>0:f(t)=0\}$, taking zero for an empty set. A possible strengthening for $0<t<t_*$ is
$$
\left|E_{\lfloor tn^2\rfloor}\cap\mathcal R(A)\right|=o(n^2),
\qquad \mathcal R(A)=\bigcup_{w\in\Sigma^*}\binom{Aw}{2}.
$$
For sufficiently small fixed $t$, this would contradict the distinct last pairs of a slow compression starting inside $A$. A bound just along the same shortest trajectory would also suffice. A direct amortized reset bound could avoid the need for rapid compression of every large set.

## Tests for the missing estimate

- For $Y=Au$ and $O=Q\setminus A$, record $Y\cap O$, $A\setminus Y$ and slow degrees across the cut in both directions. Their two set sizes differ by $o(n)$ for subquadratic $u$. Two states occurring in different images need not occur together.
- When every short image of $X=Qv$ has maximum fast degree $o(n)$, try to improve the all-image budget $\binom{n-|X|}{2}$ in a way that can be iterated. Track the first exit from $A$, the external segment and the last return. [Cut separation](thm-reachable-cut.md) and [growth](thm-reachable-growth.md) currently improve the constant.
- At $f=0$ the adjacency mixing estimate gives only zero. A positive-density auxiliary incidence, such as omitted points against short images, must first satisfy the uniform row-error condition in [T-RECTANGULAR-MIXING](thm-rectangular-mixing.md). Return costs $|v|+O(n)$ can be ignored a fixed number of times. For a growing number of returns, sum those costs.
