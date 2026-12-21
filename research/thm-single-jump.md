---
id: T-SINGLE-JUMP
status: proved
statement: "For strongly connected synchronizing sequences with a nonempty proper F whose distinct inverses through τn² (fixed τ>0) are a nonempty-set antichain and a selector of length O(n), every extracted stable profile has f(t)∈{0,m} at positive regular times and limsup rt/n³≤mc²/2≤2/27."
requires: [P-FIBRE-SEPARATORS, T-STABLE-MIXING, T-FAST-CLOSURE]
---

# A single jump in the density of fast pairs

[Route](main-incidence.md) · Uses [P-FIBRE-SEPARATORS](prop-fibre-separators.md), [T-STABLE-MIXING](thm-stable-mixing.md), [T-FAST-CLOSURE](thm-fast-closure.md)

<a id="global-inverse-jump"></a>

**Theorem IV.** Suppose along a sequence as in [(S5)](thm-compression-profile.md) that for some
fixed $\tau>0$ every $w^{-1}F$, $|w|\le\tau n^2$, is nonempty, the
distinct sets form an antichain and some selector has length $O(n)$.
The proper target $F$ may vary with $n$. If $m>0$, at every positive
continuity point of the stable-image profile one has
$$
                 f(t)\in\{0,m\}.                                   \tag{I5}
$$
Consequently on this sequence
$$
       \limsup R/n^3\le m c^2/2\le 2/27 .                            \tag{I6}
$$
This includes $m=0$ with value zero. The statement about the coefficient
uses limits $c,m$ extracted on the sequence in question.

*Proof.* Write $A=Qz$ for the stable image, reserving $v$ for the
selector. Since $|z|=o(n^2)$ and $b=O(n)$, [Proposition III](prop-fibre-separators.md) gives
$J\ge\gamma n$ for some constant $\gamma>0$. All edges of $G$ on
$A$ merge within $O(n)$ letters.

Suppose that $0<f(t)<m$ at a continuity point. Write $H=H_t$ and
define the normalized row distance
$$
      d_H(x,y)=n^{-1}\sum_{a\in A}|H(x,a)-H(y,a)|.
$$
By [(M1)](thm-stable-mixing.md) and the $o(n)$ missing points of a short return $g=uz$,
$|u|\le n-1$, we have $d_H(xg,yg)=d_H(x,y)+o(1)$ uniformly in
$x,y,g$. Also
$$
             \max_{xy\in G}d_H(x,y)=o(1).                           \tag{I7}
$$
Indeed append $z$ to a word of length at most $h_0$ merging the pair.
This is a return missing $o(n)$ points of $A$. The proof of [(M1)](thm-stable-mixing.md)
applies to all such returns of subquadratic length. The two final
rows agree.

We claim that for every $\epsilon>0$ there exists $\eta>0$ such
that every ball of radius $\eta$ in $d_H$ contains at most
$\epsilon n$ points for all large $n$. Otherwise along a subsequence
there are balls of radius $o(1)$ containing at least $\epsilon n$
points. Sending their centres to arbitrary points by short returns
gives a common radius $\xi_n=o(1)$ with every ball of that radius
containing at least $\epsilon n/2$ points. Choose a maximal set of
centres mutually more than $2\xi_n$ apart. Their $\xi_n$-balls are
disjoint, so there are boundedly many centres, and their
$2\xi_n$-balls cover $A$. Pass to limits of the number of centres
and all their pairwise distances. Assign each point to a covering
centre, and group centres at limiting distance zero. The resulting
classes have diameter $o(1)$ and different classes have distances
bounded below by a fixed positive constant. Every short return
permutes the classes exactly for large $n$ by uniform preservation
of distance. There are at least two classes since
$$
  \frac1{|A|^2}\sum_{x,y\in A}d_H(x,y)
       \longrightarrow 2 f(t)(m-f(t))/m>0
$$
by uniform degrees. The partition contradicts the span argument of
[(S5)](thm-compression-profile.md), proving the claim.

