---
id: L-DELETION-SINK
status: proved
statement: "A synchronizing DFA on n≥2 states reduces by alternating minimal alphabet restriction and passage to the sink to a strongly connected minimally synchronizing DFA on h≤n states (allowing h=1), with rt(original)≤rt(final)+binom(n−h+1,2). From a minimal alphabet of size m the final one has size at least m−(n−h). If rt(original)≥εn³ then for n≥1/ε the final threshold is ≥εn³/2 and h≥ε^(1/3)n."
requires: [D-DELETION-KERNELS]
---

# Keeping connectivity and minimality together

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md)

The elementary sink estimate also occurs in the
[reduction for state-minimal counterexamples](lem-minimal-counterexample.md).
We give the cost across repeated changes of alphabet and state set.

Restrict to a minimal synchronizing alphabet. If its sink $C$ has $t$
states outside, keep that alphabet until all states have entered $C$.
With $j>0$ occupied exterior states, take a shortest path from any
of them into $C$. Its internal vertices are distinct unoccupied exterior
states by minimality of the path length. It costs at most $t-j+1$.
The number still outside decreases, since $C$ is closed. The total
cost is at most $\binom{t+1}{2}$. Any reset on the restriction to $C$
can now follow.

For the letter count fix a directed forest into $C$ by choosing one
distance-decreasing arc at each exterior vertex. Its labels use at most
$t$ letters. These together with **any** synchronizing restriction on $C$
synchronize the entire current DFA by the same entrance argument. Hence
minimality leaves at most $t$ letters outside that restriction.

Repeat on $C$ until minimality and strong connectivity both hold. Every
proper sink step decreases the state count. The costs add to at most
$\binom{n-h+1}{2}$ by superadditivity of the triangular numbers, and
the letter losses add to at most $n-h$. In particular bounds of the
form $M(h)\le h+c$ for all smaller orders with $c\ge0$ transfer to
minimal alphabets with a proper sink.

Finally, in a synchronizing $h$-state DFA a shortest merger of a pair
visits at most $\binom h2$ distinct off-diagonal pairs, so the threshold
is at most $(h-1)\binom h2\le h^3/2$. Subtracting at most $n^2/2$ from
$\varepsilon n^3$ gives the claims for $n\ge1/\varepsilon$. Thus one
may study cubic delay with **both** hypotheses, even if the initial
letter deletion destroyed connectivity.
