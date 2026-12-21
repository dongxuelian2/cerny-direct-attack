---
id: T-PERIOD-ISOLATION
status: proved
statement: "For fixed k,d, complete synchronizing automata admitting a word of length ≤d with at most k cycles and every pair of distinct cycle lengths (including repeated values) having gcd n^o(1) satisfy rt=o(n³)."
requires: [T-CYCLE-DENSITIES, T-LIGHT-EXCLUSION, T-TWO-DIRECTED-CYCLES]
---

# Subcubic reset for a fixed number of cycles with small common divisors

[Route](main-phases.md) · Uses [T-CYCLE-DENSITIES](thm-cycle-densities.md), [T-LIGHT-EXCLUSION](thm-light-exclusion.md), [T-TWO-DIRECTED-CYCLES](thm-two-directed-cycles.md)

<a id="global-iterated-isolation"></a>

**Theorem XXXVI.** Fix $k,d$. For any sequence of complete
synchronizing automata with a word $g$ of length at most $d$ and
at most $k$ cycles, let $l_i$ be the lengths of those cycles.
If
$$
           \max_{i\ne j}\gcd(l_i,l_j)\le n^{o(1)},                  \tag{R8}
$$
then $\operatorname{rt}=o(n^3)$. Use one for the maximum over
an empty list. The trees and the other letters are arbitrary.

Here is the more general criterion proved below. In the setting
of [Theorem XXXII](thm-cycle-densities.md) write $a_*=\min_{j\in J_0}a_j$.
Suppose $I_0$ has a partition into groups $G$ such that

* within each $G$ the count rows on words of length at most $n$
  are independent,
* for some fixed $0<\eta<a_*$ we have
  $$
          \gcd(l_i,l_j)\le n^{a_*-\eta}
                      \quad(i\in G,\ j\notin G).                    \tag{R9}
  $$

Then positive cubic delay is impossible. In (R9) the outside
indices include $J_0$. For (R8) take singleton groups, since
each count row is nonzero by strong connectivity. As in Theorem
XXIII the sink reduction preserves the hypotheses on any
putative positive cubic subsequence. The sink has linear size
there by the pair bound, and its cycles are a subset of the
original list.

The proof transports a signed residual row repeatedly. The
reading of each group after transport can be recovered to
polynomial accuracy by an integer combination of readings of
the whole row. The combinations can depend on the test. We
use them on **fixed reference columns** to obtain a single
linear functional that works on all the variable columns.

## The induction statement

*Proof.* Normalize the densities on $H=\bigcup_{i\in I_0}X_i$
by $m$ and write $\beta=(1,(\rho_i/m)_{i\in I_0})^{\mathsf T}$.
Put $L=C\setminus H$. Fix $0<\theta<\eta/4$ and
$N=\lceil n^{2-\theta}\rceil$. Use the following data.

1. A signed row $z$ on $L$, extended by zero to $C$, with
   $\|z\|_1\le n^{1-a_*+o(1)}$.
2. A nonzero integer $M$ of magnitude at most $n^{o(1)}$ and
   an integral matrix $A$ with one row per entry of $\beta$
   and columns indexed by $C$. On all tests in the current
   length window we require
   $$
      \|A u_w\|_1\le n^{o(1)},\qquad
      z u_w=M+\beta^{\mathsf T} A u_w+O(n^{-\delta})                \tag{R10}
   $$
   for some fixed $\delta>0$.

Initially take $z=y|_L/m$, $M=1$, and rows $0$ and
$-\mathbf1_{X_i}$ for $A$. The estimates follow from [(N1)](thm-moving-levels.md),
[(Q2)](thm-cycle-densities.md) and [(Q3)](thm-cycle-densities.md) on any fixed multiple of the budget $N$.
Each round will reduce the mass bound by a factor
$n^{-a_*+\theta+o(1)}$, keeping (R10) with a possibly smaller
positive exponent. A round consumes at most a fixed multiple
of $N$ from the window.

## The separated readings

Use [(Q6)](thm-cycle-densities.md) on the entrywise absolute value of $z$. It gives
a word $v$ of length at most $2N$ for large $n$. Write
$Z=zM_v$ and $Z_G$ for its restriction to the union of the
cycles in $G$, extended by zero. We have
$$
 \begin{aligned}
   \|Z|_{X_i}\|_1
     &\le \|z\|_1 l_i n^{-1+\theta-a_i+o(1)},\\
   \|Z|_L\|_1&\le \|z\|_1 n^{-a_*+\theta+o(1)} .                     \tag{R11}
 \end{aligned}
$$
A zero row already gives the final step below.

For every test $u_t$ with $|t|=O(n)$ and every group $G$
there is an integral column $b_{G,t}$, of norm $n^{o(1)}$,
such that for a common $\delta_1>0$
$$
                        Z_G u_t=\beta^{\mathsf T}b_{G,t}
                                               +O(n^{-\delta_1}).   \tag{R12}
$$
Indeed write $f(s)=Z M_{g^s}u_t$ and $T$ for the forward shift
in $s$. Take independent $r_j$ uniform on
$\{1,\ldots,\lfloor n^{1-\theta}\rfloor\}$ for $j\notin G$.
In
$$
                    \left[\prod_{j\notin G}
                           (1-T^{r_j l_j}) f\right]\!(0)            \tag{R13}
