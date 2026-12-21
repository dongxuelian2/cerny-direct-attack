---
id: T-LONG-PERIODS
status: proved
statement: "For fixed k and τ>0 some ε>0 gives rt≤n^(3−ε) for all large complete synchronizing automata admitting a word of length ≤n^ε with ≤k cycles if every pair of cycles each of length ≥n^(1−τ) has gcd ≤n^ε. Near-cubic delay forces the long pair in (R20)."
requires: [T-SMALL-GCD-POWER, L-SUFFIX-DOMINATION]
---

# Choosing different reference targets for different cycles

[Route](main-phases.md) · Uses [T-SMALL-GCD-POWER](thm-small-gcd-power.md), [L-SUFFIX-DOMINATION](lem-suffix-domination.md)

<a id="global-sparse-references"></a>

**Theorem XXXVIII.** Consider a strongly connected sequence as
in the proof of [Theorem XXXVII](thm-small-gcd-power.md), with a fixed number of cycles,
$|g|\le n^{o(1)}$ and $n^3/\operatorname{rt}\le n^{o(1)}$.
Take the exponents in [(Q2)](thm-cycle-densities.md), pass to further subsequences to
take all length and gcd exponents, and write
$$
 \xi_i=\lim\frac{\log l_i}{\log n},\qquad
 b_i=1-\xi_i+a_i,\qquad I=\{i:b_i=0\},\qquad J=\{i:b_i>0\}.
