---
id: C-PERMUTATION-BANDS
status: computer-assisted
statement: "On Z/m × {0,1} take a rotating columns by one, e flipping the bit on column zero, b flipping every bit and c sending (m−1,0) to (0,0) only. For m=17,33,48,70 the permutation state diameter is m and the respective maximum pair merging lengths are 137,529,1130,2417. The inverse of aea has no permutation word through length m at these four orders."
requires: [D-ACTIONS]
---

# Controls for directed transports and unequal radii

[Map](main-deletion.md) · Uses [D-ACTIONS](def-actions.md)

Run the [checker](../scripts/direct_attack/check_permutation_bands.py)
from the root with assertions enabled.

~~~sh
python run.py script scripts/direct_attack/check_permutation_bands.py
~~~

These are independent controls for the [transport](lem-permutation-bands.md)
and [interval](lem-row-intervals.md) arguments. The
[uniform theorem](thm-transitive-subcubic.md) uses only analytic proofs.

## Distinct transports with no short inverse

Number $(i,j)$ by $2i+j$. Use breadth-first search from each state
with permutation letters in the order $e,a,b$. Retain the first
word at each target and compute its permutation on the whole set.
The word taking $(m-1,0)$ to $(1,1)$ in this table is $aea$. The
inverse of its permutation would require exactly $m-2$ rotations
at budget $m$, since its column shift is $-2$. Test the two
remaining positions by inserting zero, one or two stationary flips
at all nondecreasing rotation counts in $[0,m-2]$. An identity
insertion accounts for an unused position. No choice realizes
the inverse.

Find shortest mergers by reverse breadth-first search on unordered
pairs with all four letters. Include the diagonal at distance zero.
For each $u,z$ use the chosen forward permutation $P_{uz}$ and
the inverse $N_{uz}$ of the chosen reverse permutation. Test the
two directed inequalities (1) of the transport lemma on every
$x,u,z$. Compare the sorted rows, compute the inner band maxima
$m_i$ at $t_i=8hi$, and check the outer bands and their disjointness.

| $m=h$ | $D$ | inner maxima | $xP_{uz}\ne xN_{uz}$ | disagreements per orientation |
|---:|---:|---|---:|---:|
| 17 | 137 | 6 | 15360 | 60 |
| 33 | 529 | 10, 6 | 126976 | 248 |
| 48 | 1130 | 10, 10 | 406456 | 368 |
| 70 | 2417 | 10, 10, 10, 10 | 1294992 | 1088 |

The fourth column counts triples. The last sums over triples and
thresholds. Equality of the two disagreement counts and the bound
by $m_i$ are checked separately for every $u,z,i$. In addition,
test (2) and the final reciprocal bounds on the row $y(i,j)=i\bmod7$
for $i>0$, $y(0,j)=3j$. Use the largest squared displacement of
the listed transports as the upper bound in the sum over $b_x$.
The program clears denominators before comparing the distances to
the squared radii.

## Intervals

Check the greedy selection, tail inequality (1) and summed squared
error for all $3^{10}=59049$ choices of five labelled values and
five radii in $\{0,1,2\}$. To test all real $t>0$ it suffices to
check the tails at zero and the breakpoints, since all comparisons
are strict and the tails are constant until the next breakpoint.
Larger controls use values $x^2$ and radii $2^{x\bmod20}$ for
$0\le x<n$. The numbers of selections and maximum absolute errors
are $(829,2304)$ at $n=1024$ and $(7563,15837)$ at $n=8192$.
These choices test nonzero error and varied entry multiplicities.
