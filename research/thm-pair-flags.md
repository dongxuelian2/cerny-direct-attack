---
id: T-PAIR-FLAGS
status: proved
statement: "For a fixed admissible instance and arbitrary finite alphabet the maximum equals ∑_{L=1}^B I_L, where I_L tests feasibility of capped pair times, binary affine flags and the required graph paths in the maximal alphabet (FA3)."
requires: [D-AVOID-COMPRESS, L-ARRIVAL-SUPPORT]
---

# An exact pair and affine flag formula

[Route](main-arrivals.md) · Uses [D-AVOID-COMPRESS](def-avoid-compress.md), [L-ARRIVAL-SUPPORT](lem-arrival-support.md)

<a id="problem4-pair-flag-formula"></a>

Here is a finite expression for the values in (FA1). It optimizes
over times and binary rows. A feasible table produces an attaining
alphabet directly. The expression can also be used independently
at any original size.

Number the points, take $S$ to be the first $s$, and $A$ the first
$r$ (empty for pure compression). For each threshold $1\le L\le B$
use the following finite data.

* Choose a symmetric table in $\{0,\ldots,L\}$, with diagonal $L$,
  zero on distinct pairs of $S$, and positive elsewhere.
  For each $y\in H$ the entries against $S$ may be taken constant
  except for at most $m$ larger entries. Indeed an earliest image
  containing $y$ excludes at most $m$ points of $S$. If its first
  appearance is at or after $L$, the whole row against $S$ is $L$.
* When $A$ is nonempty, choose an ordered affinely independent
  list of binary rows of weight $s$ containing $A$, starting with
  $\chi_S$. Give them nondecreasing birth times in $[0,L-1]$, with
  just the first at zero. Let $V_i$ be the affine hull over
  $\mathbb F_2$ of the rows born by $i$. At most $q$ rows are
  needed, since the $r$ fixed coordinates and the total parity
  impose $r+1$ independent affine equations. The dimension can be
  required to grow strictly at each step. Indeed a plateau of actual
  affine hulls implies invariance, whereas a reset to a point outside
  $A$ yields zero at all protected coordinates, in either parity.
* Form the set $D$ of **all** maps $f:Q\to Q$ satisfying (FA3)
  and, for each row $v$ of birth $i<L-1$, $vM_f\in V_{i+1}$.
  Omit the row test for pure compression. Here $M_f$ has one unit
  entry per row and multiplication uses parity. Test the directed
  graph of $D$ for strong connectivity, its pair graph for paths
  from every distinct pair to the diagonal, and, for the reachable
  convention, its subset graph for a path from $Q$ to $S$.
  These are ordinary Boolean transitive closures. Subset paths can
  be restricted to cardinality at least $s$.

Let $I_L$ be the maximum of the zero-one conjunction of these graph
tests over the data above (empty maximum zero). The requested value is
$$
                            \sum_{L=1}^B I_L .                 \tag{FA5}
$$
For necessity choose actual capped pair times and extend an affine
basis with actual short images at every depth. All original letters
belong to $D$. The three path conditions persist upon adding letters.
For sufficiency take $D$ itself as the alphabet. By (FA3) every word
shorter than $L$ is injective on $S$. The affine condition gives
$V_i M_f\subseteq V_{i+1}$, so every trajectory row through depth
$L-1$ has ones on $A$. Injectivity identifies these parities with
actual set membership. Thus the feasible thresholds form the initial
integer interval through the optimum, proving (FA5). Choosing the
largest feasible threshold gives a matching construction. A fixed
alphabet size at the original parameters can be handled by testing
the path conditions on a subset of $D$ of that size, allowing repeats.
The size changes in (FA1) use free choice of the alphabet.

For the complexity claim, all sizes after (FA1) are $O(m^2)$.
The table needs $O(m^2\log(m+1))$ bits by the exceptional-position
bound. Each basis row needs $m$ omitted positions and one time,
giving $O(m^3\log(m+1))$ bits in total. Constructing $D$ takes
at most $n^n$ map tests, and the largest graph has at most $2^n$
vertices. On the tail use just the table. This proves the claimed
bounds including the cost of ordinary graph operations.

**Symmetry.** Choose a lexicographically least row-major matrix
$p[H,S]$ under reordering $H$ and reordering columns within each
of $A,S\setminus A$ (distinguish the designated point in the general
tail below). Its rows and each block of columns must be sorted
lexicographically. In the first row distinguishing two adjacent
columns of a block, the left entry must be smaller. The other pair
entries move with the same permutation. After fixing the table, use
adjacent transpositions within each group that preserve the entire
table. Following Strugacz's membership-cell principle, retain such a
swap while the two points agree on all previous basis rows. At their
first split put the occupied point first. Indeed take a least list
of supports in lexicographic order within each birth batch, minimizing
the concatenated list also over these table symmetries. A reversed
first split would admit a swap decreasing the list while preserving
all preceding rows. Sorting the batch again can only decrease it
further. Both rules retain at least one representative per orbit.