Here the number of edges in $G$ may initially be large. We reduce
the degrees before using (I7). Choose an integer $D>4/\gamma$.
As long as some vertex in the current induced graph has more than
$D$ neighbours, use the prefix from [Proposition II](prop-column-elimination.md) to keep it and
remove those neighbours. This takes fewer than $\gamma n/4$ steps
because the images are nested. Write $Y$ for the resulting image.
Its graph is $G[Y]$, since restricting the sets of
$\mathcal H_n(A,P)$ to $Y$ restricts exactly their pairs.
[Proposition III](prop-fibre-separators.md) applies afresh with a remaining budget of at least
$3\gamma n/4$ steps and maximum degree at most $D$.

Sample $k$ independent uniform points of $A$ and colour $Y$ by the
$k$ adjacency entries in $H$ at those points. The expected number
of ordered pairs of equal colour is at most
$$
            (\epsilon+\exp(-k\eta))n^2.
$$
Indeed for each first vertex at most $\epsilon n$ choices lie in
its $\eta$-ball. Each other pair is separated in one trial with
probability at least $\eta$, since $|A|\le n$. Choose
$\epsilon<\gamma^2/64$ and then a fixed $k$ with
$\exp(-k\eta)<\gamma^2/64$. With probability at least $1/2$ every
class has fewer than $\gamma n/2$ points, by Markov's inequality.
The expected number of edges of $G[Y]$ crossing classes is $o(n)$
by (I7), $|A|/n\to m>0$ and the bounded degree. Thus one can delete
$o(n)$ endpoints of crossing edges and leave every component of size
below $\gamma n/2$. This contradicts [Proposition III](prop-fibre-separators.md), proving (I5).

At any continuity point $t>0$ with $f(t)=0$, there is a pair of $A$
taking more than $tn^2$ letters to merge. Its shortest merger
supplies $\lfloor tn^2\rfloor$ distinct fast pairs in images of $A$.
[Theorem 3](thm-fast-closure.md) applies with $h=0$ by lifting fast neighbours in every
short image to $A$ at a time shifted by $o(n^2)$. Thus $t\le c^2/2$.
At every continuity point $t>c^2/2$ the complement of $H_t$
has maximum degree $o(n)$. Starting with $A$, each set of at least
$\epsilon n$ points compresses within $|z|+\lfloor tn^2\rfloor$
letters, by first applying $z$ and then using one edge. The remaining
ranks cost at most $\epsilon n\binom n2$. Let $\epsilon$ decrease
to zero and $t$ decrease to $c^2/2$, obtaining (I6). For $m=0$
apply $z$ and the pair bound directly. $\square$

## From inverse sets to the large-rank case

[Proposition I](prop-inverse-mass.md#global-inverse-mass) uses concave
optimization, a gradient distribution and a determinant-maximizing
design to obtain almost $\alpha n$ disjoint small targets. Every
short inverse is nonempty, with a common antichain when the target
masses are in one sufficiently narrow interval.

A selector for $F$ is a word $v$ with $Qv\cap F=\{p\}$. Route $p$
to a preimage of a specified point in a word image, then prepend
the selector and the route. Every inverse test containing that
point restricts to the singleton there. [Propositions II and III](prop-column-elimination.md#global-inverse-elimination)
use the resulting cancellations in a minimal inconsistent system
of counting equations. With a selector of length $O(n)$ a graph
of cheaply mergeable pairs retains a linear component even after
arbitrary deletion of a small linear number of vertices.

[Theorem IV](#global-inverse-jump) colours by finitely many
sampled adjacency entries. A nonconstant degree profile at a regular
time would give small colour classes and $o(n)$ crossing edges after
degree reduction. The preceding component bound forbids this.
Hence a linear selector gives $f(t)\in\{0,m\}$ and coefficient
at most $2/27$. In the other case a linear-length image of size
below $2\alpha n$ would select one of the disjoint targets.
This proves $2\alpha\le b_*$. The
[second stable image](lem-linear-stable-image.md#global-linear-stable-image) also
bounds $\kappa$ by $(1-b_*)^2/2$ if $b_*<2m$, and by $1/2-m$
otherwise.
