---
id: T-BINARY-ALPHABET
status: proved
statement: "Let B be translations by a basis of the binary vector space on n=2^d points, d≥1. If A is inclusion-minimal among sets of additional maps making B∪A synchronizing, then |A|≤n−⌈√n⌉+d. If A contains a nonaffine map then also |A|≤n−d. In particular, if B∪A itself is minimal synchronizing, then |B∪A|≤min(n,n−⌈√n⌉+2d)."
requires: [D-DELETION-KERNELS, L-TRANSLATION-PERIODS]
---

# Closing the binary translation case

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md)
and [L-TRANSLATION-PERIODS](lem-translation-periods.md)

## A gap for arbitrary additions

For $C\subseteq A$ of size $c$
write $r$ for the minimum rank with $B\cup C$, $t=n/r$, $K$ for the
nonzero mergeable differences and $s$ for the sum of component sizes
minus one per component on unmergeable differences.
Let $P(C)$ be the common period subgroup in the period lemma. Thus $P(A)=0$,
since a nonzero period would survive every word. If $r>4s$,
the minimum images are all cosets of $P(C)$, of size $r$.

Starting from the empty set, add letters reducing $P(C)$ strictly
until it vanishes. This takes at most $d$ steps. At the first step
with $r\le4s$, the period lemma gives

$$
 n-1-|A|+c\ge t-1+s\ge t+n/(4t)-1\ge\sqrt n-1 .
$$

If there is no such step, at the end $r=1$ by the period lemma and
the same left side is at least $t-1=n-1$. This proves the first
bound, even when the translations are dispensable.

## Starting with a nonaffine map

If every additional map is affine, erasing all translations in any
reset preserves its zero linear part. The remaining product is still
a reset. Thus minimality of the entire alphabet forces a nonaffine
additional map. We prove the second bound with just this condition
and minimality of the additions. For $d=1$ every map is affine.

Suppose $d\ge2$ and $|A|\ge n+1-d$. We now have

$$
 t-1+s\le |K|+s\le c+d-2.                              \tag{1}
$$

Choose one nonaffine $a\in A$ and start with $C=\{a\}$.
For any map whose displacement $a(x)+x$ is constant on the cosets
of a subgroup of index at most two, this displacement is affine.
Thus $P(\{a\})$ has index at least four, even if $a$ is a permutation.

If $a$ is a permutation, every difference outside $P(\{a\})$
changes under $a$ at some input and returns by a power of $a$.
Thus at least $3n/4$ differences are in nonsingleton components.
This gives $s\ge3n/8>d-1$ for all $d\ge2$, contradicting (1).
So $a$ is singular and $t\ge2$ at the first step.

## Reducing the period subgroup

First assume $d\ge6$. While the current period group is nonzero,
choose one further letter strictly decreasing it. This is possible
since $P(A)=0$. The first letter already costs two dimensions, so
at most $d-1$ letters are needed in total.

Along this sequence there must be a first prefix with $r\le4s$.
Otherwise at the end $r=|P(C)|=1$, contradicting
$t\le c+d-1\le2d-2<n$. At that first prefix put $t=2^j$.
For $c=1$ we have $j\ge1$ by the preceding paragraph.
For $c\ge2$ the previous period group had index at least $2^c$
and order equal to the previous minimum rank. The rank cannot increase,
so again $j\ge c$. Hence

$$
 2^{d-j-2}=r/4\le s\le c+d-1-t\le d+j-1-2^j.           \tag{2}
$$

For $j=1,2$ the strict reverse holds at $d=6$ and persists as $d$
increases. For $j\ge3$ use $2^j\ge2j+2$. The right side is at most
$d-j-3$, strictly smaller than $2^{d-j-2}$. This proves the bound
in all these dimensions.

## Small dimensions

For $2\le d\le5$ we have $2\le t\le d$ at the first step.
If $t=2$, (1) gives
$|K|+s\le d-1\le1+2^{d-3}=1+r/4$.
The half-rank assertion of the period lemma makes $a$ affine,
a contradiction.

The only other possible value is $t=4$ at $d=4,5$. Here
$r=2^{d-2}>4(d-4)\ge4s$. The minimum images are the cosets of
$H=P(\{a\})$, each of size $r$. Some other letter $b$ fails to map
some coset bijectively onto a coset. Otherwise every pair inside
one coset would remain distinct forever. Add this letter. At $c=2$,
the new value of $t$ is at least four and at most $d+1\le6$,
so the rank stays $r$. The offending coset $I$ must therefore map
bijectively onto a minimum image $J$ meeting at least two cosets.

Choose a point in a smallest nonempty intersection of $J$ with a
coset. Its differences to the other cosets give at least $r/2$
distinct elements outside $H$. Each belongs to a component containing
a difference in $H$, by invertibility between minimum images in the
period lemma. Thus each is counted within the sum $s$, since in
each such component one may leave an element of $H$ uncounted.
But $s\le d-3<2^{d-3}=r/2$, a contradiction.

This covers the regular case of the bound for
[transitive permutation letters](thm-transitive-alphabet.md).
The [finite controls](calc-translation-alphabets.md) count singular
additions at two small dimensions with no condition on the necessity
of the translations.
