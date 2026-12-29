---
id: D-DELETION-KERNELS
status: proved
statement: "Use a finite complete n-state DFA with n≥2. For B⊆Σ let S(B) be the transformations of B*, r(B) their minimum rank, I(B) their minimum-rank images, P(B) their minimum-rank kernel partitions, and G(B) the simple graph of pairs never merged by B*. Rooted means some state is reachable from every state. A minimal alphabet synchronizes and each B_a=Σ∖{a} fails to synchronize. Write G_a=G(B_a), r_a=r(B_a), and M(n) for the largest minimal alphabet size."
requires: [D-ACTIONS]
---

# Deleting letters

[Map](main-deletion.md) · Uses [D-ACTIONS](def-actions.md)

All products act on the right and lengths count original letters. For an
alphabet $B$ the empty word belongs to $B^*$. In particular
$S(\varnothing)=\{1_Q\}$, $r(\varnothing)=n$ and
$G(\varnothing)=K_n$. Adjoining the identity to a nonempty transformation
semigroup preserves its kernel graph and minimum rank.
Write $\mathcal I(B)$ and $\mathcal P(B)$ for the two families in the
statement. For a word $w$, $\operatorname{supp}(w)$ is its set of letters.

Rootedness concerns the state digraph, with arcs $x\to xb$ for $b\in B$.
It is equivalent to the existence of a unique sink strongly connected
component. Indeed every vertex reaches a sink and each sink is closed.
For a synchronizing alphabet every reset target is reachable from every
state, so rootedness follows. On one state the empty alphabet already
synchronizes.

Minimality is under inclusion. Every reset word then uses every letter.
In particular each letter is indispensable even as a semigroup generator,
since a substitute word over the other letters could replace all its
occurrences. Distinct letters have distinct transformations. Every finite
synchronizing alphabet has a minimal synchronizing restriction, obtained
by deleting letters while synchronization persists. Each deletion can
only increase the shortest reset length or leave it unchanged.

For example, on two states the swap and a constant act strongly
connectedly. The unique minimal restriction consists of the constant
and has a one-state sink. The [sink reduction](lem-deletion-sink.md)
accounts for the cost of repeated restrictions.
