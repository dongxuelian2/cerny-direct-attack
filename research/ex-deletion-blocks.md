---
id: E-DELETION-BLOCKS
status: proved
statement: "For odd k≥3 and b≥8 there is a strongly connected minimal alphabet on n=kb states with 2k+1 letters, every defect ≥n/8 and at most b−1+3(k−1) point-stabilizer components at every state using letters. In particular for k,b→∞ the stabilizer estimate gives subcubic reset, and for b of order k it gives O(n^(5/2))."
requires: [D-DELETION-KERNELS, T-PAIR-STABILIZERS]
---

# Many indispensable singular letters

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md)
and [T-PAIR-STABILIZERS](thm-pair-stabilizers.md)

Use $k$ blocks $B_i$ indexed cyclically modulo $k$, each of size $b$.
In $B_i$ mark two disjoint pairs $F_i^0,F_i^1$. Call the other $b-4$
points ordinary, and distinguish ordinary points $x_i,y_i$ with
$x_i\ne y_i$. Use the same cyclic order of the $b$ local labels in
every block. Split the other blocks into the next $(k-1)/2$ blocks
$H_i^0$ and the preceding $(k-1)/2$ blocks $H_i^1$.

* For $t=0,1$ the letter $a_i^t$ cycles $B_i\setminus F_i^{1-t}$
  in the inherited order and fixes $F_i^{1-t}$. In each block $B_j$
  of $H_i^t$ it sends every ordinary point to $y_j$ and fixes the four
  marked points. It fixes all blocks of $H_i^{1-t}$ pointwise.
* The letter $d$ sends $x_i$ to $x_{i+1}$ and the other ordinary
  points of $B_i$ to $y_i$. It fixes the marked points.

The defect of $a_i^t$ is $(k-1)(b-5)/2$ and that of $d$ is $k(b-6)$.
Both are at least $n/8$ since $(k-1)/(2k)\ge1/3$ and
$(b-5)/b\ge3/8$. Deleting $a_i^t$ leaves the two points of $F_i^t$
fixed by every remaining letter. Deleting $d$ keeps the blocks
invariant.

## Connectivity and synchronization

The two cycles in each block overlap on the ordinary points and cover
that block. Every point can reach every other in the block. The exits
by $d$ then give strong connectivity.

To merge points in distinct blocks, hold the second in a block $B_j$.
First move it off $x_j$ if needed. Move the first to the exit in its
own block by local cycles. These moves keep the second off $x_j$,
since outside their own blocks they fix points or send them to $y_j$.
Apply $d$ to advance the first block by one while the second stays
in $B_j$. Repeat until the blocks agree.

Inside one block, if a marked point is present, rotate its cycle
to make it ordinary, keeping the other point ordinary if already so.
When both points lie on that cycle, at most four shifts put either
one in the two marked positions. There are $b-2>4$ possible shifts.
When the second point lies outside the cycle it stays fixed. In at
most two such rotations both are ordinary. A letter of a different
block crushing the current block now merges them. Thus all pairs
merge, which implies synchronization by successive pair mergers.
The deletion witnesses prove minimality.

## Component counts

For $p\in B_j$ and each $i\ne j$, one of $a_i^0,a_i^1$ fixes all of
$B_j$ while cycling $b-2$ points of $B_i$. Hence those $b-2$ points
lie in one strong component for the letters fixing $p$. Charging at
most three components to each such block and at most $b-1$ to $B_j$
gives the asserted bound. The general estimate gives
$O(n^2(b+k))$. The explicit merger above even costs $O(kb)$ per
pair, hence $O(n^2)$ for this family. Its purpose is to realize
the hypotheses with growing alphabet and linear defects simultaneously.
