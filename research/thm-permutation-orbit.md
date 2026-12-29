---
id: T-PERMUTATION-ORBIT
status: proved
statement: "For any synchronizing n-state DFA let P be an orbit of the permutation letters, r=n−|P|, p=r+1 and q the lcm of the other orbit sizes (1 for none). For (a,F)=(3,1) or (2,ln(2p)), uniformly over alphabets and ranks, rt/n³=O(p^a/n+(Fp log(nq)/√n)^(1/4)). Thus r=o((n/log n)^(1/3)) suffices for subcubic reset, or r=o(√n/(log n)²) if q is polynomial in n. No strong connectivity assumption is needed."
requires: [D-ACTIONS, L-DELETION-SINK, T-PAIR-RETURN-COVER, T-DELETION-CLIQUES, L-PERMUTATION-RATE, L-PERMUTATION-AVERAGES, L-PERMUTATION-ENTRY, L-PERMUTATION-CLEARING]
---

# A large permutation orbit with exceptional states

[Map](main-deletion.md) · Uses [D-ACTIONS](def-actions.md),
[L-DELETION-SINK](lem-deletion-sink.md),
[T-PAIR-RETURN-COVER](thm-pair-return-cover.md),
[T-DELETION-CLIQUES](thm-deletion-cliques.md),
[L-PERMUTATION-RATE](lem-permutation-rate.md),
[L-PERMUTATION-AVERAGES](lem-permutation-averages.md),
[L-PERMUTATION-ENTRY](lem-permutation-entry.md) and
[L-PERMUTATION-CLEARING](lem-permutation-clearing.md)

Let $O=Q\setminus P$, $m=|P|$, $r=|O|$ and $p=r+1$. The term
$p^a/n$ comes from either avoiding the losses of at most $r$ paths
or charging only the final loss after each first entry. The other
term pays for moving the exceptional states into $P$ and converting
weighted growth to growth inside $P$.
For the strongest range in $r$ see [two partial entries](thm-orbit-residual.md).
The single-word construction here gives a separate bound in terms
of $q$. When $P=Q$ the [local theorem](thm-local-returns.md)
has a better exponent.

## Consequences of a long reset

Suppose the estimate fails. On a sequence with $n\to\infty$ put
$\varepsilon=\operatorname{rt}/n^3$, allowing it to tend to zero.
The elementary pair bound gives $0<\varepsilon\le1/2$. We may assume

$$
 p^a=o(\varepsilon n),\qquad
 Fp\log(nq)=o(\varepsilon^4\sqrt n).                     \tag{1}
$$

In particular $\varepsilon n\to\infty$, $r=o(\varepsilon n)$
and $p=o(\varepsilon\sqrt n)$. If the unique sink is disjoint
from $P$, the sink estimate and the elementary pair bound give
$\operatorname{rt}\le n^2+r^3$, contradicting (1). Otherwise
the sink contains all of $P$ by transitivity there. Thus each
$x\in O$ has a word $f_x$ of length at most $r$ taking it into $P$,
by a shortest path stopping at its first entry.

The maximum shortest merging length $D$ is at least $\varepsilon n^2$.
On a shortest merger from a maximizer at most $rn$ of the distinct
pairs touch $O$. Greedily taking the least remaining length and
discarding lengths less than $8n$ above it gives at least
$\varepsilon n/16$ lengths represented inside $P$ with successive
gaps at least $8n$. The directed state diameter there is at most
$n-1$. By the rate lemma on $P$, we may take

$$
 \lambda\ge c\varepsilon^2 n^{-3/2},\qquad
 A=1/\lambda+r^2=O(n^{3/2}/\varepsilon^2)
$$

with absolute $c>0$. Here the full merging words may use any
letters or states. The orbit averages lemma on $Q$ therefore
applies at tolerance $n^{-5}$ and row norm bound $2n$ with cost

$$
 L_0=O(n^{3/2}\varepsilon^{-2}\log n)=o(\varepsilon n^2).
$$

## A bound on fibres inside the orbit

Put $k=\lceil\varepsilon n\rceil$. The clique summation with
$N=\binom n2$ gives
$\varepsilon n^3\le(k-2)N+(n-k+1)t_k$ and hence
$t_k\ge\varepsilon n^2/2$. There is a set $C$ of $k$ points
whose pairs all require at least that many letters to merge.
Take $C_0=C\cap P$, of size at least $\varepsilon n/2$.

For any word $f$ through length $\varepsilon n^2/8$, each fibre
$Y=f^{-1}\{y\}$ satisfies

$$
 |Y\cap P|\le H:=\lceil4/\varepsilon\rceil.               \tag{2}
$$

Indeed every permutation word $g$ through length $L_0$ satisfies
$|C_0 g\cap Y|\le1$ since $gf$ is too short to merge a pair of
$C$. Average the row $[C_0]$ to tolerance $n^{-5}$ and evaluate on
$Y$. Then $|C_0|\,|Y\cap P|/m\le1+\sqrt n\,n^{-5}$, proving (2).
This is a consequence of delay, with no initial fibre bound on any
letter.

## Sending the exceptions into the orbit

Apply the entry lemma with $L_0$. Its first construction uses
$a=3,F=1$, and its second uses $a=2,F=\ln(2p)$. In either case
$Hr^a/m=o(1)$ by (1). Even the full length required for the
second construction in that case is covered by (2), since

$$
 Fp(L_0+r)=O(Fp n^{3/2}\varepsilon^{-2}\log n)
            =o(\varepsilon n^2).
$$

This supplies a word $w$ with

$$
 Ow\subseteq P,\qquad |w|=O(Fp(L_0+r)).
$$

Take the empty word if $r=0$. There is no requirement on $Pw$.

## Forcing a larger fibre

For $1\le t\le H$, one has $t<m$ and $r\cdot t/m\le1/(8\sqrt n)$
for large $n$ by (1). Use the clearing lemma with this $w$,
$b=O(1+\log q/\log n)$ and $L=O(A\log(nq)+n)$. Since
$q$ divides the product of the other orbit sizes, $\log q\le r\log n$.
Consequently each strict extension within $P$ costs at most

$$
 2n+(b+2)(|w|+L)
   =O\big(Fp n^{3/2}\varepsilon^{-2}\log(nq)\big).
$$

Start with a singleton in $P$. Prepend the extending words, at each
step retaining the preimage points in $P$ alone. All retained points
still map to the same original singleton. After at most $H$ steps
a fibre has more than $H$ points in $P$, at total cost

$$
 O\big(Fp n^{3/2}\varepsilon^{-3}\log(nq)\big)
   =o(\varepsilon n^2)
$$

by (1). This contradicts (2) and proves the uniform estimate.

## Removing the orbit size parameter

For completeness $\log q=O(\sqrt{p\log n})$. Indeed
$\log\operatorname{lcm}(1,\ldots,s)=O(s)$. For $s=2u$, the ratio
to the lcm through $u$ is a product of distinct primes with a power
in $(u,2u]$. Each divides $\binom{2u}u$, by counting multiples of
its successive powers in the factorials. The ratio is therefore at
most $4^u$. Iterate over powers of two and round $s$ up. Now split
the orbit sizes at $s=\lceil\sqrt{p\log n}\rceil$. The smaller ones
contribute $O(s)$ to $\log q$, and the larger at most
$(r/s)\log n$. It follows that $r=o((n/\log n)^{1/3})$ makes both
terms for $a=3$ tend to zero. If $q$ is polynomial in $n$, use
$a=2$. Then $r=o(\sqrt n/(\log n)^2)$ suffices. This includes
any bounded number of other orbits, and arbitrarily many orbits
of bounded size.
