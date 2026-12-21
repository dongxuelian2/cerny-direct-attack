---
id: T-MOVING-LEVELS
status: proved
statement: "For fixed δ>0,k and strongly connected synchronizing rt≥δn³, a law of length D=o(n²) sending Q into k permuted blocks and averaging each block uniformly yields a block-constant mass-n row y, one p in the law and Ω(n) bounded fibres F of one word with common y(F)=m=Θ(1) and |yw(p⁻¹F)−m|≤K(|w|+D+1)/n² for all w."
requires: [D-ACTIONS]
---

# A linear discrepancy bound from moving truncation levels

[Route](main-cancellation.md) · Uses [D-ACTIONS](def-actions.md)

<a id="global-moving-caps"></a>

The square root in [Proposition I](prop-inverse-mass.md) comes from a quadratic tangent
remainder. We now choose many truncation levels as variables in
the same maximization as the input row. Two levels can coincide
at a positive mass. Their different optimality conditions then
give a linear tangent remainder for many fibres at once.

We state the averaging assumption independently of cycles.
Partition a set $C\subseteq Q$ into $k$ nonempty sets $C_i$.
Suppose a probability law on words $p$ of length at most $D$
has the following properties.

* Each $p$ sends $Q$ into $C$ and permutes each $C_i$.
* For every nonnegative row $z$, the row $\mathbb E_p zp$ is
  constant on each $C_i$.

For a word $g$ with $k$ cycles take $C$ to be its cyclic points,
the $C_i$ its cycles and $p=g^{n+J}$ with $J$ the sum of independent
uniform residues used in [(K3)](thm-two-directed-cycles.md). Here $D=2n|g|$ suffices.

**Theorem XXVI.** Fix $\delta>0$ and $k$. Suppose a strongly
connected complete synchronizing automaton has
$\operatorname{rt}\ge\delta n^3$ and the averaging assumption
holds with $D=o(n^2)$. For large $n$ there are a nonnegative
row $y$ of mass $n$, supported on $C$ and constant on each $C_i$,
a word $p$ in the averaging law and a family of $\Omega(n)$
fibres $F$ of a single word $u$ such that
$$
 \begin{gathered}
    |F|\le K,\quad y(F)=m,\quad c\le m\le K,\qquad
    U_F=p^{-1}F,\quad |U_F\cap C|\le K,\\
    \big|yw(U_F)-m\big|\le K\frac{|w|+D+1}{n^2}
                                \quad\text{for every word }w .       \tag{N1}
 \end{gathered}
$$
The constants, including the one in $\Omega(n)$, depend only on
$\delta,k$. The same $m$ works for all selected fibres.

## The maximization and its slopes

*Proof.* Decrease $\delta$ if necessary to have $\delta<1/2$.
Let $J$ be a sufficiently large integer depending only on
$\delta,k$, with $J\ge4/\delta$. Put $B_j=jn/J$ for
$1\le j\le J$, and $\lambda=16/(\delta n^2)$. Maximize
$$
 \min_u\left[
  \lambda |u|+\frac1J\sum_{j=1}^J
     \left(\sum_{q\in Q}\min\{(yu)_q,\theta_j\}-B_j\theta_j\right)
           \right]                                                   \tag{N2}
$$
over the rows just specified and $0\le\theta_j\le 2n/B_j$.
The empty word gives an upper bound $n$, and the term added to
$\lambda |u|$ is at least $-2n$. Thus words through $3n/\lambda$
suffice. At any maximum $\theta_j\le n/B_j$, because above
that level fewer than $B_j$ entries of a row of mass $n$ reach
the level, for every word.

Call a minimizing word at a maximum active. Each active $u$
has $|Cu|\ge\delta n$ for large $n$. Indeed $Qp=C$, so a
smaller image would give a reset of length at most
$D+3n/\lambda+\delta n\binom n2<\delta n^3$.

There is a law on active words and choices of slopes
$s_{jq}\in[0,1]$, depending on the word, for the first argument
of $\min\{(yu)_q,\theta_j\}$. They equal one below the level and
zero above. They satisfy, with $m_q=(yu)_q$,
$$
 \begin{aligned}
  \mathbb E\sum_q(1-s_{jq})&\le B_j
                       &&\text{with equality if }\theta_j>0,\\
  \mathbb E\sum_{q,j}s_{jq}\big((zu)_q-m_q\big)&\le0
                       &&\text{for every feasible row }z .
 \end{aligned}                                                       \tag{N3}
