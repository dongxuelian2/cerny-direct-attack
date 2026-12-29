# Question and scope

How many letters can each be essential for synchronization, and what
would a cubic obstruction have to preserve after deleting any one of
them? The [topic map](../research/main-deletion.md) leads to the proof
nodes. The objects here are transformation monoids, kernel colourings,
and strong components in the directed action on unordered pairs. All
costs count original letters. All finite alphabets are allowed.

## Derivations and tentative claims

[The linear bound](../research/thm-minimal-alphabet.md) settles the
order of growth. The remaining extremal question is whether $M(n)=n$
for $n\ge3$. In a smallest example with $m>n$, the
[sink estimate](../research/lem-deletion-sink.md) forces strong
connectivity. For any proper rooted $B$, writing $T=\Sigma\setminus B$,

$$
 |B|\ge 1+\dim W(B)+\min_{a\in T}(r_a-2).
$$

Here $W(B)$ is the minimum-image span and $r_a$ is the minimum rank
after deleting $a$. This follows by substituting $|T|\ge n+1-|B|$
in the dimension bound. Also $\operatorname{lcm}_{a\in T} r_a$
divides $r(B)$ by [rooted nesting](../research/lem-rooted-cliques.md).
The [rank-two test](../research/thm-rank-two-anchor.md) rules out any
rank-two generator. A constant would already reset by itself.

A possible improvement is to bound the length of a chain of invariant
subspaces inside $W(B)^\perp$. Every $U_X$ in the dimension proof
is invariant under $B$, so the strict chain extracted there consumes
at least $|T|$ steps in that lattice. The issue is to charge the
letters of a small rooted $B$ against the dimension saved by invariance.
A highly reducible action may have long invariant flags.

## Proof in progress

For the reset problem fix $\varepsilon>0$. After the sink reduction
one can take a strongly connected minimal sequence with threshold
at least $\varepsilon n^3$ after adjusting the constant. Put
$x=\varepsilon n^2/8$ and $k=\lceil\varepsilon n\rceil$.

* Intersect the kernel graphs of **all** subalphabets whose finite
  pair mergers cost at most $x$. The
  [common obstruction](../research/thm-deletion-obstruction.md) requires
  a spanning family of $k$-cliques and at least $x$ different pair
  distances above $2x$ with the simultaneous local bounds there.
* For every two deletion actions, in at least one direction choosing
  one partner per component must cover at least
  $\varepsilon n^3/(4(n-1))$ pairs by their intersections. This is the
  [incidence test](../research/thm-pair-incidence.md).
* At every length $L$, even using all words through $L$ fixing the
  first coordinate, at least $\varepsilon n^2/4$ ordered pairs have
  the second coordinate in a component of size less than
  $18L/\varepsilon$. The [pruning argument](../research/thm-pair-stabilizers.md)
  pays for exceptional pairs individually.

The open implication is that the first requirement must fail in the
remaining case of large intersections and many small stabilizer
components. A concrete sufficient goal for each fixed $\delta>0$ is
to force $\omega(J_{\lceil\delta n^2\rceil})=o(n)$ for the graph of
pairs with merging length at least $\lceil\delta n^2\rceil$.
Indeed the [clique summation](../research/thm-deletion-cliques.md)
would charge at most $\lceil\delta n^2\rceil$ for every larger size,
and at most $\binom n2$ per remaining size. Then let $\delta$ decrease.

## Computations

The [finite node](../research/calc-minimal-alphabets.md) contains the
coverage argument, commands, counts and source links. The C++17
search exhausts unordered transformation sets on two through five
labelled states using witnesses for every deletion. The Python control
uses explicit semigroup closure and subset and pair searches on
36,209 small alphabets, plus the listed families. The exact question
for unbounded order remains open.

## Failed routes and counterexamples

* A disconnected state graph after deletion can lose arbitrarily many
  letters when restricted to the sink. The
  [padding test](../research/fail-deletion-partitions.md) attains the
  additive bound. A strongly connected deletion can itself have the
  two-edge matching as kernel graph.
* In the [rank-two chain](../research/thm-rank-two-anchor.md) the gap
  between alphabet size and minimum generator rank grows linearly.
  Conversely the [lift](../research/thm-deletion-lift.md) makes every
  letter singular of defect half the order while retaining the reset
  problem and minimality.
* Linear growth of all two-way pair balls occurs even in the
  [classical cycle and fold](../research/fail-deletion-partitions.md).
  Detecting a cubic obstruction also requires many states to remain
  mutually far from a merger.

## Literature and scope

* [Kisielewicz, Kowalski and Szykuła](https://kot.rogacz.com/Publications/Kisielewicz2016ExperimentsWith.pdf)
  use the term *irreducibly synchronizing*.
  [Dżyga, Ferens, Gusev and Szykuła, Section 6](https://doi.org/10.4230/LIPIcs.MFCS.2017.40)
  construct long-reset examples with $k+1$ letters for $n\ge k+3$.
  [Don, Zantema and de Bondt, Sections 3–4](https://arxiv.org/abs/1609.06853)
  study fixed alphabet size, extensions and padding. Requiring every
  available letter in every reset changes the extremal question.
* [Catalano and Jungers, Proposition 9](https://arxiv.org/abs/1805.06723)
  pass from minimally primitive perturbed permutation sets to minimal
  synchronization, with a possible single deletion. Their Section 3
  uses common block permutations. The full deletion family here
  allows kernels with several optimal colourings.
* [Schaefer's article, Lemma 2.1, Sections 5–7](https://arxiv.org/abs/1601.04295)
  and [thesis, Chapter 8](https://hdl.handle.net/10023/9912) treat
  kernel graphs, their generators and inverse synchronization.
  The generator question there minimizes the number of maps needed to
  realize a prescribed graph. Here $M(n)$ maximizes the size of an
  inclusion-minimal alphabet realizing the empty graph.
* [Whiston](https://doi.org/10.1006/jabr.2000.8399) studies independent
  generating sets of the symmetric group. Alphabet minimality forces
  independence of the permutation letters, while the joint deletion
  constraints also account for singular letters.
* [Araújo, Cameron and Steinberg, Theorem 3.5 and Corollary 3.7](https://arxiv.org/abs/1511.03184)
  give uniformity for transitive groups of units. The local group
  proof here compares nested rooted subalphabets, simultaneously on
  every minimum image of the smaller alphabet.
  [Berlinkov and Szykuła, Criterion 1](https://arxiv.org/abs/1412.8363)
  use spanning orbits of stationary rows for synchronization. The
  alphabet count here uses nested minimum-image spans and sums of
  kernel class differences.
* [Volkov, Lemma 1, Theorem 2 and the conclusion](https://arxiv.org/abs/1807.07048)
  give the Higgins lift, its ranks, doubling and preservation of
  strong connectivity. The new calculation in the
  [lift node](../research/thm-deletion-lift.md) concerns the kernel
  graph of every deletion and the exact partition criterion.

## Proposed integration

The proof nodes own the alphabet inequalities, graph representation,
pair bounds, examples and finite results. The open tasks are the exact
alphabet extremum and the implication above. Retain the
[global map](../main.md) and [topic map](../research/main-deletion.md)
as entry points. The arguments use the repository's action conventions,
stability identity and classical pair potential. The other active
reset drafts supply no premises.
