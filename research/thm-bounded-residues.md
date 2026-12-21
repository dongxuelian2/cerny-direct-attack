---
id: T-BOUNDED-RESIDUES
status: proved
statement: "On strongly connected synchronizing n-state sequences let P be nonempty and proper, |Pt|≤2, and p∈Qv separated on Qv through B. Put l=2n+|t|+|v|. Suppose a real row y supported on X reads a nonzero integer k within ε→0 on every inverse of P through H, each reading at most K points of X for a fixed K≥1. For D=∑ᵢdist(yᵢ,ℤ), the conditions (1+D)l=o(H) and (1+εD)l=o(B) cannot both hold."
requires: [L-INCIDENCE, T-ONE-REMAINING-OUTPUT, T-RESIDUE-SELECTION]
---

# Charging mergers to a bounded number of original inputs

[Route](main-rank-ratios.md) · Uses [L-INCIDENCE](lem-incidence.md), [T-ONE-REMAINING-OUTPUT](thm-one-remaining-output.md) and the threshold argument of [T-RESIDUE-SELECTION](thm-residue-selection.md)

With bounded inverse counts the longer budget can be linear
in total distance to the integers. It need not count the
individual nonintegral entries, even those much closer to
integers than the test tolerance.

## Original inputs in a marked fibre

*Proof.* Assume both small-cost conditions. Take $K$ integral
and $0<\epsilon<1/1000$, allowing a harmless increase of a
zero tolerance. Every fibre through $H-n$ contains at most
$K$ points of $X$, by routing its output into $P$.

Mark the original inputs
$$
       A=\{i\in X:\operatorname{dist}(y_i,\mathbb Z)>1/(100K)\},
                 \qquad |A|\le 100KD .
$$
After an actual prefix $s$, mark exactly the positions in $As$.
Keep all positions of $Xs$, even those of zero weight. Their
labels are the entries of $yM_s$ modulo one. A position outside
$As$ has label of distance at most $1/100$ from zero throughout
the construction. The sum of the distances over the positions
never exceeds $D$. Set
$$
  J(s)=K|As|-|\{i\in X:is\in As\}|\ \ge0 .                         \tag{1}
$$
The second count is nondecreasing and the first nonincreasing.
Whenever a marked position joins another position of $Xs$,
$J$ drops by at least one. Indeed a merger of two marks drops
the first term by $K$, and each newly attached unmarked
position increases the second count by at least one. More
precisely the number of resulting marked positions receiving
two or more positions from the previous cut is at most the
decrease of $J$.

## Finding a label with few possible partners

Write $\ell=2n+|v|+|t|$. If some word through $\ell$ joins
a marked position to any other occupied position, append it
and start again. Otherwise consider the tests of $P$ through
$n$ at this cut. After appending $t$ a marked position still
has its own output. A test reading two marks therefore reads
no other occupied position. For a test reading at most one
mark, all its unmarked contributions together have distance
at most $1/100$ from an integer, since the test reads at most
$K$ original inputs, all outside $A$ for these contributions.

Let $d_i$ be the current distances to zero modulo one.
Every $a\in[1/8,1/5]$ has $|d_i-a|\le\epsilon$ for some
marked position. Indeed otherwise apply the rounding of
[T-RESIDUE-SELECTION](thm-residue-selection.md) at $a$,
rounding to the nearest integer below the threshold in
distance, and to the intervening half-integer above it.
On two marks the distances differ by at most $\epsilon$,
so both use the same rule and the rounded sum is $k$.
On one mark its distance is at most $1/100+\epsilon$,
so it uses the integer rule. The total change on such a
test, including the remaining positions, is at most
$2/100+\epsilon$. With no mark the change is at most $1/100$.
Thus every rounded test through $n$ reads exactly $k$.
This contradicts [L-INCIDENCE](lem-incidence.md) after
division by $k$.

As in the threshold argument, at most $10D$ distances are at
least $1/10$. Integrating over $[1/8,1/5]$ gives a choice
of $a$ with at most $600\epsilon D$ distances within
$2\epsilon$ of it. Choose one marked position within
$\epsilon$ of $a$, with label $z$. Route it to a preimage
of $p$ and apply $v$ at cost at most $\ell$. No marked
position merges at this step. The distinguished position
at $p$ stays separate from all other positions through $B$.

## A block of compulsory mergers

Put
$$
      \mathcal D=\{u\in\mathbb R/\mathbb Z:
                        \operatorname{dist}(u+z,0)\le\epsilon\},
        \qquad m=\lceil1200\epsilon D\rceil+2 .
$$
This set contains no label of distance at most $1/100$.
At most $b=600\epsilon D$ positions have a label in
$\mathcal D$ at this cut. Fix $q\in P$. Every continuation
of length at most $(m+1)\ell$ sending the distinguished
position to $q$ sends an additional sum in $\mathcal D$
to $P$, since $k$ is integral.

Use $m$ steps with allowance $\ell$ per step, decreasing the
remaining allowance by $\ell$ each time. Call all positions
other than the distinguished one active at the start.
Maintain the assertion on the additional sum using only
the active positions. Positions set aside during the block
stay separate from all others through the remaining allowance
including the final $t$ when used. All such costs fit since
$(m+2)\ell=o(B)$.

If a marked active position can join another active position
within $\ell$, append such a word with all active labels
added at coincidences. This costs at least one unit of $J$.
The number of new occurrences in $\mathcal D$ is at most
the decrease of $J$ by (1), since a merger of only unmarked
positions still has distance at most $1/100$.

Otherwise the set $S$ of active positions with label in
$\mathcal D$ is nonempty. Route the distinguished position
to $q$ in fewer than $n$ letters. At most one remaining
output is available after $t$. A hit by a mark must be
its only active hit, and hits only by unmarked positions
have total distance at most $1/100$ by the original input
bound. The additional sum therefore requires a label in $S$.

Use [the two prefixes](thm-one-remaining-output.md) ending
in $v$ for $S$ and the distinguished position. Only one
branch sends a member of $S$ to $p$, and both give the
same distinguished image. Append the first and set aside
the position at $p$. Protection makes it separate from the
others. To check the maintained assertion, suppose a
continuation taking the distinguished image to $q$ sends
this $p$ into $P$. The additional sum on the second branch
must then use the same remaining output after $t$.
Protection on $Qv$ forces every contributing active position
on that branch to be at $p$ just after the prefix. No mark
merged there, and any group of unmarked inputs there has
total distance at most $1/100$. The label at $p$ or the
empty sum is therefore outside $\mathcal D$, a contradiction.
Hence the set-aside position is never read on the required
continuations. This step removes one occurrence in
$\mathcal D$ and creates none.

If $d$ is the total decrease in (1) in the block, at most
$d$ steps used a marked merger and at most $b+d$ steps
set a position aside. Thus $d\ge(m-b)/2\ge m/4$.
Forget all temporary distinctions and start again with
the actual prefix. Marks at the new cut still refer to
the original inputs $A$.

Each completed block, including its initial route, costs
at most $6\ell$ per unit of decrease in $J$. Single steps
between blocks satisfy the same bound. Initially
$J\le K|A|\le100K^2D$. This proves that all completed
work and the next block with its tests have length
$O_K((1+D)\ell)=o(H)$, justifying all fibre bounds.
The nonnegative integer $J$ would decrease indefinitely.
This proves the theorem. $\square$

It is essential to count all original inputs that have
joined a marked fibre. Counting just its marked members
would give no charge for a long succession of small changes
in its residue.
