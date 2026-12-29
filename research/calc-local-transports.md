---
id: C-LOCAL-TRANSPORTS
status: computer-assisted
statement: "For the five-sign actions with 4, 6 and 8 columns and the synthetic arrays specified here, all 61794 local transports over every starting label and size pass the path and integrated disagreement tests. The weighted gap inequality passes 592704 three-level assignments and the interval count passes all 26333 positive compositions of 17 into at most eight parts. The growth test passes all 579811 nondecreasing integer sequences of length 2+⌊log₂ n⌋ with values in [1,n] for 2≤n≤20."
requires: [D-ACTIONS, L-LOCAL-TRANSPORTS, L-LOCAL-BANDS, L-SCALED-BANDS, L-LOCAL-RATE]
---

# Finite tests of local transports

[Map](main-deletion.md) · Uses [D-ACTIONS](def-actions.md),
[L-LOCAL-TRANSPORTS](lem-local-transports.md),
[L-LOCAL-BANDS](lem-local-bands.md),
[L-SCALED-BANDS](lem-scaled-bands.md) and
[L-LOCAL-RATE](lem-local-rate.md)

Run the [Python control](../scripts/direct_attack/check_local_transports.py)
from the repository root with assertions enabled.

~~~text
python run.py script scripts/direct_attack/check_local_transports.py
~~~

## Cycles of different lengths

Number the $n=5m$ labels $(i,j)$ by $5i+j$ with $0\le i<m$,
$0\le j<5$. Use three permutations in the listed order.

1. Exchange signs zero and one in column one only.
2. Cycle all five signs in column zero only.
3. Advance the column by one modulo $m$, cycling signs $0,1,2$
   at the wrap and preserving signs $3,4$.

For $m=4,6,8$ use the symmetric array
$$
 \mu((i,j),(k,t))=128n\min(|i-k|,m-|i-k|)+((j+t)\bmod 2).
$$
This tests the array hypothesis directly. It makes no assumption
that the entries are actual merging lengths. The selected levels
are the multiples of $128n$ from zero to $64nm$. These choices
give both inner multiplicities $5,10$.

For each $1\le L\le n$ and input $u$ repeatedly adjoin the first
eligible cycle, ordered by letter and then least element. Find
short paths within the growing union by directed breadth-first
search. Test the factorization, both endpoints and both length
bounds. For the last factor check the pointwise estimate on
$y(x)=(x^2+3x+7)\bmod17$, using just the displacement rates of
individual powers through $n$. This smaller maximum already
suffices in the doubling proof.

Check both transport inequalities at each point. Compute the lengths
of the two disagreement sets by intersecting intervals with integer
endpoints. Check equality of the two lengths after summing over
points, their joint upper bound, and (2) of the local bands lemma
using rational arithmetic. Expected counts follow. The last column
sums unnormalized lengths in one orientation over all tests.

| columns | transports | $P\ne N$ | scales with unequal target counts | length |
|---:|---:|---:|---:|---:|
| 4 | 4864 | 2803 | 7 | 11095 |
| 6 | 16758 | 10231 | 9 | 60670 |
| 8 | 40172 | 25129 | 11 | 198936 |

## Two independent counting checks

For a single gap of three levels take every $m_i\in\{1,2,3\}$.
At each of the $m_i$ possible occurrences independently discard it
or use $l_u\in\{1,2,4\}$. Check the weighted Cauchy–Schwarz step
by clearing the denominators. Of $(4+16+64)^3=592704$ cases,
592663 give strict inequality.

Finally use every ordered composition of 17 into one through eight
positive counts. Check that every interval is within the stated
distance of a peak, and that the count of peaks is bounded by
five times the sum of the local fractions. There are 26333 cases.
The [uniform estimate](thm-local-returns.md) uses analytic proofs
throughout.

## Scales depending on multiplicities

For $2\le n\le20$ and $J=1+\lfloor\log_2 n\rfloor$ enumerate
every nondecreasing sequence of $J+1$ integers in $[1,n]$.
Test the first index $j$ from zero with next entry at most
twice the current one. The program checks the lower growth
bound and disjointness of the enlarged intervals at the
chosen radius in all 579811 cases. Three reach $j=J-1$.

The final control uses a symmetric circulant array of order
$n=2^{17}+1$, storing only its first row in units of $n$.
Translation by one acts transitively and preserves the array.
There are $1024J$ initial levels spaced by $64n$. Use one
positive cyclic distance at each unselected level. At selected
level $i$ starting at zero take $a_i=2^{i\bmod 5}$ positive
distances at that level, also $3a_i$ at offset $12n$ if
$i\bmod 3\ne0$ and $9a_i$ at offset $20n$ if $i\bmod 3=2$.
Use increasing levels with the offsets immediately after them.
Complete the positive half with zeros, reflect it and use
zero on the diagonal.

The 1024 selected levels require radii $5,13,21$ in units of
$n$. For $S=1,2,4$ and each $S\le s<2S$ test a consecutive
set of $s$ labels and one with step $\lfloor n/s\rfloor$,
both starting at zero. Form the union of the near targets by
shifting the actual lists in the first row. Fourteen level
occurrences exceed the multiplicity cutoff. The other 14322
pass the near weight test, using ten different target scales.
This test isolates the near count. The five-sign controls
above exercise nonzero threshold disagreement.
