---
id: E-DELETION-DIRECTED
status: proved
statement: "For even b≥6 and k≥4b there is a strongly connected minimal alphabet on n=kb states of 2k letters, all of defect b−2. For at least k(b−4) points the other n−1 points are singleton strong components under letters fixing that point. Yet every pair in different blocks of size b merges in ≤k−1 steps while fixing one endpoint throughout. The maximum merging length is ≤k+b+2."
requires: [D-DELETION-KERNELS, T-DELETION-ESCAPE]
---

# Directed motion with almost all components singletons

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md)
and [T-DELETION-ESCAPE](thm-deletion-escape.md)

Use cyclically indexed blocks $B_i$ of size $b$, with local positions
$0,\dots,b-1$ taken modulo $b$. Positions $0,1,2,3$ are marked.
For $t=0,1$ the letter $a_i^t$ fixes all states outside $B_i$.
At position $z$ of $B_i$ apply the first applicable rule.

1. If $z\equiv t\pmod 2$, move to position $z+1$ of $B_{i+1}$.
2. If $z$ is marked, stay at the same state.
3. Otherwise move to position $4$ of $B_{i+1}$.

The image consists of the other blocks and the two fixed marked
positions of $B_i$. Both of these positions would be fixed under all
remaining letters upon deletion of $a_i^{1-t}$. Thus every letter is
indispensable as soon as synchronization is shown.

## Paths and mergers

At each step one can advance a block and increment position. At
position $4$ one can also advance without incrementing, by using
the odd letter. Thus for any prescribed start and end positions and
any number $\ell\ge2(b-1)$ of forward block steps one can realize
those positions. Increment to $4$, wait as needed, then increment
to the desired position. This gives strong connectivity by choosing
$\ell$ in any required residue class modulo $k$.

For states in different blocks choose the longer of the two forward
block distances, at least $k/2\ge2b$. Follow the path just constructed
to the other state. No letter uses the destination block as its
source, so the destination stays fixed. This takes at most $k-1$
letters.

For two states in one block increment the first until it reaches
position $0$, in at most $b-1$ steps. Stop early at a collision or
a separation of blocks. If still together and distinct, the odd
letter separates them unless the second position is $2$. From
positions $0,2$ use the even and then the next odd letter to reach
$2,4$ in one block. Its odd letter now separates the states.
The total cost is at most $(b-1)+3+(k-1)\le k+b+2$.
Successive mergers give synchronization and the fixed pairs prove
minimality.

## Comparing the two tests

For any $p$ at an unmarked position in $B_j$, no letter of block $j$
fixes $p$. The remaining letters take only forward block steps or
loops, with no forward step out of $B_j$. Hence all $n-1$ strong
components at $p$ are singletons. The unfiltered component count
has quadratic order.

Take the escape test for pairs with $H=K_n$, $L=1$ and one run.
Now $F_1$ contains only within-block pairs, so $|F_1|\le k\binom b2$
and $v\le2|F_1|$. This alone gives $D=O(nb)$ and
$\operatorname{rt}=O(n^2b)=O(n^{5/2})$. The explicit paths give the
sharper $O(n(k+b))$ reset bound. The escape test also works if the
within-block actions are changed arbitrarily, provided synchronization
and the stated fixed-endpoint cross-block paths survive.
