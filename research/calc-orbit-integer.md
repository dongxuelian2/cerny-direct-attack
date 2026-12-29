---
id: C-ORBIT-INTEGER
status: computer-assisted
statement: "For m=48, r=3, H=2 the rows filled to capacity two in index order give 7150032 local tests, including 4965084 transfers verified by actual words. For 9728 ordered-generator and outside-subset choices with m=2..4, r=2..3 the short loops generate the exact stabilizer, intransitive in 618 cases. The all-singular family passes 18 minimality checks and the parity test gives 3 in place of the cap 2 for all even m from 32 to 128."
requires: [L-ORBIT-INTEGER, C-ORBIT-STABILIZERS, E-ORBIT-INTEGER]
---

# Checking integer transfer and short loops

[Map](main-deletion.md) · Uses [L-ORBIT-INTEGER](lem-orbit-integer.md),
[C-ORBIT-STABILIZERS](cor-orbit-stabilizers.md)
and [E-ORBIT-INTEGER](ex-orbit-integer.md)

Run the [finite control](../scripts/direct_attack/check_orbit_integer.py)
with assertions enabled.

~~~text
python run.py script scripts/direct_attack/check_orbit_integer.py
~~~

## One step of the transfer

Use $P=\mathbb Z/48$ and three outside states, at the boundary
$4rH^2=m$. For each outside state $j$ include a letter rotating
$P$ by one, sending $j$ to zero and fixing the other two outside
states. For all ordered rows $\alpha,\beta\in\{0,1,2\}^3$ take
a row $z$ of mass $48+\ell(\alpha)-\ell(\beta)$ on $P$ by filling
successive entries to capacity two starting at index zero.
At most one entry is one. These are synthetic rows. The calculation
imposes no reachability or global feasibility condition.

For $q=1,2$ take every $T\subset P$ with $|T|\le q$ and every
outside subset $Y$. If $|T|+\beta\mathbf1_Y>q$, verify a pairing
above $q$ on $T\cup Y$ after a word applied to $z+\beta$. Use
the empty word for empty $T$. Otherwise select positive entries
in $Y$ in increasing index order until $q+1-|T|$ units are covered.
Use powers of the first letter fixing the selected points.
The program tabulates the best rotation by testing all 48 powers
on $P$ for each total and $T$. It counts positive lengths of
the first maximizing power and cases requiring two fixed points.

## Stabilizers

For each $2\le m\le4$ and $2\le r\le3$ take the first generator
to be a designated $m$-cycle on $P$ with every possible permutation
on the complement. Take every second generator permuting both sets
separately. For every subset of the complement in increasing order,
compute the full group and filter for the pointwise stabilizer.
Independently find directed paths to and from every tuple image
and generate the semigroup of short loops. Compare as full sets
of transformations. For each failure of transitivity on $P$,
construct the incidence subsets and test their invariance,
divisibility and number of classes. The proper block count
excludes the singleton partition. The domains count generator
lists with repetitions, without quotienting by conjugation.

## Examples

For $2\le k\le7$ use $m=2k+1,2k+2,3k+1$ in the first example.
Check strong connectivity, synchronization and every one-letter
deletion by state and reverse pair reachability. Test the
initial-letter condition, all small prescribed sets and the
literal fold word on $P$. In the second example take every
even $m$ from 32 to 128 and test all powers of the generator.

Expected output, apart from launcher timing, is

~~~text
tests=7150032 transfers=4965084 nonempty=3579820 two_fixed=36288
stabilizers=9728 intransitive=618 proper_blocks=360
minimal=18 parity_tests=49 cap=2 replaced=3
~~~

These tests control separate steps of the analytic proofs.
The [reset estimate](thm-orbit-integer.md) uses no enumeration.
