---
id: T-SYMMETRIC-COMPLETION
status: proved
statement: "Adding all adjacent transpositions to a synchronizing DFA with a rank n−1 letter gives simple complete reachability and preserves saturated shortest resets when rt=n−1 and all coranks are ≤1."
requires: [T-SATURATION-TRANSFER]
---

# Charged complete-reachability and simplicity completion

[Route](main-history.md) · Uses [T-SATURATION-TRANSFER](thm-saturation-transfer.md)

<a id="direct-attack-optimal-saturation-transfer--charged-complete-reachability-and-simplicity-completion"></a>

Adjoin the ORIGINAL adjacent transpositions (i,i+1), i=0,...,n-2,
to any such corank-one input. They generate all permutations. The
augmented DFA is SC and simple: any identified pair in a congruence
can be carried to every other pair by a generated permutation, forcing
the universal relation. These permutation words need not be short
reset phases; they cannot appear in ANY minimum reset here.

It is also COMPLETELY REACHABLE. Fix an original rank-(n-1) letter f
and its only collision pair. Given a current k-set with k>=2, an
actual permutation word puts two selected states on that pair; f then
reduces cardinality by exactly one. Iterate and finally permute the
result to the desired nonempty target. If B=n(n-1)/2, any permutation
can be written in at most B ORIGINAL adjacent swaps by sorting. Thus
a concrete target T of size k<n has a membership word of length at
most (n-k)(B+1)+B; Q has the empty word. All conjugations/transport are
charged. No generated permutation is silently declared cost one.

Complete reachability here requires the available rank-(n-1) singular
letter. The general corank-c augmentation theorem above does not claim
complete reachability when all singular ranks are smaller.

<a id="direct-attack-optimal-saturation-transfer--all-optimal-histories-can-be-small-two-finite-exact-inputs"></a>
## All optimal histories can be small: two finite exact inputs

The fixed original rank-(n-1) rows are retained in
`data/optimal_saturation_inputs.json`. They were found by an ignored
heuristic search; the registered generator reconstructs the exact fixed
certificates, not that search stream or an exhaustive alphabet cover.
No extrapolation to d>=5 is made.

For d=3/4, n=2^d-1, let B_i=[2^i-1,2^(i+1)-2], of size 2^i,
and S_k be the union of B_i whose bits in k are one. Exact inverse
growth and independent forward drop DAGs find that ALL globally shortest
words have the SAME proper endpoint list

    S_2,S_3,...,S_(n-1),

with possible singleton roots as follows:

| n | Original singular rows | rt=P | ALL shortest labeled words | Optimal endpoint chains | Proper stages | Normalized proper rank |
|---:|---:|---:|---:|---:|---:|---:|
| 7 | 6 | 6 | 3 | 3 | 5 | 2 |
| 15 | 14 | 14 | 8 | 1 | 13 | 3 |

At n7 the roots are masks 1,4,8; full letter-level inverse ranks are
3,4,4. At n15 the sole root is mask1; all eight words have full inverse
rank four. Thus counting every intermediate letter or changing the
shortest word cannot produce a large dimension in THESE exact inputs.
There is no suboptimal-history caveat: every word has rt=n-1.

By the general augmentation theorem, adding 6/14 adjacent swaps makes
the inputs SC, simple and completely reachable while preserving EVERY
minimum reset word AND EVERY optimal actual-image policy endpoint chain.
They use 12/28 original labeled letters. The n15 example therefore forces
any proposed universal positive-fraction proper-dimension guarantee to
have coefficient at most 3/13, even in this completed class. It does
NOT refute every positive coefficient. A logarithmic ALL-PARAMETER
optimized-history family remains OPEN. These cheap saturated histories
also do not refute a tradeoff involving expensive phases.

The exact rank is transparent: all proper indicators are block-constant.
They span every block indicator, since chi_(B0)=chi_(S3)-chi_(S2)
and chi_(Bi)=chi_(S_(2^i)) for i>=1. Raw rank with Q is d and centered
rank is d-1. On representative coordinates of B1,...,B_(d-1), the
centered block vectors have determinant n^(d-2), namely 7/225. Including
a singleton from a nonsingleton block adds exactly one raw dimension.

<a id="direct-attack-optimal-saturation-transfer--independent-verification"></a>
## Independent verification

`optimal_saturation_history.py` uses ALL-SUBSET inverse +1 growth DAGs
and rational Gaussian ranks, retaining every optimal vertex and every
shortest labeled original word. `check_optimal_saturation_history.py`
imports no generator or native solver; it uses ALL-SUBSET FORWARD -1
drop DAGs, literal original-state runs, full inverse reconstruction,
block-cell bounds and integer Leibniz minors. It compares ALL optimum
vertices, roots, labels and histories, not selected traces.

There are 919000 original-label/subset rank controls. Ordinary full-Q
forward closure after augmentation independently reaches all 127/32767
nonempty subsets (32894 vertices total). All eleven shortest base words
are literally checked, paying 130 original letters. Six corruptions
are rejected. The checker verifies the d3/d4 finite claims; the general
transfer and slack statements are paper proofs, not computational
universal proofs or a formal kernel.

 No full106
rerun. General Cerny, compatible-policy square, positive-fraction
optimized dimension and expensive-phase compatibility remain OPEN.

## Verification sources

- [optimal_saturation_history.py](../scripts/direct_attack/optimal_saturation_history.py)
- [check_optimal_saturation_history.py](../scripts/direct_attack/check_optimal_saturation_history.py)
