---
id: C-TRANSLATION-ALPHABETS
status: computer-assisted
statement: "With all translations of the binary vector space on n=4 or 8 points always present, the largest inclusion-minimal set of additional singular transformations needed for synchronization has size 2 or 4 respectively."
requires: [D-DELETION-KERNELS, T-TRANSLATION-DIRECTIONS]
---

# Additional singular transformations through dimension three

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md) and
[T-TRANSLATION-DIRECTIONS](thm-translation-directions.md)

Fix all binary translations. Minimality here tests deletion of each
additional map, with the translations still present. This enlarges
the domain of the [binary theorem](thm-binary-alphabet.md). In
particular, at order eight, a minimal alphabet whose permutation
letters are exactly the three basis translations has at most seven
letters. The [analytic transitive bound](thm-transitive-alphabet.md)
covers every dimension without using this search.

## Reproduction

Run the [C++17 program](../scripts/direct_attack/count_translation_alphabets.cpp)
from the root with assertions enabled.

~~~sh
python run.py script scripts/direct_attack/count_translation_alphabets.cpp
~~~

The expected output gives the following counts.

~~~text
n=4 normalized=64 eligible=18 signatures=9 k2=24 k3=0 strict=47 half=6 boundary=0
n=8 normalized=2097152 eligible=9240 signatures=511 k4=6720 k5=0 k6=0 k7=0 strict=1978237 half=112 boundary=84
~~~

The columns $k_i$ count sets of **signatures**, with no multiplicities
for maps giving the same signature. Only $i\ge n/2$ is counted. The
positive entries certify attainment. For instance at order eight use
binary integer labels $0,\dots,7$ with bitwise exclusive or as addition.
The four output rows

~~~text
01161667
07434567
07343407
04734037
~~~

synchronize together with the translations. Deleting one row at a
time leaves unmergeable nonzero differences
$\{1,2,3,4,7\}$, $\{7\}$, $\{1,2,4,7\}$, $\{1,7\}$, respectively.
The [direct control](../scripts/direct_attack/check_deletion_kernels.py)
uses the original pair digraph and the three basis translations to
check these four sets and synchronization.

## Coverage

For each map $a$ record the family $F_a$ of all nonempty subsets
$U$ of the $n-1$ nonzero differences closed under every $a$-arc in
the direction theorem. A transition to $0$ violates closure. The
signature is a mask on at most $127$ possible sets $U$. Adding a
constant to all outputs leaves all differences unchanged. Fix
$a(0)=0$ and enumerate all $n^{n-1}$ maps in that normalization.
An injective row is excluded. The program first computes the
differences reaching zero under $a$ alone. A closed $U$ cannot
contain any of them, so it suffices to test all nonempty subsets
of the remainder.

A set of maps synchronizes with the translations exactly when its
signatures have empty intersection. A common closed set prevents
a merger, and in the other direction the unmergeable differences
would give such a set. Identical signatures cannot be separately
necessary. Every counted signature has an actual map, so arbitrary
representatives realize the same test for every subfamily.

At a minimal synchronizing leaf each deletion has a private witness
$U$ common to the other signatures and absent from its own. These
witnesses are distinct. For size at least $g=n/2$, each signature must
therefore contain at least $g-1$ witnesses. This gives the eligible
column before deduplication. Try the signatures in increasing mask
order. Keep the common intersection and the possible private witnesses
for each chosen signature. Intersect the old lists with each new
signature and start its witness list with what it removes from the
common intersection. An empty private list rules out all extensions.
After choosing $k$ signatures at least $g-k$ distinct witnesses for
future signatures must survive in the common intersection. Stop at
synchronization or at $n-1$ choices by the direction bound. These
reductions cover every size relevant to the claimed maxima.

## Single-map controls for the period lemma

Before filtering for singularity or number of witnesses, the program
also checks the [period lemma](lem-translation-periods.md) on every
normalized map with all translations available. It uses transitive
closure of the difference digraph to recompute the mergeable set
$K$ and the component sum $s$. The rank divides $n$ and is the
clique number. Thus for a nonempty proper set of unmergeable
differences the rank is four if a triangle exists and two otherwise.
A triangle through the origin is detected by $u,v,u+v$ all
unmergeable for some distinct nonzero $u,v$.

The column `strict` counts $r>4s$, checking the period group has
order $r$. The column `half` counts $r=n/2$ with
$|K|+s\le1+r/4$, testing additivity on every pair. Output
normalization makes this equivalent to affinity. The column
`boundary` counts the latter tests with $r=4s$, including
84 normalized examples at order eight.
