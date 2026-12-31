---
id: C-PERMUTATION-CUTS
status: computer-assisted
statement: "For n=2,3,4, any transitive permutation alphabet of size one or two and any map f with |f⁻¹S|<|S|, some permutation word g of length at most 5,32,19 respectively satisfies |(fg)⁻¹S|>|S|. The four-layer family at m=3,4,5,6 has direct subset distances 9,14,21,30."
requires: [D-ACTIONS, E-DELETION-FOUR-LAYERS]
---

# Finite controls for displacement and cuts

[Map](main-deletion.md) · Uses [D-ACTIONS](def-actions.md)
and [E-DELETION-FOUR-LAYERS](ex-deletion-four-layers.md)

Run the [Python program](../scripts/direct_attack/check_permutation_cuts.py)
with assertions enabled from the repository root.

~~~sh
python run.py script scripts/direct_attack/check_permutation_cuts.py
~~~

The checks below use integer arithmetic. They accompany the
[extension proof](lem-permutation-extension.md) and
[cut argument](lem-permutation-cuts.md). Neither analytic result
uses these computations.

## Sign and norm tests

| $n$ | transitive actions | nonconstant ternary row tests | negative tests | maximum contraction depth |
|---:|---:|---:|---:|---:|
| 2 | 2 | 12 | 4 | 1 |
| 3 | 14 | 336 | 294 | 5 |
| 4 | 216 | 16848 | 38448 | 2 |

Generate every permutation of the labelled states. Take unordered
pairs with repetition, interpreting a repeat as a one-letter set.
Keep precisely the transitive choices by state reachability.
Enumerate the generated group by breadth-first search in the given
letters, saving positive representatives. On all nonconstant rows
over $0,1,2$, check the [displacement bound](lem-permutation-displacement.md)
at $L=2n$ by direct maximization, centering through the variance
formula and squaring to compare radicals.

Independently take every nonzero integer row $z$ with sum zero and
entries at least $-1$. These are exactly the nontrivial letter
defects, since the entries plus one are arbitrary nonnegative
fibre sizes summing to $n$. Test every nonempty proper subset $T$
with $z\mathbf1_T<0$. Each action, row and subset is counted once.
The contraction uses a maximizing permutation through length $2n$.
Track numerators over powers of two until the norm is at most
$n^{-2}$. The program checks the squared norm identity at each
step. A guard of 128 steps was never reached.

To recover a positive word, sum a basis of translates of
$\mathbf1_T$ selected in breadth-first order. Process the
contractions backwards. At each binary choice keep the larger
evaluation on the stored preceding row. This leaves a nonnegative
integer sum. Test the chosen prefix with each basis suffix by
applying the original letters after a map realizing the given fibre
sizes. Check that the changes sum to the predicted value and at least
one is strictly positive. This checks the order of composition and
the length charges.

## Crossings

Check the two-copy formula (2) on every nonempty proper cut $S$,
every outer permutation $w$ and every intervening permutation
preserving $S$. The numbers of triples at orders $2,3,4,5$ are
$4,72,1728,57600$, respectively. Indeed for each size of the cut
the product of the number of cuts and the stabilizer order is $n!$.
Each test compares the loss formula to the literal product $wuw$.
For adjacent swaps the interval exchange on $8h$ states attains
$h^2$ for each $1\le h\le40$. The program checks the crossings,
length and final sum of occupied positions.

## Four layers

| columns $m$ | states | first singleton depth | sets at strictly smaller depths |
|---:|---:|---:|---:|
| 3 | 12 | 9 | 172 |
| 4 | 16 | 14 | 2924 |
| 5 | 20 | 21 | 77294 |
| 6 | 24 | 30 | 2275675 |

A forward breadth-first search starts with the full state set.
Each step takes all four literal images using a bit mask per set
and a lookup on each four-bit portion. Already visited subsets are
discarded. This gives the exact shortest depth. At 12 and 16 states
the repository's forward solver also verifies the result. Its
certificate format is limited to 16 states. The explicit reset,
transitivity, defect, component bound and failure of each deletion
are tested separately at all four orders.
