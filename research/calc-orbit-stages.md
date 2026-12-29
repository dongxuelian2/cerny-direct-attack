---
id: C-ORBIT-STAGES
status: computer-assisted
statement: "In 15792 two-stage systems with 64 points inside and three outside passing the arbitrary-insertion entry test, the outside rows have rank at most two and the stationary denominator bound holds. Including the uniform inside input gives rank above two in 1356 cases. Of 125 three-stage systems with four outside points, 55 have outside rank three. Of eight further systems with seven outside points satisfying strict halving, two attain rank three."
requires: [D-ACTIONS, L-ORBIT-STAGES]
---

# Checking the rank after first entry

[Map](main-deletion.md) · Uses [D-ACTIONS](def-actions.md)
and [L-ORBIT-STAGES](lem-orbit-stages.md)

Run the [exact matrix check](../scripts/direct_attack/check_orbit_stages.py)
with assertions enabled.

~~~text
python run.py script scripts/direct_attack/check_orbit_stages.py
~~~

## Encoding

Use $P$ of size $m$ and outside points numbered from one.
An array $(a_0,a_1,\ldots,a_r)$ sends one designated point of
$P$ to $a_0$, leaves all other points of $P$ there, and takes
outside point $i$ to $a_i$. Output zero denotes a point of $P$.
After each array average exactly on $P$ and on each outside
orbit, allowing all permutations within each orbit.

Record total mass on $P$ and the individual outside coordinates.
The input rows are the uniform probability row on $P$ and
the individual outside point masses. On the output the compression
to a single inside sum loses no dimension, since entries there
are constant. Thus the outside rank is exact, and adding the
uniform input gives a lower bound on the full matrix rank.
Use integer multiplication after scaling each step by $mq$.
Check ranks by elimination and solve the outside stationary
equations by determinants expanded over permutations. Check the
common denominator of the stages lemma and verify the stationary
equations on the output coordinates, including the mass on $P$.

## Two stages

Set $m=64$ and use the three consecutive orbit lists of sizes
$(1,1,1),(1,2),(3)$. For all $3\cdot4^6$ choices of partition
and outside outputs at the two stages, propagate the set of
starts which have yet to enter, taking entire orbits after
the first stage. Compare the emptiness test with literal
insertion of all allowed permutations. Reject the 11301
choices allowing an outside path to survive. Of the remaining
987 choices, 384 also satisfy strict halving by orbit cost at
the first stage. For every accepted choice take all 16 pairs of
inside exits. This tests the rank and determinant even for
some systems that fail the sufficient first-stage cost bound.
The program verifies the lower bound of one half for entry
at the end of the product in every accepted case.

## Three stages

Set $m=128$ with outside orbits $\{1\},\{2,3\},\{4\}$. Use
the successive lists of outside outputs
$$
 (1,2,0,0),\quad (0,4,0,3),\quad (1,1,2,0).
$$
The remaining sets are $\{1,2,3\}$, $\{4\}$ and the empty set.
Take all $5^3$ choices of the three inside exits. Also add
three singleton outside orbits with output zero at every stage
and restrict each inside exit to $1$ or $4$. These eight
larger cases satisfy the strict cost bound at every stage.

Expected output, apart from launcher timing, is

~~~text
outside_rejected=11301 strict=384 systems=15792
rank_two=6912 full_larger=1356 fractional=9433 max_denominator=567
three_stages=125 rank_three=55
seven_outside=8 rank_three=2
~~~

The largest denominator refers to the least common denominator
of the actual stationary entries. These synthetic products test
the implications after the words have been chosen. They make
no assertion of a large reset threshold or a fibre cap on all
words of a surrounding alphabet. The
[reset bound](thm-orbit-stages.md) is analytic.
