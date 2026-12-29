---
id: T-ORBIT-RESIDUAL
status: proved
statement: "In any synchronizing n-state DFA with a permutation orbit of size n−r, rt=O(n^(14/5)(r+1)^(3/10)(log n)²). Thus r=o(n^(2/3)/(log n)^(20/3)) suffices for subcubic reset. The constant is absolute. There are no restrictions on the other orbit sizes, singular letters or alphabet size."
requires: [D-ACTIONS, L-DELETION-SINK, T-PAIR-RETURN-COVER, T-DELETION-CLIQUES, L-LOCAL-RATE, L-PERMUTATION-AVERAGES, L-ORBIT-RESIDUAL, L-ORBIT-WEIGHTS, L-ORBIT-AMPLIFICATION, T-PERMUTATION-ORBIT, T-LOCAL-RETURNS]
---

# One permutation orbit and two words for the remaining states

[Map](main-deletion.md) · Uses [D-ACTIONS](def-actions.md),
[L-DELETION-SINK](lem-deletion-sink.md),
[T-PAIR-RETURN-COVER](thm-pair-return-cover.md),
[T-DELETION-CLIQUES](thm-deletion-cliques.md),
[L-LOCAL-RATE](lem-local-rate.md),
[L-PERMUTATION-AVERAGES](lem-permutation-averages.md),
[L-ORBIT-RESIDUAL](lem-orbit-residual.md),
[L-ORBIT-WEIGHTS](lem-orbit-weights.md),
[L-ORBIT-AMPLIFICATION](lem-orbit-amplification.md),
[the lcm estimate of T-PERMUTATION-ORBIT](thm-permutation-orbit.md)
and [T-LOCAL-RETURNS](thm-local-returns.md)

Let $P$ be the given orbit of size $m=n-r$, $O=Q\setminus P$,
$p=r+1$ and $B=1+\ln n$. With $r=0$ the local returns theorem
already gives the stronger $O(n^{8/3}(\log n)^3)$ bound.
Suppose the asserted uniform estimate fails. On a sequence with
$r\ge1$ and $n\to\infty$ put $\varepsilon=\operatorname{rt}/n^3$.
We may take
$$
 p^{3/2}B^{10}=o(\varepsilon^5 n).                         \tag{1}
$$
By the elementary pair bound $0<\varepsilon\le1/2$. In
particular $\varepsilon n\to\infty$ and $p=o(\varepsilon n)$.
If the sink misses $P$ the sink and pair estimates give
$\operatorname{rt}\le n^2+r^3$, contradicting (1).
Otherwise the sink contains $P$ and all points reach $P$.

## Rapid averaging and a fibre bound

A shortest merger of maximum length has length at least
$\varepsilon n^2$, with that many distinct pairs and distinct
remaining lengths. At most $rn$ of those pairs meet $O$.
Taking lengths in increasing order with gaps at least $64n$
by the greedy rule gives $\Omega(\varepsilon n)$ values
represented on $P$. The local rate lemma on $P$, with the
full merging lengths, supplies a rate
$$
 \lambda\ge c\varepsilon^3/(n B^6)
$$
for squared displacement per letter times the squared norm of
any centered row on $P$. The witnessing words use only permutation
letters through length $m$. The constants are absolute.

For now average just on $P$ by the orbit averages lemma restricted
to the action there, using row norm bound $2n$ and error $n^{-5}$.
The necessary word budget is
$$
 L_0=O(n\varepsilon^{-3}B^7).
$$
In this application the lemma has no exceptional states. The
same words act on the entire automaton. By (1),
$T=\lceil4r\ln n\rceil(L_0+r)=O(p n\varepsilon^{-3}B^8)$
is $o(\varepsilon n^2)$.

Every fibre of any word through $\varepsilon n^2/8$ has at most
$H=\lceil4/\varepsilon\rceil$ points of $P$. Indeed for
$k=\lceil\varepsilon n\rceil$, the clique summation gives
$$
 \varepsilon n^3\le(k-2)\binom n2+(n-k+1)t_k,
 \qquad t_k\ge\varepsilon n^2/2 .
$$
Take a $k$-clique of pairs requiring at least $t_k$ steps to
merge, and let $C$ be its intersection with $P$. Then
$|C|\ge\varepsilon n/2$. Every permutation word through $L_0$
takes at most one point of $C$ into the given fibre $Y$, since
the subsequent merger would be too short. Averaging $[C]$
therefore gives $|C|\cdot|Y\cap P|/m\le1+n^{-9/2}$ as required.

## Two entries and the precision they need

We have $16H^2r^3<m^2$ by (1). The residual lemma now gives two
words through $T$ whose missed subsets of $O$ are disjoint, of
total size
$$
 e\le 8Hr^2/m=O(p^2/(\varepsilon n))=o(\sqrt p).
$$
Let $q$ be the least common multiple of the orbit sizes in $O$.
By the [elementary lcm estimate](thm-permutation-orbit.md#removing-the-orbit-size-parameter)
we have $\ln q=O(\sqrt{p B})$. For the common denominator $D$
in the weights lemma we get
$$
 U:=\ln(nD)\le \ln(2nq)+e\ln(4n)=O(\sqrt p\,B).
$$
The denominator of an arbitrary stationary system on all
$r$ exceptional states could cost much more. Here only orbits
with a residual transition supply unknowns in the determinant.

Use the orbit averages lemma again, now on **all** states with
the same $\lambda$, row norm bound $5n$ and tolerance
$(nD)^{-12}$. We can take the budget
$$
 L=O\big((n\varepsilon^{-3}B^6+p^2)U\big).
$$

## Enlarge a fibre inside the orbit

For every $1\le t\le H$ we have $t<m$ and $r\cdot t/m\le1/16$
for sufficiently large orders. By the amplification lemma every
$t$-subset of $P$ has a preimage with more than $t$ points of
$P$ within
$$
 O\big(U B(n+T+L)\big)
 =O\big(p^{3/2} n\varepsilon^{-3} B^{10}+p^3 B^3\big)
$$
original letters. Start with a singleton in $P$, prepend such
words and retain just the points of $P$ in the preimage. In at
most $H$ steps some fibre has more than $H$ points in $P$.
The total cost is
$$
 O\big(p^{3/2} n\varepsilon^{-4} B^{10}
          +p^3\varepsilon^{-1} B^3\big)
 =o(\varepsilon n^2)
$$
by (1), using its square for the second term. This contradicts
the fibre bound and proves the uniform estimate.

In particular a sequence with threshold at least
$\varepsilon n^3$ for fixed $\varepsilon>0$ must omit at least
$\Omega_\varepsilon(n^{2/3}/(\log n)^{20/3})$ points from
**every** permutation orbit. The proof allows arbitrarily many
other orbits and arbitrary maps outside the permutation group.
The [successive entry argument](thm-orbit-stages.md) permits
more outside points when their orbit sizes have small sum of
squares and least common multiple.