$$
Then $J$ contains at least two indices with positive $a_i$.
With $b=\min_{j\in J} b_j$, there must be two distinct
indices $i,i'\in I$ with
$$
             \lim\frac{\log\gcd(l_i,l_{i'})}{\log n}\ge b .          \tag{R20}
$$
In particular both cycles in (R20) have length $n^{1-o(1)}$.
All periods of cycles in $J$ are allowed in this assertion.

*Proof.* The claim on $J$ follows from [(Q4)](thm-cycle-densities.md) and the proof with
a single positive exponent in [Theorem XXXVII](thm-small-gcd-power.md). Also $I$ is
nonempty since $y$ has mass $n$ and the mass on $X_i$ is
at most $n^{1-b_i+o(1)}$. Keep the full family $\mathcal F$
from the proof of [(R19)](thm-small-gcd-power.md). The bound there holds with common $m$
for $n^{1-o(1)}$ disjoint targets $U_F$, since the retained
number is at least $\eta n/4$ in the proof of [(N1)](thm-moving-levels.md). Use
$u_{t,F}=\mathbf1_{t^{-1}U_F}|_C$ as a column. The bounds in
[(Q3)](thm-cycle-densities.md) hold uniformly in $F$.

## Finding the reference columns

Choose a fixed $\sigma>0$ with $6\sigma$ less than one,
$b$, and every positive $1-\xi_j$. For each $i\in I$ there
is a reference $f_i=u_{t_i,F_i}$ satisfying
$$
 \begin{gathered}
       |t_i|\le n^{2-\sigma},\qquad
       1\le m_i=\mathbf1_{X_i} f_i\le n^{o(1)},\qquad
       \|f_i\|_1\le n^{2\sigma},\\
       f_i|_{X_j}=0\qquad(\xi_j<1).
 \end{gathered}                                                     \tag{R21}
$$
Indeed apply [(Q1)](lem-suffix-domination.md) with starting row $(n/l_i)\mathbf1_{X_i}$
in place of $y$, with $z=y$ and $T=\lfloor n^{1-\sigma}\rfloor$.
Test the comparison on the union of the disjoint targets.
For every suffix in that comparison, [(R19)](thm-small-gcd-power.md) gives a reading of
at least $n^{1-o(1)}$ on the union from $y$. Thus some word
$t$ of length at most $T(n-1)$ sends at least $n^{1-\sigma-o(1)}$
points of $X_i$ into the union, using $l_i/n=n^{-o(1)}$.
The same lower bound up to a subpower factor holds for the
number of distinct targets hit, by [(Q3)](thm-cycle-densities.md). At most $n^{1-2\sigma}$
of the columns $u_{t,F}$ have sum greater than $n^{2\sigma}$,
since their supports are disjoint. At most $\sum_{\xi_j<1}l_j$
meet any of the shorter cycles. Removing both lists leaves
a choice as required.

## An error row in the induction

Suppose (R20) fails for every pair in $I$. Fix $0<\eta<b$
such that $\gcd(l_i,l_{i'})\le n^{b-\eta}$ for distinct
indices in $I$ eventually. Use $0<\theta<\min(\sigma/4,\eta/5)$,
$N=\lceil n^{2-\theta}\rceil$. Put $H=\bigcup_{i\in I} X_i$
and $L=C\setminus H$. Use [(R10)](thm-period-isolation.md) with three changes.

* Use $\beta=(1,(\rho_i/m)_{i\in I})^{\mathsf T}$, starting
  with $z=y|_L/m$ of norm at most $n^{1-b+o(1)}$.
* Require [(R10)](thm-period-isolation.md) on all $u_{w,F}$ with the same $M,A$.
* Allow $z$ to have support anywhere in $C$ at later steps.

The initial estimates follow from [(R19)](thm-small-gcd-power.md) and [(Q3)](thm-cycle-densities.md). Given the
current $z$, take $v$ as in [(R11)](thm-period-isolation.md) and put $Z=zM_v$,
$Z_i=Z|_{X_i}$, extending restrictions by zero. In particular
$$
       \|Z_i\|_1\le\|z\|_1 l_i n^{-1+\theta-a_i+o(1)},\qquad
       \|Z|_L\|_1\le\|z\|_1 n^{-b+\theta+o(1)}.                     \tag{R22}
$$
For $x=0,\ldots,l_i-1$ on $X_i$, $i\in I$, we will obtain
$$
 Z_i M_{g^{l_i-x}} f_i
       =\beta^{\mathsf T}d_{i,x}+e_i(x)+O(n^{-c}),\qquad
 \sum_{x=0}^{l_i-1}|e_i(x)|\le \|z\|_1 n^{-b+\theta+2\sigma+o(1)}     \tag{R23}
$$
for a fixed $c>0$ and integral columns $d_{i,x}$ of norm
$n^{o(1)}$. The first error is estimated by its sum over the
cycle and the second uniformly at each point.

Apply [(R13)](thm-period-isolation.md) to $s\mapsto Z M_{g^{s+l_i-x}} f_i$ using the
factors indexed by $I\setminus\{i\}$ and independent $r_j$
through $\lfloor n^{1-2\theta}\rfloor$. The empty product
is the identity. All other cycles in $I$ cancel. The expected
sum of the absolute contributions of $X_i$ from nonempty
subsets of shifts is bounded by
$$
           n^{-b+\theta+o(1)}(n^{b-\eta}+O(n^{2\theta})),
$$
by the residue estimate in [(R13)](thm-period-isolation.md), (R21), (R22) and the
current bound on $\|z\|_1$. This is polynomially small.

For $j\in J$ with $\xi_j<1$, all contributions vanish by
(R21). For $j\in J$ with $\xi_j=1$ and any fixed shift $s$
we have
$$
 \begin{split}
   \sum_{x=0}^{l_i-1}|Z_j M_{g^{s+l_i-x}} f_i|
       &\le (1+l_i/l_j)\|Z_j\|_1\,\mathbf1_{X_j}f_i\\
       &\le \|z\|_1 n^{-b+\theta+2\sigma+o(1)} .
 \end{split}                                                        \tag{R24}
$$
Indeed $a_j=b_j\ge b$ here. Sum this over all subsets of
shifts, including the empty one, and take expectations with
the same distribution of shifts at every $x$. For each $x$
separately choose the shifts making both the absolute sum from
the nonempty shifts on $X_i$ and the absolute sum from $J$
at most three times their respective expectations at that $x$.
Zero expectations require equality. The total bound from
(R24) still holds up to a constant. Apply [(R10)](thm-period-isolation.md) to the
chosen terms, absorbing $M$ into the first entry of $\beta$.
Moving the signed contribution from $J$ to the other side
gives precisely (R23).

## Iterating on all cyclic points

Set $P_i=\sum_{a\in X_i} f_i(a)M_{g^{l_i-a}}$, and let $D_i$
have columns $d_{i,x}$ on $X_i$ and zero elsewhere. Extend
$e_i$ by zero in the same way. By the convolution in [(K7)](thm-two-directed-cycles.md),
for any test column $u=u_{w,F}$,
$$
  Z_iP_i u
    =\sum_{x\in X_i}u(x)Z_i M_{g^{l_i-x}} f_i
    =\beta^{\mathsf T}D_i u+e_i u+O(n^{-c+o(1)}).
$$
Both the error estimate and $\|D_i u\|_1\le n^{o(1)}$
follow from [(Q3)](thm-cycle-densities.md). The choices in (R23) have now been fixed
independently of $u$. Put $P=\prod_{i\in I}P_i$ and
$P_{\hat i}=\prod_{i'\in I\setminus\{i\}}P_{i'}$.
In place of [(R17)](thm-period-isolation.md) use
$$
 \begin{split}
    z'&=(Z|_L)P+\sum_{i\in I} e_i P_{\hat i},\\
    M'&=M\prod_{i\in I}m_i,\qquad
    A'=A M_v P-\sum_{i\in I}D_i P_{\hat i}.
 \end{split}                                                        \tag{R25}
$$
Thus $\|z'\|_1\le\|z\|_1 n^{-b+\theta+2\sigma+o(1)}$, since
the polynomials have subpower coefficient norm. The new error
exponent can again be half the smaller of $c$ and the previous
one. All terms fit in $6N$ additional letters per round by
(R21) and the choice of shifts. A fixed number of rounds
greater than $2/(b-\theta-2\sigma)$ makes the residual
polynomially small, and the minors after [(R17)](thm-period-isolation.md) give the
contradiction using any one target. $\square$

**Corollary.** Fix $k$ and $\tau>0$. There is $\epsilon>0$
such that [(R18)](thm-small-gcd-power.md) holds for all large $n$ if a word of length
at most $n^\epsilon$ has at most $k$ cycles and the lengths of
any two distinct cycles of size at least $n^{1-\tau}$ have
gcd at most $n^\epsilon$. This includes a word with at most
one such long cycle. In a sequence of failures with
$\epsilon\downarrow0$, each cycle selected by (R20) on the
sink component has length $n^{1-o(1)}$ in the original size,
since the sink itself has that size. This contradicts the
assumed gcd bound.