$$
Indeed (N2) is the minimum of finitely many affine functions,
by also choosing an argument of each minimum. Separation of the
convex hull of the active gradients from the normal cone would
give a feasible direction raising all active pieces, a
contradiction. The upper bounds on the levels are slack. Taking
conditional means of the choices at ties gives (N3).

For $B_j\le\delta n/2$, (N3) implies
$\mathbb E\sum_{q\in Cu}s_{jq}\ge\delta n/2$. Use the uniform
row of mass $n$ on $C$ as $z$, so $(zu)_q\ge1$ on $Cu$. Thus
$$
          \frac1J\mathbb E\sum_{q,j}m_qs_{jq}\ge a n,\qquad
                         a=\delta^2/8 .                              \tag{N4}
$$
Here at least $\delta J/4$ indices satisfy the cutoff.

## Two coincident levels

The indices $j/J<a/4$ contribute at most $an/4$ to (N4),
and the terms with $m_q<a/4$ contribute at most another $an/4$.
For remaining positive summands $m_q\le\theta_j\le4/a$.
Therefore the expected number of outputs of mass in $[a/4,4/a]$
is at least $a^2 n/8$. Discard fibres of size greater than
$K_0=\lceil16/a^2\rceil$. A fibre of size at most $K_0$ has
one of at most $(K_0+1)^k$ vectors of counts on $C_i$, and each
vector determines the mass. Thus some number $m\in[a/4,4/a]$
occurs with expected multiplicity at least
$$
                   \eta n,\qquad \eta=a^2/(16(K_0+1)^k).
$$
All counts and expectations in this paragraph use the law in
(N3), including the same law for every level.

Write $N_>,N_{\ge}$ for the expected numbers of output masses
strictly above $m$ and at least $m$. Whenever
$N_><B_j<N_{\ge}$ we must have $\theta_j=m$.
Indeed at a smaller level the left hand side of the first line
of (N3) is at least $N_{\ge}$. At a larger level equality is
required and the left hand side is at most $N_>$.
Choose $J\ge8/\eta$. Two such indices $i<j$ have
$B_j-B_i\ge\eta n/2$. For $\omega_q=|s_{iq}-s_{jq}|$ we get
$$
     \omega_q=0\quad(m_q\ne m),\qquad
                    \mathbb E\sum_q\omega_q\ge\eta n/2 .              \tag{N5}
$$
For any new value $t\ge0$, the two tangent remainders at $m_q$
sum to at least $\omega_q|t-m_q|$. At a tie a slope $s$ gives
$s(t-m)_++(1-s)(m-t)_+$. All other remainders are nonnegative.

## From a mean inequality to all prefixes

Compare $u$ with $wpu$ in (N2), averaging over the law of $p$
independently of $u$. The row $z=\mathbb E_p ywp$ is feasible.
By (N3) the expected linear term is nonpositive. Hence (N5)
and the remainders give, with $F_q=u^{-1}\{q\}$,
$$
 \mathbb E_{u,p}\sum_q\omega_q
       |(yw-y) b_{p^{-1}F_q}|
       \le J\lambda(|w|+D).
$$
We used $yp=y$ for each realization. The notation for $F_q$
includes empty preimages, which have zero weight here.

Choose a basis of maximum absolute determinant in the span
of the rows $(yw-y)/(|w|+D+1)$ using these rows themselves.
It exists since there are finitely many transformations and
the shortest representative maximizes the scale in each
direction. By Cramer's rule each row is a combination of the
basis with coefficients bounded by one in absolute value.
Sum the previous estimate after normalization over the at
most $n$ basis words. This gives
$$
 \mathbb E_{u,p}\sum_q\omega_q
   \sup_w\frac{|(yw-y)b_{p^{-1}F_q}|}{|w|+D+1}
                        \le nJ\lambda .
$$
Choose $K\ge\max(K_0,8/\eta,4/a)$ so large that
$16J/(\delta K)\le\eta/8$. Fibres with supremum above $K/n^2$
have expected weight at most $\eta n/8$, and those of size
greater than $K$ have weight at most $\eta n/8$. By (N5)
some common $u,p$ retain at least $\eta n/4$ fibres with
positive weight. Their masses equal $m$ and $p$ permutes $C$.
This proves (N1). $\square$

The dependence on $k$ enters only in obtaining a mass of
positive multiplicity. For any partition satisfying the averaging
assumption, including the partition into singletons with the
identity word, the argument from (N5) on works whenever the
two quantiles enclose a jump of the indicated size.
