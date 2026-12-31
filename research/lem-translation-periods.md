---
id: L-TRANSLATION-PERIODS
status: proved
statement: "On a binary vector space V of order n=2^d with basis translations B and any further maps C, let r=r(B∪C), t=n/r, K the nonzero mergeable differences, and s the sum of |D|−1 over strong components D on unmergeable differences. If r>4s, the common periods h satisfying a(x+h)=a(x)+h for all a∈C and x∈V form a subgroup of size r and the minimum images are its cosets. If C={a}, r=n/2 and |K|+s≤1+r/4, then a is affine. For C⊆A with A minimal among additions making B∪A synchronizing, t−1+s≤|K|+s≤|C|+n−1−|A|."
requires: [D-DELETION-KERNELS, L-ROOTED-CLIQUES, T-TRANSLATION-DIRECTIONS]
---

# Few recurrent differences force common translations

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md),
[L-ROOTED-CLIQUES](lem-rooted-cliques.md)
and [T-TRANSLATION-DIRECTIONS](thm-translation-directions.md)

Use functional notation on the binary vector space $V$. The arcs on
differences under $C$ are $h\to a(x+h)+a(x)$ for $a\in C$ and $x\in V$.
The basis translations supply all changes of origin. Subtracting and
adding a vector are the same operation.

## Counting components

The unmergeable differences $U=V\setminus(K\cup\{0\})$ form a forward
closed set. Every additional letter strictly increasing $K$ removes
at least one whole strong component of the old digraph on $U$. More
precisely, throughout an increasing sequence of alphabets starting at
$C$, the new mergeable sets are backward closed under the original
arcs. Suppose $C\subseteq A$ with $A$ minimal among synchronizing
additions. By the direction theorem we can add all $|A\setminus C|$ letters
one at a time with a strict increase at each step. The number of
original components available is $n-1-|K|-s$. Hence

$$
 t-1+s\le |K|+s\le |C|+n-1-|A|.                     \tag{1}
$$

Here $t$ is an integer power of two by rooted nesting from $B$.
The first inequality uses the $t$ points of one minimum kernel class
and holds for arbitrary $C$. The remaining arguments also allow
arbitrary $C$.

Call a difference *movable* if it belongs to a component of size
at least two in $U$. At most $2s$ differences are movable. For a
minimum image $I$ and any word $w$ over $B\cup C$ the bijection
$I\to Iw$ can be inverted on its image by a word. Indeed follow $w$
by a word $v$ with image $I$. Then $wv$ permutes $I$ and a suitable
power is the identity there. Every difference on $I$ and its image
difference under $w$ therefore belong to the same component of $U$.
This also holds between any two minimum images using a word from
one onto the other.

## The period subgroup

Let $P$ consist of all $h$ satisfying $a(x+h)=a(x)+h$ for every
$a\in C$ and every $x$. It is a subgroup and its translations commute
with all the words, including translations. Each minimum image is
a union of its cosets, so $|P|\le r$.

For a fixed word $w$, partition $I$ by the displacement $xw+x$.
If that partition has two or more parts, a point in a smallest part
gives at least $r/2$ distinct differences to the other parts.
They all change under $w$ and are movable. Consequently $r>4s$
forces every word to act by a translation on each minimum image.

Every translate of $I$ is a minimum image. For any $x,y\in I$ and
any $z\in V$, translate the pair to $z,z+x+y$ and use the preceding
conclusion for each $a\in C$. This gives $x+y\in P$. Hence $I$
lies in one coset, $|P|=r$, and the minimum images are all its cosets.

## The boundary at half rank

Suppose $C=\{a\}$, $r=n/2$ and $|K|+s\le 1+r/4$. By (1), $s\le r/4$.
If $a$ acts by a translation on every minimum image, the same
argument gives $|P|=r$. Its displacement is constant on each of two
cosets. A function of one binary coordinate is affine, so $a$ is affine.

Otherwise choose a minimum image $I$ on which the displacement varies.
The count of movable differences forces $s=r/4$, $|K|=1$, and exactly
$r/2$ movable differences. The displacement classes on $I$ each have
size at least $r/2$, by counting the differences from any point to
all the other classes. There are exactly two classes $X,Y$ of size
$r/2$. For every $x\in X$ the set $x+Y$ exhausts the movable differences.

Fix $x_0\in X$. The translations by $X+x_0$ preserve $Y$. Its
translation stabilizer has order at most $|Y|$, since it moves one
point of $Y$ inside $Y$ without repetition. Thus $X+x_0$ is precisely
that subgroup, and $X,Y$ are two of its cosets. Their union $I$
is a coset of a hyperplane $H$ over the binary field. All movable
differences lie in $H$. The restriction of $a$ to $I$ is affine,
since its displacement depends only on which of these two cosets
contains the input.

Both $I$ and its other translate are minimum images. Every difference
inside either coset stays in $H$ under $a$. Indeed a changed difference
stays in its component and all movable differences belong to $H$.
Thus $a$ maps each coset bijectively onto a coset. It is singular
since $r<n$ and $C$ has only this one additional letter. Both cosets
map onto the same one. Each fibre consists of two points differing
by the unique element $g$ of $K$, necessarily outside $H$.
Projection onto $I$ along $g$ is affine and composing it with
$a|_I$ gives $a$. This proves the boundary assertion.

The [binary alphabet theorem](thm-binary-alphabet.md) uses this
boundary only at the small dimensions. The argument also explains
why counting just the differences killed by one letter loses
information about the other letters.
