---
id: C-SEMICONSTANT-SQUARE
status: proved
statement: "Every inclusion-minimal synchronizing n-state alphabet of n permutations and semiconstants has reset threshold at most (n−1)², without a connectivity assumption. Every strongly connected synchronizing four-state alphabet of permutations and semiconstants has reset threshold at most nine."
requires: [D-DELETION-KERNELS, L-SEMICONSTANT-SPLIT, L-SEMICONSTANT-GRAPH, T-SEMICONSTANT-ALPHABET, T-SEMICONSTANT-EQUALITY, L-DELETION-SINK]
---

# The square at the alphabet maximum

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md),
[L-SEMICONSTANT-SPLIT](lem-semiconstant-split.md),
[L-SEMICONSTANT-GRAPH](lem-semiconstant-graph.md),
[T-SEMICONSTANT-ALPHABET](thm-semiconstant-alphabet.md),
[T-SEMICONSTANT-EQUALITY](thm-semiconstant-equality.md) and
[L-DELETION-SINK](lem-deletion-sink.md)

The equality theorem gives the square for strongly connected examples
except at order four. We give an analytic argument there so that the
[finite classification](calc-semiconstant-alphabets.md) is optional.

## Four states

Split all semiconstants into units. The split automaton is still
strongly connected and synchronizing. A reset transfers back with
no increase in length. Use any unit $x\to y$ to start the inverse
construction at $\{y\}$, giving $A=\{x,y\}$ in one step.

Call a subset good if some unit goes from outside to inside.
Its preimage under this unit gains a point. For a nonempty proper
subset, some sequence of inverse images under permutation letters
leads to a good set. Indeed the strongly connected conjugate graph
has an entering arc, and pulling back by its permutation gives an
original entering unit.

We claim that at most three such inverse steps are necessary from
$A$. On the six two-element sets, exactly two are good for the
chosen unit. If four or more inverse steps were needed, a shortest
path would visit four distinct bad sets, necessarily at distances
$4,3,2,1$ from the good ones. Denote these sets by $A,B,C,D$ in
order. As the chosen unit already accounts for the two good sets,
the four bad sets consist of $A$, its complement $A'$ and two
sets whose complements are good.

Every inverse permutation letter takes $A$ to $A$ or $B$. We
cannot have $A'=B$ since the two sets would then be closed under
every such letter by complementation. A letter taking $A$ to $B$
takes $A'$ to the good set $B'$. Hence $A'=D$. Consider a letter
taking $C$ to $D$. It takes $C'$ to $A$, so it must take $A$ to
$B$ and $D$ to $B'$. It can only take $B$ to $C$, since $C'$ is
good. Thus this one letter acts as the six-cycle

$$
 A\longmapsto B\longmapsto C\longmapsto D\longmapsto B'
 \longmapsto C'\longmapsto A.
$$

This is impossible for a permutation of four points, of order
at most four. The second gain therefore costs at most four letters.

For a three-element set the complement is a singleton, with at
most four possible positions. A shortest inverse permutation path
to a good set costs at most three. The last gain costs at most
four letters as well. This gives $1+4+4=9$.

## Returning from the sink

From a minimal alphabet of size $n$, the sink reduction leaves a
strongly connected minimal one on $h$ states with at least $h$
letters. Restrictions to a closed set preserve the letter class.
A singleton would leave no letters, and two points require just
one. Thus $h\ge3$, and the alphabet theorem forces equality on
the final sink. The preceding argument or the tree construction
gives the square there. The full cost satisfies

$$
 \operatorname{rt}\le \binom{n-h+1}{2}+(h-1)^2\le(n-1)^2 .
$$

The conclusion uses the maximal number of indispensable letters
in this class. The case of fewer letters in unbounded order
remains separate.
