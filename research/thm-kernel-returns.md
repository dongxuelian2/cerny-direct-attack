---
id: T-KERNEL-RETURNS
status: proved
statement: "In any n-state DFA take w of rank m, I=Qw and the alphabet C on I of (vw)|_I for |v|≤n−m+1. Every C-invariant real row or column space is invariant under all (vw)|_I. The minimum rank is unchanged, the minimum-image span is W(Σ)M_w and the minimum-kernel class-difference span is D(Σ) restricted to I. Stability and all maximum cliques are exactly those of the original DFA on I. The length bound on v is sharp."
requires: [D-DELETION-KERNELS, L-DELETION-GRAPHS, L-KERNEL-INTERSECTION, L-ROOTED-CLIQUES]
---

# Short returns preserve minimum rank and the maximum cliques

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md),
[L-DELETION-GRAPHS](lem-deletion-graphs.md),
[L-KERNEL-INTERSECTION](lem-kernel-intersection.md) and
[the spaces in L-ROOTED-CLIQUES](lem-rooted-cliques.md)

Allow $v$ to be empty, and likewise $w$. No connectivity, idempotence
or synchronization is required. Use right actions and put $d=n-m$.
We count lengths of representatives, so an action of $C$ costs at
most $d+1+|w|$ original letters.

[Berlinkov and Szykuła, Theorem 2](https://arxiv.org/pdf/1412.8363)
use an induced automaton with returns $vw$ under a spanning hypothesis
on distributions. The repository's [image compression lemma](lem-image-compression.md)
uses the dimension $d$ for a first strict rank decrease. Here we
compare the entire lattices of invariant subspaces of the short
and unrestricted returns. In particular the comparison applies
to each nonsynchronizing deletion retaining the letters of $w$.

## The two invariant subspace lattices

Extend rows on $I$ by zero. For a $C$-invariant row space $U$ put

$$
 V_j=\sum_{|v|\le j} U M_v\ \subseteq\mathbb R^Q .
$$

For $0\le j\le d+1$, we have $V_jM_w\subseteq U$. The map
$M_w$ on rows has nullity $d$, so $\dim V_j\le\dim U+d$.
Starting with $V_0=U$, some two consecutive spaces through $d+1$
coincide. At that step the space is invariant under every original
letter. Thus $U M_v M_w\subseteq U$ for **every** $v$.

The reverse inclusion of invariant space lattices is immediate
from inclusion of alphabets. For columns take annihilators in
$\mathbb R^I$ and use the row result. This proves both assertions.

## Minimum rank and minimum images

Let $s$ be the minimum rank on $I$ under $C$, and $r$ the original
minimum rank. Clearly $s\ge r$ since prefixing $w$ realizes the
full domain $I$. The minimum-image span $W(C)$ is invariant under
$C$, and every row in it has equal sums over all classes of any
one minimum kernel of $C$. Indeed all minimum images are
transversals.

Take a minimum image $J$ of $C$. For every original word $v$,

$$
 \mathbf1_J M_v M_w\in W(C).
$$

Its entries are nonnegative integers summing to $s$, so its sum
on each of the $s$ classes is exactly one. Hence $|Jvw|=s$.
Taking $v$ of rank $r$ proves $s=r$, and $Jvw=Qvw$ in that case.
This gives $W(\Sigma)M_w\subseteq W(C)$. Every minimum image of
$C$ is an original minimum image ending in $w$, by prefixing $w$
even for an empty product. Removing the final $w$ from its word
need not leave minimum rank. To obtain a minimum predecessor, start
the same word on any original minimum image. The final image is
unchanged since its size cannot fall below $r$. Just before the
last $w$ its size is $r$ as well. This proves the reverse inclusion.

## Kernel classes and cliques

Take any product over $C$ of minimum rank and realize it by a word
$u$ on $Q$, allowing the empty word. Then $Iu=Qwu$ is an original
minimum image. Append any original minimum word to $u$. It acts
injectively on $Iu$, so the kernel on $I$ stays unchanged while
the whole word has rank $r$ on $Q$. Thus every minimum partition
of $C$ comes by restriction, giving $D(C)\subseteq D(\Sigma)|_I$.

Conversely let $v$ be an original minimum word, and take any one
minimum kernel of $C$. Pull it back on $I$ by $vw$. Its $r$ classes
all occur, since $Jvw$ is a transversal by the row test. The
resulting partition is exactly the kernel of $v$ on $I$ since
$|Iv|=|Ivw|=r$. Pullback by a short return preserves $D(C)$ since
prefixing a minimum word of $C$ leaves its rank unchanged. Hence
the unrestricted return also preserves $D(C)$ by the column
argument. Its pulled-back differences therefore give the reverse
inclusion.

Two points agree on the entire difference space exactly when they
lie in the same class of every minimum kernel. This is stability.
An $r$-subset is a maximum clique exactly when its row annihilates
the difference space. Indeed this says it meets every minimum
kernel in a transversal. The two characterizations give the claims
on $I$. For $r=2$ this also preserves every edge. In general
the [extra edges example](fail-kernel-returns.md) shows why maximum
cliques are the right qualification.

## Sharpness and deletion ranks

Take $m\ge2$, $d\ge0$, $m$ points including $0,1$, and $d$ more
points $x_1,\ldots,x_d$. Take a retraction $w$ sending all extra
points to $0$ and a letter moving one step along

$$
 0\longrightarrow x_1\longrightarrow\cdots\longrightarrow x_d
 \longrightarrow 1
$$

and fixing all other points. For $d=0$ use $0\to1$. Every return
with $|v|\le d$ is the identity on $I$. At $d+1$ the first point
can reach $1$, giving minimum rank $m-1$. At $m=2$ this already
tests synchronization.

In a minimal alphabet, for every $a$ absent from $w$, omit **all**
returns whose prefix $v$ uses $a$. The remaining alphabet on $I$
has minimum rank exactly $r_a$ and the corresponding maximum
cliques and stability. Label the returns by words in this test
so that two representatives of the same transformation may have
different supports. The [distance application](thm-transitive-returns.md)
uses the synchronizing case to control gaps between merger costs.
