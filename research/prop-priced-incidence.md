---
id: P-PRICED-INCIDENCE
status: proved
statement: "Under Theorem IV with selector |v|≤Ln and B=⌊τn²⌋, minimize |Qz|+K|z|/n for K>8/τ. On Y=Qz, |z|≤n²/K, fast degree through H=⌊B/2⌋ is ≤D=⌈K(L+1)⌉, and ≤2^D distinct H-inverses of v⁻¹F on Y contain any point, each of size 1 to D+1."
requires: [T-SINGLE-JUMP, P-FIBRE-SEPARATORS, P-COLUMN-ELIMINATION]
---

# A bounded number of fast neighbours on a priced image

[Route](main-incidence.md) · Uses [T-SINGLE-JUMP](thm-single-jump.md), [P-FIBRE-SEPARATORS](prop-fibre-separators.md), [P-COLUMN-ELIMINATION](prop-column-elimination.md)

<a id="global-bounded-incidence"></a>

Fix the hypotheses of [Theorem IV](thm-single-jump.md), with selector $v$ of length
$\ell\le L n$, $P=v^{-1}F$ and budget $B=\lfloor\tau n^2\rfloor$.
For a word image $Y$ let $\mathcal I_h(Y)=\mathcal H_h(Y,P)$.
The proposition controls the full fast graph, including edges
whose short mergers end outside the chosen fibre.

**Proposition XII.** Choose a constant $K>8/\tau$ and take $z$
minimizing
$$
                     |Qz|+K|z|/n .
$$
Write $Y=Qz$, $H=\lfloor B/2\rfloor$, $D=\lceil K(L+1)\rceil$.
Then $|z|\le n^2/K$, and for all sufficiently large $n$,
$$
 \begin{split}
   |Q u z w|&\ge |Y|-K(|u|+|w|)/n,\\
   \Delta(E_H[Y])&\le D,\\
   |\mathcal I_H(Y)|&\le 2^D |Y|.
 \end{split}                                                         \tag{U3}
$$
Every member of $\mathcal I_H(Y)$ has between $1$ and $D+1$
points. Every point lies in at most $2^D$ distinct members.
For some $\gamma>0$ the graph of pairs in common members of
$\mathcal I_n(Y)$ retains a component of size $\ge\gamma n$
after deleting any $\gamma n$ vertices, with integer parts
understood. It contains $\Omega(n)$ vertex-disjoint triples in
these members. The same conclusions hold on $Yw$ for $|w|\le Cn$
with $D$ replaced by $\lceil K(L+1+C)\rceil$ for any fixed $C$.

*Proof.* The empty word gives the bound on $|z|$, and comparing
with $uzw$ gives the first inequality. For any $y\in Yw$, prepend
$vt$ to $zw$, where $|t|<n$ and $ptzw=y$ for $Qv\cap F=\{p\}$.
Every fast neighbour of $y$ in $Yw$ at time $H$ belongs with $y$
to a member of $\mathcal H_{H+n}(Yw,F)$, by following a merger by
a route into $F$. [Proposition II](prop-column-elimination.md)'s elimination step excludes all
these neighbours at once, since
$|z|+|w|+\ell+n+H+n\le B$ for large $n$. The first inequality
bounds their number by $K(L+1+C)$, taking $C=0$ for $Y$.
The argument also works at $H+\ell$ in place of $H$ because
the slack in the budget is quadratic. Each member of
$\mathcal I_H(Yw)$ is nonempty and a clique at time $H+\ell$.
All such cliques through a fixed vertex are obtained by taking
subsets of its neighbours. Summing the bound over vertices gives
(U3). Finally [Proposition III](prop-fibre-separators.md) applies with
$J\ge \tau n/(2(L+1))$ for large $n$. $\square$
