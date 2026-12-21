---
id: T-PERSISTENT-TESTS
status: proved
statement: "Under Proposition XII some |d|≤H/2 has bounded test size and incidence, and two-sided extension udw through H loses at most C(|u|+|w|)/n in rank plus test count. For each w of length ≤H−|d| all cuts preserve singleton fibres and all incident tests outside one O(|w|/n)-set."
requires: [P-PRICED-INCIDENCE, P-FIBRE-SEPARATORS]
---

# A common set of tests that survives every short continuation

[Route](main-joint.md) · Uses [P-PRICED-INCIDENCE](prop-priced-incidence.md), [P-FIBRE-SEPARATORS](prop-fibre-separators.md)

<a id="global-persistent-readings"></a>

Here a test has its full set of input labels. Its survival means
that some continuation still realizes exactly that set. Different
tests can use different continuations. Counting these labels gives
a two-sided estimate on the cost of a change.

Keep the hypotheses and constants of [Proposition XII](prop-priced-incidence.md). For
$|d|\le H$ put
$$
       X_d=Qd,\qquad
       \mathcal A_d=\mathcal H_{H-|d|}(X_d,P).
$$
If $d'=udw$ and $|d'|\le H$, put $X'=Qud\subseteq X_d$.
The family $\mathcal A_{d'}$ pulls back injectively along the map
$X'\to X_{d'}$, $x\mapsto xw$, into
$$
                     \{U\cap X':U\in\mathcal A_d\}.                \tag{J5}
$$
Indeed each word $t$ testing $X_{d'}$ gives the test $wt$ on
$X_d$. The cut at $d$ is shared by the two words $u,w$.
In particular both $|X_d|$ and $|\mathcal A_d|$ decrease weakly
under arbitrary two-sided extension.

**Theorem XXII.** There are constants $C,D_0,\gamma>0$ and a
word $d$ of length at most $H/2$ such that the following hold
for all large $n$. Write $X=X_d$ and $\mathcal A=\mathcal A_d$.

1. Each test has size at most $D_0$ and every point lies in at
   most $D_0$ tests. The graph joining two points in a common
   test has a component of size at least $\gamma n$ after
   deletion of any $\gamma n$ vertices. It has $\Omega(n)$
   disjoint triples contained in tests.
2. For **every** $u,w$ with $|u|+|w|\le H-|d|$,
   $$
     (|X|-|X_{udw}|)+(|\mathcal A|-|\mathcal A_{udw}|)
                      \le C(|u|+|w|)/n .                            \tag{J6}
   $$
   For $|u|+|w|<n/C$, one has $Qud=X$, the map $w$ is
   injective on $X$, and the pullback in (J5) is a bijection
   onto $\mathcal A$. Thus each $U\in\mathcal A$ has a witness
   after **every** such prescribed prefix $w$,
   $$
               X\cap(wt)^{-1}P=U,\qquad |t|\le H-|udw|.            \tag{J7}
   $$
3. Follow a single word $w$ of length at most $H-|d|$. For each
   prefix $s$ let $\mathcal B_s$ be the pullback of
   $\mathcal A_{ds}$ to $X$. The $\mathcal B_s$ decrease by
   inclusion. There is a set $R_w\subset X$ of at most
   $(D_0+2)C|w|/n$ points such that at **all** cuts $s$ of $w$,
   every point of $X\setminus R_w$ is a singleton fibre of
   $s$ on $X$ and every test incident with that point belongs
   to $\mathcal B_s$.

*Proof.* Fix the word $z$ of [(U3)](prop-priced-incidence.md), so $|z|\le n^2/K$ and
$|\mathcal A_z|\le 2^D n$. Choose $C$ sufficiently large that
$$
                     1/K+(1+2^D)/C<\tau/4 .
$$
Among words $d$ containing $z$ as a factor and of length at most
$H$, minimize
$$
                     |X_d|+|\mathcal A_d|+C|d|/n .
$$
Comparison with $z$ gives $|d|\le H/2$. Every $udw$ in the
statement still contains $z$, proving (J6). For length less
than $n/C$ both losses in (J6) vanish by integrality. In this
case $|X'|=|X|$, so (J5) gives (J7).

Write $d=lzr$ and lift each test on $X$ back through $r$ to
$Qlz\subseteq Qz$. As in (J5), each lift is the restriction
of a test on $Qz$ through $H$. For each $x\in X$ fix one
preimage in $Qlz$. Distinct tests through $x$ lift to distinct
sets through that preimage. Thus one can take
$D_0=\max(D+1,2^D)$. [Proposition III](prop-fibre-separators.md) applies on $X$ since
$H-|d|\ge n$ and $B-|d|-\ell-n$ is at least a fixed positive
multiple of $n^2$. This proves the first assertion.

For successive prefixes the next test can be read at the
preceding cut by including the next letter in the testing word.
This proves nesting. Take all points of nonsingleton fibres of
$w$ on $X$, and all points of tests in
$\mathcal A\setminus\mathcal B_w$. The former number is at most
$2(|X|-|Xw|)$, the latter at most
$D_0(|\mathcal A|-|\mathcal A_{dw}|)$. Equation (J6) proves the
size bound. Coalesced points stay together under every
continuation, and missing tests stay missing. $\square$

There is a quantitative form for prescribing the destinations
of many points. Let $I\subset X$ consist of points incident with
at least two distinct tests. Recall that
$Qv\cap F=\{p\}$. If $w$ ends in $v$, each test on $Xw$
containing $p$ is the singleton $\{p\}$. Indeed for $pt\in P$
we have $P\subseteq(vtv)^{-1}F$, hence equality by the antichain.
Here $|d|+|w|+|t|\le H$ ensures the required slack for the final
$v$. In particular a point of $I$ sent to $p$ belongs to $R_w$.
More generally, along a single $w$ the number of distinct
points of $I$ sent to $p$ at **some** cut ending in $v$ is at
most $(D_0+2)C|w|/n$. For the empty selector this counts all
visits to the distinguished point by distinct marked inputs,
including visits at different times.

The exceptional set in the third assertion may depend on the
word. A sufficient step towards excluding the selector case is
to visit $p$ from an unbounded number of distinct points of $I$
at cuts ending in $v$ along one word of length $O(n)$. More
generally one can seek an unbounded ratio of the number visited
to $1+|w|/n$ within the stated window.
