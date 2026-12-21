---
id: T-LATE-PAIRS
status: proved
statement: "For nonempty X in a complete n-state DFA let Y range over Xu with |u|≤n, d=|X|−min|Y|, s≥0 integral. If each Y has b≥2(s+d)+1 points p whose incident Y-union has size ≤|X|+s, at most 4(s+d)²⌊n/b⌋ pairs first co-occur after n−1 steps."
requires: [T-REACHABLE-CUT]
---

# Pairs that first appear after a linear number of letters

[Route](main-reset.md) · Uses [T-REACHABLE-CUT](thm-reachable-cut.md)

<a id="global-linear-pair-arrivals"></a>

Here is a different way to control the union over all words. It uses
only which pairs occur in a common short image. It works for arbitrary
alphabets and arbitrary sets, including sets of density below $1/2$.

**Theorem 14.** In a complete automaton on $n$ states let
$\varnothing\ne X\subseteq Q$, $M=|X|$ and
$$
 \mathcal Y=\{Xu:|u|\le n\},\qquad
 d=M-\min_{Y\in\mathcal Y}|Y|,\qquad
 U(p)=\bigcup_{Y\in\mathcal Y:\ p\in Y}Y .
$$
Choose $s\ge0$ integral. Mark $p$ if $|U(p)|\le M+s$.
Write $e=s+d$, and suppose every $Y\in\mathcal Y$ contains at least
$b\ge 2e+1$ marked points. Then there are at most $\lfloor n/b\rfloor$
sets $C_i$, each a union of short images and each of size at most
$M+2e$, covering the images of $X$ in the following sense.
One contains $X$, and each letter sends every $C_i$ into some $C_j$.
Moreover, with $\mathcal R_{\le l}(X)=\bigcup_{|w|\le l}\binom{Xw}2$,
$$
 |\mathcal R(X)\setminus\mathcal R_{\le n-1}(X)|
              \le 4e^2\lfloor n/b\rfloor.                          \tag{R10}
$$
If $X$ is compressible then
$$
                  \tau(X)\le n+4e^2\lfloor n/b\rfloor.             \tag{R11}
$$

*Proof.* If two short images share a marked point, each has at
most $e$ points outside the other. This follows by putting both
inside the same $U(p)$. Sharing a mark is an equivalence relation.
Indeed in a chain of two such overlaps, the first image has at
most $2e<b$ points outside the last. The classes have disjoint sets
of marks, giving the bound on their number.

In one class fix $Y$ with $b_0\ge b$ marks. Each point of its
class union outside $Y$ occurs together with at least $b_0-e$
of these marks, by comparing $Y$ with an image containing the point.
Each mark of $Y$ occurs together with at most $e$ points outside $Y$.
Hence the union has at most $b_0e/(b_0-e)\le2e$ points outside
**any** member of the class.

Track the union in each class through lengths $0,\ldots,n$, starting
empty until the first occurrence. Relative to the first member,
at most $2e$ more points can enter. Thus each union grows at most
$1+2e\le b$ times counting the first occurrence. The class of $X$ first occurs
at zero, so across the $n$ transitions there are at most $n-1$
strict increases. Choose $i<n$ with all unions unchanged from $i$
to $i+1$, and take the nonempty unions at $i$ as the sets $C_j$.
For any letter, the images of two members of the same class through
length $i$ have at most $e$ points outside one another. They still
share a mark, as both occur by length $i+1$ and have at least $b$
marks. Thus the letter sends the whole union into a single union at
$i+1$, already present at $i$.

Inside each such $C_j$ fix one member $Y$ present at $i$. A pair
missing through length $i$ must use a point outside $Y$, with at
most $2e$ choices. For that point choose a member present at $i$
containing it. The other endpoint must lie outside that member,
again with at most $2e$ choices. This proves (R10).

On a shortest compression of $X$, follow the pair merged at the last
step. Its image after $k$ letters, $0\le k<\tau(X)$, first occurs
together at exactly $k$. Any earlier occurrence followed by the
same suffix would shorten the compression. Hence the pairs for
$k\ge n$ are distinct and counted by (R10), proving (R11). $\square$

**Two subcubic criteria.**

1. On a sequence of synchronizing automata, suppose that for every
   fixed $\epsilon>0$ and all $X$ of size at least $\epsilon n$
   with $\tau(X)>n$, the hypothesis of Theorem 14 holds with
   $s=o(n)$ uniformly. Here $d=0$. Then (R11) gives
   $\tau(X)\le n+2ns=o(n^2)$. Greedy compression to
   $\epsilon n$ and the pair bound below it give $R=o(n^3)$.
2. On a strongly connected subsequence with the stable image $A$
   above, suppose every $Au$, $|u|\le n$, contains at least $\beta n$
   points $p$ with $|U(p)|\le |A|+o(n)$, uniformly, for some
   $\beta>0$. Here $X=A$. Then $R=o(n^3)$, for any $m>0$.
   Indeed, stability gives $d=o(n)$, so Theorem 14 applies with
   $e=o(n)$ and boundedly many unions. A cubic subsequence would
   supply a positive-density slow set and a fixed $t>0$ with
   $\Delta(E_{\lfloor tn^2\rfloor}[A])=o(n)$ by multiscale matching.
   Each union differs from one short image by $o(n)$ points.
   On that short image the number of fast pairs at time
   $\lfloor tn^2/2\rfloor$ is $o(n^2)$ by lifting to $A$.
   Summing over the boundedly many unions gives
   $|E_{\lfloor tn^2/2\rfloor}\cap\mathcal R(A)|=o(n^2)$,
   contradicting the last distinct pairs for the slow set after $v$
   upon reducing $t$ if necessary.

**Order of the late-pair term.** Let a permutation fix $k\ge4l$ points
and rotate two disjoint cycles of lengths $l$ and $l+1$. A second
letter identifies two fixed points and fixes every other point.
Take $X$ to consist of the fixed points and one point of each cycle.
Here $n=k+2l+1$, $M=k+2$, $d=1$. Taking $s=n-M=2l-1$ marks all
states and gives $e=2l$, $b=k+1$. The cross pairs between the
cycles first occur at lengths $0,\ldots,l(l+1)-1$, since their
coordinates advance together under the permutation and the second
letter fixes them. Taking $k=\lceil l^{3/2}\rceil$ for $l\ge16$
gives $l(l+1)-n$ such late pairs. Thus the quadratic dependence on
$e$ in (R10) occurs already for a compressible set with $e=o(n)$
and $\lfloor n/b\rfloor=1$. The first compression here costs one letter.

The general question is how to control first appearances when a
short image consists almost entirely of states occurring with many
different partners.
