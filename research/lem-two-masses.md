---
id: L-TWO-MASSES
status: proved
statement: "Under the critical-rank hypotheses, if the maximum mass β_{m−1} on ℘_{m−1} is ≤s+1, the maximum γ_m on K_m is <s+1 and independent s-sets of G_m have row rank ≤2m−2."
requires: [T-CRITICAL-RANK, L-COVER-RANK, L-FIBRE-BUDGET]
---

# Paying for neighbourhoods with fractional mass

[Route](main-budgets.md) · Uses [T-CRITICAL-RANK](thm-critical-rank.md), [L-COVER-RANK](lem-cover-rank.md), [L-FIBRE-BUDGET](lem-fibre-budget.md)

<a id="problem4-two-values"></a>

Use the notation of (FB1) and let $q_0\ge2$ bound the clique size
of $G_t$. Put $M_0=|J|+|X|/q_0$. For **every** independent set
$A\subseteq X$ of $G_{t+j}$, use weight one on $J\cup A$, zero
on $N_{G_{t+j}}(A)$, and $1/q_0$ elsewhere. This is feasible at
$t+j$ by checking cliques meeting $J\cup A$ and those avoiding it.
In particular taking $A=I$ gives
$$
\begin{aligned}
 q_0(\beta_{T-t-j}-M_0)
 &\ge q_0(\gamma_{t+j}-M_0)\\
 &\ge (q_0-1)|I|-|N_{G_{t+j}}(I)|\\
 &\ge (q_0-1)b-d+q_0a.                                       \tag{FB10}
\end{aligned}
$$
The last step uses (FB7) and (FB1). Whenever the first two
inequalities are equalities, the vectors
$(q_0-1)\chi_I-\chi_{N_{G_{t+j}}(I)}$ from **all** attaining words
have affine dimension at most $b_{t+j}\le d_{T-t-j}$, by translating
and rescaling the indicated optimizers. The empty independent set
also supplies the zero vector when the common mass is $M_0$.

## Two possible masses on an interval of m steps

Assume the rank theorem's hypotheses. If $\beta_{m-1}\le s+1$,
then $\gamma_m<s+1$. Otherwise equality persists from $m$ to
$2m$ and demands at least $m$ dimensions at mass $s+1$, exceeding
the $m-1$ allowed by (RG1). Thus $\alpha(G_m)=s$ and (FB9) gives
the rank loss. Conversely, rank at least $2m-1$ at depth $m$
forces $\beta_{m-1}>s+1$, excluding every partition into $s+1$
cliques, even when the matching extension in (MA3) is unavailable.

Continue under $\beta_{m-1}\le s+1$. If $G_m$ is triangle-free,
put $J,X$ as in (FB1) at
$t=m$. Then $\beta_{m-1}=s+1$ and $P_{m-1}$ contains a matching of
size $m-1$. Thus under this triangle-free hypothesis the cover
condition and the existence of such a matching are equivalent.
Indeed [the uniform compression consequence](thm-uniform-cover.md#problem4-odd-cycle-span-refinement--uniform-compression-consequence)
forces an independent $(s+1)$-set $A$ even in $P_{m+1}$, since
$m+1+2m-2=3m-1$. Take an optimal cover of $P_{m-1}$.
Every positive column meets $A$ exactly once and each point
of $A$ receives weight one. Each vertex outside $A$ must receive
weight at least one through edges to $A$ by triangle-freeness.
Summing over any subset outside $A$ gives Hall's condition.
The converse uses the matching and the remaining singletons.

There are just two possible support sizes. The
[maximum-set argument](lem-short-span.md#problem4-short-pair-span--2-rank-of-maximum-independent-sets)
bounds $|X|$ by $2m$ since every vertex belongs to an ordinary
maximum row. The uniform point of mass $n-|X|/2$ and the strict
inequality $\gamma_m<s+1$ give $|X|\ge2m-1$.

* If $|X|=2m$, the equality argument gives a perfect matching on
  $X$. The ordinary rows through $m$ have full affine dimension
  $m$ in its choices. By (MA1) a compatible $(s+1)$-set appears
  at $m+1$. The mass then stays $s+1$ through $2m$ and the
  dimensions are $0,\ldots,m-1$. By (MA3) every matching of
  size $m-1$ in $P_{m-1}$ leaves two vertices of $X$ whose pair
  has appeared by depth $m$.
* If $|X|=2m-1$, then
$$
 \gamma_m=s+\tfrac12,\qquad
 \gamma_i,\ \beta_{3m-1-i}\ \in\{s+\tfrac12,s+1\}
                     \qquad(m\le i\le2m).                      \tag{FB11}
$$
  Indeed all graphs involved are triangle-free subgraphs of $G_m$.
  At an extreme point of their clique polytopes, coordinates
  strictly between zero and one have tight edge equations on
  components each containing an odd cycle. A bipartite component
  permits a small alternating perturbation of either sign.
  Hence these coordinates equal $1/2$. The uniform point and
  $\beta_{m-1}=s+1$ now give (FB11). The first prefix index at
  mass $s+1$ is at most $2m-2$, since (RG2) allows at most
  $m-3$ dimensions at $s+1/2$. The suffix value read in order
  of increasing $i$ reaches $s+1$ at least as early.

In the second case fix any matching of size $m-1$ in $P_{m-1}$,
leaving $v$ unmatched in $X$. Every word of length $j\le m$
satisfies $J\subseteq Qw$: (FB10) gives $2a\le1$ since $b=d$.
If $|N_{G_{m+j}}(I)|<|I|$, then $v\in I$ and the neighbourhood
is exactly the set of matching partners of $I\setminus\{v\}$.
Indeed these partners are distinct neighbours. In this event
(FB10) forces mass $s+1$ and all the resulting directions obey
the joint dimension bound there. Otherwise (FB7) is tight and
every replacement slot in $J$ receives a double meeting all
compatible $s$-sets through $m-j$. This separates the words
according to their use of the same unmatched vertex over the
entire interval.

## Simultaneous extension of word kernels

For a general cut, let $P_h$ admit a partition into $D$ cliques.
For **every** word of length $j$ with $i+j+h\le T$, at most
$\lfloor D-\gamma_i\rfloor$ blocks can miss $Qw$. Indeed every
nonempty inverse block is a clique of $P_{h+j}$, and these blocks
partition $Q$. Thus they pay for the full prefix optimum at $i$.
When $\gamma_i>D-1$ every block survives and the new partition
contains every fibre of $w$ inside one of its blocks.

In particular, in the setting of (FB11) take **any** matching of
size $m-1$ in $P_{m-1}$ and add all singleton blocks. For every
$j\le m$ and every word of length $j$, all blocks survive by
$\gamma_m=s+1/2$. Their inverse blocks have size at most two
since $P_{m-1+j}\subseteq G_m$. Consequently
$$
 \boxed{\{\{u,v\}:u\ne v,\ uw=vw\}\subseteq\mathcal M_w
          \subseteq P_{m-1+j},\qquad |\mathcal M_w|=m-1.}      \tag{FB12}
$$
Here $\mathcal M_w$ is a single matching extending all the
merged pairs together.
Every vertex that **some** such matching of $P_{m-1}$ leaves
unmatched must belong to **every** $Qw$ through depth $m$,
by applying survival to its singleton. This strengthens the
inclusion for $J$ above. In the $2m$ support case the same
conclusions hold through depth $m-1$ using $\gamma_{m+1}>s$
from (RG3). These tests retain the original cost of the word
while imposing the matching constraints on its entire kernel.
