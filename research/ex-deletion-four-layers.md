---
id: E-DELETION-FOUR-LAYERS
status: proved
statement: "For every m≥3 there is a strongly connected minimal synchronizing alphabet of four letters on 4m states with transitive permutation letters, a permutation letter with four cycles, no permutation word with a single cycle, a singular letter of defect m+3 and exact reset threshold (m−1)²+5. At each point the other states have at least m−1 strong components under letters fixing that point."
requires: [D-DELETION-KERNELS]
---

# Four layers and a quadratic threshold

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md)

Take columns $i\in\mathbb Z/m$ and layer labels $0,1,2,3$, added
by binary exclusive or. Use these four transformations.

* $a$ advances the column by one everywhere and keeps the layer.
* $p,q$ add $1,2$ respectively to the layer at column zero, fixing
  all other states.
* $c$ changes column $m-1$ to zero and fixes all other columns.
  Simultaneously, at every column, it acts on layers by the row
  $f=(2,1,0,0)$.

The permutation letters act transitively by routing through column
zero. Every permutation word translates the columns, and on each
starting column it translates the layer by a vector depending on
that column. Its $m$-th power therefore fixes the columns and has
order at most two. No permutation word can have a cycle of length
$4m$. The image of $c$ has size $3(m-1)$.

## Deletions and the layer cost

Deleting $c$ leaves permutations and deleting $a$ leaves a column
action of minimum rank $m-1$. Take two states in the same column.
Their columns stay together, and the layer actions are $f$, a
translation or the identity. Without $p$ the layer pair $02$ is
preserved. Without $q$ all layer pairs except $23$ form a nonempty
set preserved by the remaining letters. Each deletion therefore
has a nonempty kernel graph.

For a single starting column, resetting its four layers needs at
least three active occurrences of $p,q$ in total. The deletion
tests require both. Before the first translation the image contains
$012$, since $f$ permutes that triple. With just one occurrence of
each translation, taking them consecutively leaves a triple, and
powers of $f$ alone cannot reduce a triple to one. If separated
by $f$-steps, consider their order.

* Starting with $p$ gives $013$ from $012$. One or more $f$-steps
  restore $012$. The remaining translation and $f$-steps can
  leave no fewer than two points.
* Starting with $q$ gives $023$. One or more $f$-steps leave $02$.
  Now $p$ gives $13$, which never merges by powers of $f$.

## Accounting at the last column merger

Projection to the columns is the Černý automaton with extra identity
letters. The word

$$
 W=c(a^{m-1}c)^{m-2}
$$

takes all columns to zero in $(m-1)^2$ steps. For the lower bound,
in any column reset let $A$ count advances and let $u_i$ count
effective folds from $m-1$ on the path starting at $i$. Its final
column is $i+A+u_i$ modulo $m$. Thus the $u_i$ realize every
residue, and some path needs at least $m-1$ effective folds,
separated by at least $m-1$ advances each. This costs at least
$(m-1)^2$ occurrences of $a,c$.

In a full reset take the first prefix leaving a single column.
Let $j$ count occurrences of $p,q$ before this happens and $l$
count them afterwards. Two initial columns remain distinct up to
the last column merger. Each earlier translation can act on at
most one of the two trajectories. The layer test gives
$j+2l\ge6$ and $j+l\ge3$.

If $j+l=3$ then $j=0$. The layers still include the triple $012$
on the surviving column, so at least two more occurrences of $c$
are needed. If $j+l=4$, then $j\le2$. At least one of the two
trajectories has yet to reset its layers and at least one further
$c$ is needed. All cases require at least five letters beyond the
column bound. The word $Wpq c q c$ attains it, since $012$ goes
to $123$, then $01$, then $23$, then a singleton. This also
completes the proof of minimality.

## Scope

No letter fixing a point can be $a$. In the action of such letters
on the other points, transitions between different columns can only
go from $m-1$ to zero. Thus each point has at least $m-1$ components
in the [letter stabilizer test](thm-pair-stabilizers.md). The
[permutation cut theorem](thm-permutation-cuts.md) applies directly
with four cells. This family exhibits a quadratic lower bound under
its hypotheses, including a growing defect. The
[finite controls](calc-permutation-cuts.md) check the length and
all four deletions independently.
