---
id: L-ROOTED-EXTENSION
status: proved
statement: "Let a synchronizing n-state DFA contain rooted B of minimum rank m≥2. If C is the intersection of the B-minimum images and s=n−|C|, assume C≠∅. A B-word w reaches rank m within (n−m)s letters. Suppose on I=Qw every centered real row z supported on I of norm ≤n has ‖zR‖≤n⁻² for some convex combination R of B-words through length T. Every nonempty proper S⊂I then has |I∩v⁻¹S|>|S| within |v|≤2n−2+3|w|+T, and rt≤|w|+(m−1)(2n−2+3|w|+T)."
requires: [D-DELETION-KERNELS, L-ROOTED-CLIQUES]
---

# Returning to a minimum clique for a strict extension

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md)
and [L-ROOTED-CLIQUES](lem-rooted-cliques.md)

## Reaching minimum rank

Track any one minimum image $J$ along a $B$-word $u$, initially
empty. Every $Ju$ is a minimum image and contains $C$. If $Qu$
has more than $m$ points, choose $x\in Qu\setminus Ju$. Some
$B$-word takes $x$ into $C$ since $C$ lies in the unique sink.
A shortest such word $a$ costs at most $s$, since all vertices
before first entry are distinct and outside $C$. Now $xa\in Jua$,
so the rank has dropped. At most $n-m$ repetitions give $w$.
For $m=n$ take the empty word.

## Producing a nonzero change on the clique

Use $[I]$ for the indicator row of $I=Qw$. For $S\subset I$
with $0<t=|S|<m$ there is a full-alphabet word $f$ of length
at most $n-1$ with $|I\cap(fw)^{-1}S|\ne t$. Indeed, take the column
$M_w\mathbf1_S-(t/m)\mathbf1$. A reset takes it to a nonzero constant,
so some translate has nonzero evaluation against $[I]$. The span of
all translates is generated through length $n-1$ by the increasing
span argument.

Thus $z=[I]M_{fw}-[I]$ is a centered integer row supported on $I$
with $z\mathbf1_S\ne0$ and $\|z\|^2\le m^2-m\le n^2$. Apply the
assumed contraction to $z$. Each term $u$ of $R$ followed by $w$
gives a permutation on $I$. We test the norm bound **before**
that return, since the operator $M_w$ on arbitrary rows can
increase the norm.

## Extracting a word

The transformations $(aw)|_I$ for $a\in B^*$ form a group of
permutations of $I$ by rooted cliques. Choose a basis of the
columns $M_a M_w\mathbf1_S$ on **all** $Q$, with $|a|\le n-1$
by taking successive spans under $B$. For every $B$-word $u$,
at least one basis column has nonzero evaluation against
$zM_{uw}$ because the inverse of $(uw)|_I$ occurs in the
group. The evaluations are integers. If no positive evaluation
occurred through $|u|\le T$, the sum over the basis would be at
most $-1$ for every such $u$. Averaging would give the same
bound for $zRM_w$.

Yet $zR$ has norm at most $n^{-2}$. Each column
$M_w M_a M_w\mathbf1_S$ is an indicator column with norm at
most $\sqrt n$. Thus the absolute value of the sum evaluated
against $zR$ is at most $n^{-2}n^{3/2}<1$. The estimate is made
before the last two returns.

Some $z M_{uwaw}\mathbf1_S$ is therefore positive. Since $uwaw$
permutes $I$, the word $v=fwuwaw$ gives the strict extension on
$I$ with the stated length. Start with a singleton in $I$ and
prepend such extensions, keeping the preimage points in $I$ at
each step. After at most $m-1$ steps the assembled word resets
$I$. Prepend $w$ to reset $Q$.