$$
all contributions from outside $G$ cancel by periodicity.
Inside $G$ the term with no shifts is $Z_G u_t$. In any other
term fix one included $j$ and condition on all the other
choices. For $i\in G$ the probability of a prescribed residue
of the total shift modulo $l_i$ is at most
$$
                \frac{\gcd(l_i,l_j)}{l_i}+O(n^{-1+\theta}).
$$
The test on $X_i$ has $n^{o(1)}$ points by [(Q3)](thm-cycle-densities.md). Thus by
(R9) and (R11) the expectation of the absolute contribution
from that cycle is at most
$$
       n^{-a_*+\theta+o(1)}
                     \big(n^{a_*-\eta}+O(n^\theta)\big).
$$
This is polynomially small. Fix choices making the sum of all
these absolute contributions at most its expectation.
Apply (R10) to each $v g^s t$ in (R13). The constant $M$ is
itself an integral multiple of the first entry of $\beta$.
There are at most $2^k$ terms, all with $s\le N$. This proves
(R12). The choices need work for just the indicated reference
and group.

## Removing one group without changing the others

For each group use [(L7)](thm-light-exclusion.md) on tests through length $n$, pivoting
on its cycles alone. Acting on a general column $u_w$, the
result is zero on the group and has the form
$$
       P_G u_w+\sum_s u_s \lambda_{G,s} u_w,\qquad
       P_G=\sum_j c_{G,j} M_{g^j},\qquad
       m_G=\sum_j c_{G,j}\ne0 .                                    \tag{R14}
$$
Here all the coefficients and rows $\lambda_{G,s}$ are integral,
$|s|=O(n)$, $j=O(n)$, and on all tests up to any fixed multiple
of $N$,
$$
            \sum_j|c_{G,j}|+\sum_s|\lambda_{G,s}u_w|
                                                   \le n^{o(1)} .   \tag{R15}
$$
To see this decomposition, keep the first sum in [(L7)](thm-light-exclusion.md) as a
polynomial in the shift acting on the preceding variable term.
Its value at one multiplies the preceding value by the nonzero
pivot count. The second sum uses a fixed pivot column expressed
in shifted references, with multipliers linear in $u_w$.
The same applies to the previous reference terms in the first
sum. The absolute sum on the pivot cycle of an expression
of norm $B$ is at most $n^{o(1)}B$ by [(Q3)](thm-cycle-densities.md). Thus the bound
$2KB^2$ following [(L7)](thm-light-exclusion.md), with $K=n^{o(1)}$, proves (R15) after
a bounded number of steps. The reference lengths increase by
at most $n|g|$ at each step. Independence within the group
supplies all pivots.

By (R12) on the fixed references, (R14) gives an integral
matrix $A_G$ such that
$$
 \begin{split}
           Z_G P_G u_w &=\beta^{\mathsf T} A_G u_w
                                            +O(n^{-\delta_1+o(1)}),\\
           A_G&=-\sum_s b_{G,s}\lambda_{G,s},\qquad
           \|A_G u_w\|_1\le n^{o(1)} .
 \end{split}                                                        \tag{R16}
$$
Only the polynomial $P_G$ will be applied to the other groups.
The reference correction goes into the matrix of coefficients.
In particular its possibly large support in $L$ costs nothing
in the new bound on the residual mass.

## Closing the iteration

The polynomials in (R14) commute. Set $P=\prod_G P_G$ and
$P_{\hat G}=\prod_{G'\ne G}P_{G'}$. Apply (R10) to the
expression $M_v P u_w$ and subtract (R16) applied to
$P_{\hat G} u_w$ for each $G$. This gives exactly the next
instance of (R10), with data
$$
       z'=(Z|_L) P,\qquad M'=M\prod_G m_G,\qquad
       A'=A M_v P-\sum_G A_G P_{\hat G}.                            \tag{R17}
$$
The norm estimates follow by expanding the polynomials, using
(R15) and (R16). The new positive error exponent can be taken
as half the smaller of $\delta$ and $\delta_1$. Each summand
of $P$ permutes $L$ apart from its scalar coefficient, so
(R11) proves the claimed decrease of $\|z\|_1$.
All applications fit if a round reduces the window by
$(4+2d)N$, since the shifts in (R13) use at most $dN$ letters
and the fixed number of shifts in the polynomials costs $O(n)$.

Start with window $(1+(4+2d)r)N$ for a fixed integer
$r>2/(a_*-\theta)$. After at most $r$ rounds the residual
has polynomially small norm. Thus for every $|w|\le n$,
the integer row of values constantly equal to $-M$ is within
a polynomially small error, entrywise, of the combination of
the integer rows $A u_w$ with coefficients $\beta$.
All entries are bounded by $n^{o(1)}$. As in [(P6)](thm-three-directed-cycles.md), every
minor testing an increase of rank vanishes, since its size is
bounded and its absolute value is less than one. Hence an exact
linear combination gives the constant $-M\ne0$, contradicting
the [incidence lemma](lem-incidence.md). $\square$
