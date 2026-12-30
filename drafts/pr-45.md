# Transport of merging times and simultaneous tests at two rank scales

## Question and scope

Can one prove a uniform reset bound $o(n^3)$ for complete synchronizing
automata? This draft concerns the [subcubic problem](../research/main-subcubic.md).
All alphabets are finite and unrestricted. The finite arguments assume
strong connectivity, as permitted by the
[sink reduction](../research/def-reset-profile.md).

**Research draft.** The unrestricted bound remains open.
For the rank comparison, read (2) and then
[Sections 44–46](#44-one-row-for-two-different-prices).
On an extracted sequence with positive limiting cubic
reset ratio, let $\alpha$ be the minimum limiting density
at subcubic lengths and $b_*$ the infimum at fixed linear
multiples. If $b_*<4\alpha$, a subcubic image of density
$2\alpha$ cannot lose only $o(n)$ points under **every**
return in (282). The same argument transports three-point
tests when the density is $3\alpha$. The claims use the
linked research drafts pending their review.

Other entries into the proof are the
[finite fibre comparison](#1-the-finite-comparison),
[matching with a prescribed trajectory](#16-prescribing-a-trajectory-inside-the-factorization),
[the sharp rate](#23-the-rate-on-one-word-and-on-every-interval-of-a-concatenation),
[the two-centre argument](#32-two-centres-suffice-for-a-partition)
and [the cost of concentrating mass](#42-how-long-does-it-take-to-concentrate-a-unit-of-mass).

Two ingredients motivate the choice of what to transport.

* In [PR 43, Sections 2 and 22](https://github.com/dongxuelian2/cerny-direct-attack/blob/daa57fbc47fcd298e484ed195c115c6defb89084/drafts/pr-43.md)
  a row of masses travels with a distinguished state. Fibres of terminal
  words serve as tests. For the moving state the tests can depend on the
  destination.
* In [PR 44, the band argument](https://github.com/dongxuelian2/cerny-direct-attack/blob/3837409a21b4c87e7719b506b29c9afba7c62197/research/lem-rooted-bands.md)
  the full pair merging times are sorted and compared in both directions.
  An inverse comparison is available on the common part of the minimum
  images.

Here we take one maximum per terminal fibre. Prepending a word pulls
each fibre back to one set, possibly empty. The maximum on this set is
controlled in one direction by the triangle inequality for word lengths.
Minimizing a sum of the maxima with a length charge controls the other
direction. The same terminal word works at every cut of every path
ending at a prescribed state.

## 1. The finite comparison

Use right actions. Write $r_y=|Qy|$ and let $\mu(i,j)$ be the minimum
length of a word merging $i,j$, with zero diagonal. Thus
$$
              \mu(iw,jw)\ge \mu(i,j)-|w|.                    \tag{1}
$$
Fix $b>0$, put $h_y=b|y|$, and choose $u$ minimizing $r_y+h_y$.
Write $Z=Qu$, $R=|Z|$, $e=h_u$. Direct comparison with $y$ and
$uy$ gives
$$
             r_y\ge R+e-h_y,\qquad |Zy|\ge R-h_y.            \tag{2}
$$
In particular every word of length less than $1/b$ acts injectively
on $Z$.

Let $\Delta$ be the directed state diameter. Take $H>0$ with
$b(H+\Delta)<1$. For a distinguished state $p$ and a terminal word $y$
define
$$
 a_p(i)=\min(1,\mu(p,i)/H),\qquad
 m_p(y,j)=\max_{iy=j} a_p(i)\quad(j\in Qy).
$$
Use the following convention for the contribution of an output $j$.
$$
 c_p(y,j)=
 \begin{cases}
  1+m_p(y,j),& j\in Qy,\\
  0,&j\notin Qy .
 \end{cases}
$$
Losing an output costs at least one, including when its only input was
$p$. Define
$$
 B_p(y)=\sum_{j\in Q} c_p(y,j)+4h_y,\qquad
 B_p=\min_y B_p(y).
                                                               \tag{3}
$$
Choose a minimizer $y_p$ for each $p$ independently. All minima exist
by taking shortest representatives of transformations.

**Theorem 1.** Put $D=8(e+1)$ and $\Lambda=4b+D/H$.
Every minimizer $y=y_p$ satisfies
$$
 h_y\le(3e+1+b\Delta)/2,\qquad |r_y-R|\le D.
                                                               \tag{4}
$$
Take any path $p_i=p_{i-1}w_i$, $1\le i\le l$, with $p_l=p$.
Use $L=\sum_i|w_i|$ and the actual suffixes
$s_i=w_{i+1}\cdots w_l y$. If $bL\le 1$, then
$$
 \begin{split}
  &|\{j\in Qs_i:m_{p_i}(s_i,j)<1\}|\le D\quad(0\le i\le l),\\
  &\sum_{j\in Q}\sum_{i=1}^l
      |c_{p_i}(s_i,j)-c_{p_{i-1}}(s_{i-1},j)|
          \le 2\Lambda(L+\Delta).                              \tag{5}
 \end{split}
$$
The cuts may be made after every letter. No hypotheses on the
individual letter ranks enter the bound.

**Proof.** For any $q,s$ choose a route $v$ of length at most $\Delta$
from a member of $Z$ to $q$. Every point of $Zv$ other than $q$
has distance greater than $H$ from $q$, by (2). At least
$|Zvs|-1$ outputs under $s$ therefore have maximum one. In particular
$$
       |\{j\in Qs:m_q(s,j)=1\}|\ge R-1-b\Delta-h_s.               \tag{6}
$$
Using (2) as well gives
$$
  2R+e-1-b\Delta+2h_y\le B_p(y)\le B_p(u)\le 2R+4e .
$$
This proves the length estimate. Retaining $r_y$ instead of its lower
bound gives $r_y\le R+4e+1+b\Delta-3h_y$. This and (2) prove the
rank estimate. Since $r_{s_i}\le r_y$ and $h_{s_i}\le h_y+1$,
subtracting (6) from the upper bound for $r_y$ proves the first
line of (5).

Write $c_i(j)=c_{p_i}(s_i,j)$. If $c_{i-1}(j)>0$, an input attaining
its maximum travels under $w_i$ into the fibre for $c_i(j)$.
By (1), $c_{i-1}(j)-c_i(j)\le |w_i|/H$. A positive decrease requires
$c_i(j)$ strictly between zero and two. Hence all the decreases
together have sum at most $DL/H$.

For any route $g$ from $q$ to $p$ of length at most $\Delta$, the
same one-step bound with terminal $y_p$ gives
$$
              B_q\le B_q(gy_p)\le B_p+\Lambda\Delta.
$$
Reversing the roles of the two states gives $|B_q-B_p|\le\Lambda\Delta$.
Consequently the signed total increase along the path satisfies
$$
    \sum_j (c_l(j)-c_0(j))
      = B_p-B_{p_0}(s_0)+4bL
      \le \Lambda\Delta+4bL .
$$
Adding twice the sum of the decreases proves (5). $\square$

## 2. Actual trajectories and all incoming words

**Corollary 2.** In Theorem 1 put $\epsilon=2\Lambda(L+\Delta)$
and suppose $\epsilon<1$ and $b(H+L+\Delta)<1$.
For every $j\in Qy_p$ there is one input
$i_j$ at time zero such that, writing $v_i=w_1\cdots w_i$ and
$v_0$ for the empty word,
$$
  i_jv_l y_p=j,\qquad
  \sum_{j\in Qy_p}\sum_{i=1}^l
  |a_{p_i}(i_j v_i)-a_{p_{i-1}}(i_j v_{i-1})|
                     \le 2\epsilon.                            \tag{7}
$$
All the $i_jv_i$ at any one cut are distinct. The terminal partition
is chosen before the path. The inputs realizing (7) may use the path.

Indeed (5) prevents losing even one output. In each initial fibre
choose $i_j$ maximizing the **untruncated** distance. This also maximizes
the truncated value. Along these trajectories the signed sum of the
changes is at most $\epsilon$, since their final values are at most
the terminal maxima. A trajectory initially at one can decrease even if
the corresponding fibre still has another maximizer. To account for this,
apply (6) at cut zero with threshold $H+L$.
At most $D$ chosen inputs have distance less than $H+L$,
by the same proof of (6) and (4). All the others stay at value one
throughout by (1). Thus the decreases total at most $DL/H$.
Adding twice this quantity proves (7). Distinct final outputs imply
distinctness at every earlier cut. $\square$

**Corollary 3.** Suppose along a strongly connected sequence that
$\operatorname{rt}\ge\tau n^3$ for some fixed $\tau>0$. Pass to the
extraction in [R-CUBIC-PRICE](../research/cor-cubic-price.md) and take
$b=P/n^2$ as there. Put $H=1/(3b)$. Then $R/n\to\alpha>0$, $e=o(n)$,
and every $p$ has one word $y_p$ with
$$
       |y_p|=o(n^3),\qquad |Qy_p|=(\alpha+o(1))n.
$$
For every prescribed $L=o(n^2/(1+e))$, the right sides of (5) and (7)
are $O((1+e)(L+n)/n^2)=o(1)$, uniformly in the states and the paths.
This includes every fixed linear length. In particular,
$$
        Qw y_p=Qy_p\qquad (p\in Qw,\quad |w|\le L).            \tag{8}
$$
For all but at most $D$ terminal fibres, their portions at distance
at least $H/2$ from $p$ alone meet $Qw$ for every such $w$.

Indeed, choose any $p_0$ with $p_0w=p$ to apply (5) and (7).
For the last assertion discard precisely the fibres of terminal
maximum less than one. In every remaining fibre the final state in
(7) has value at least $1-3\epsilon$ by (5) and (7). $\square$

## 3. Removing the dependence on the initial length

In (5) the factor $1+e$ may be large. For short merging distances
one can replace it by a constant. This also identifies the precise
cost of the only fibre which can have a low maximum. We use
[R-QUADRATIC-PROTECTION](../research/cor-quadratic-protection.md)
in the asymptotic application. We first give the finite argument.

Suppose $a\in Qv$ and
$$
        aw\notin (Qv\setminus\{a\})w\qquad(|w|\le B).
                                                               \tag{9}
$$
Only separation is needed here. Put $C=Qv\setminus\{a\}$ and define
$$
 J(S)=\min_z (|Sz|+h_z),\qquad A=J(Q)=R+e,\qquad
 d=A-J(C),\qquad \eta=b(|v|+\Delta).
$$
For every $S,w$ we have $J(Sw)\ge J(S)-h_w$, by concatenation.
The function $J$ is monotone and increases by at most one on adjoining
one state. Consequently
$$
                     0\le d\le 1+h_v.                          \tag{10}
$$

**Lemma 4.** For $x\in Qs$ and $t\ge0$ put
$N_t(x)=\{i:\mu(x,i)\le t\}$. If $\Delta+|s|+t\le B$, then
$$
             J(Qs\setminus N_t(x))\ge A-d-b(\Delta+|s|).
                                                               \tag{11}
$$
If also $x$ stays separate from $Qs\setminus\{x\}$ through
$\Delta+|v|$ letters, then
$$
              J(Qs\setminus\{x\})\le A-d+\eta .               \tag{12}
$$

Choose $g$ of length at most $\Delta$ taking $a$ to a preimage of
$x$ under $s$. By (9), $Cgs\subseteq Qs\setminus N_t(x)$, giving
(11). For (12), take a route $f$ from $x$ to a preimage of $a$
under $v$. Then $(Qs\setminus\{x\})fv\subseteq C$. $\square$

This comparison works with any monotone function satisfying the
concatenation inequality. In particular it works with reset time
times $b$. The two transfers move a whole set with one point deleted.
They need no inverse transformation.

### 3.1. The cost of a fibre near the distinguished point

Put $\xi_y=r_y+h_y-A$. For any $q$ and $y$ write
$$
            m(q,y)=\max_{iy=qy}a_q(i).
$$
Assume $H+\Delta\le B$. If any nonempty fibre of $y$ lies wholly
within distance $H$ of $q$, then $Cg$ misses that fibre for $g$
taking $a$ to $q$ in at most $\Delta$ letters. Thus the number
of such fibres is at most
$$
                    d+\xi_y+b\Delta .                         \tag{13}
$$
Indeed $A-d=J(C)\le |Cgy|+h_g+h_y$. Any such fibre not containing
$q$ is even missed by $Qvg$. The number of these latter fibres
is at most $\xi_y+\eta$, by comparing $vgy$ to the optimum on $Q$.

**Theorem 5.** Suppose $0<\lambda\le1$, and put
$$
            W_q(\lambda)=\min_y\{\xi_y+\lambda m(q,y)\}.
$$
Then, simultaneously for every $q$,
$$
 \begin{split}
 \min(\lambda,1-d-b\Delta)
     &\le W_q(\lambda)\\
     &\le \min\left(\lambda,\ 1-d+\eta+
                            \lambda (|v|+\Delta)/H\right).     \tag{14}
 \end{split}
$$
Consequently the drop in priced rank on passing from $Q$ to $C$
determines the comparison for every reference state.

For the lower bound, $m(q,y)=1$ costs at least $\lambda$ and
$m(q,y)<1$ costs at least $1-d-b\Delta$ by (13). Using $u$ gives
the first upper bound. For the second, take $z$ attaining $J(C)$,
take $f$ as in (12) with $x=q$, and use $y=fvz$. If $az\notin Cz$
then $r_y\le |Cz|+1$ and every input reaching $qy$ already meets
$q$ under $fv$. This gives the second upper bound.

If $az\in Cz$, then
$A\le r_{vz}+h_v+h_z=A-d+h_v$, so $d\le h_v$. For $0<\lambda\le1$
the bound from $u$ then suffices. $\square$

### 3.2. A bound independent of $e$

Take $0<\lambda<1$ and a minimizer $z_p$ of (14) at each $p$.
The role of $\lambda$ is to leave a positive margin for rank.
Write $L$ for the path length as in Theorem 1.

**Theorem 6.** Suppose
$$
              \lambda+\eta+bL<1,\qquad H+\Delta\le B.
$$
For every path ending at $p$, the suffixes $s_i=w_{i+1}\cdots w_l z_p$
satisfy $Qs_i=Qz_p$. Every maximum is one except possibly at
$j_*=pz_p$, and
$$
       \sum_j\sum_{i=1}^l |c_{p_i}(s_i,j)-c_{p_{i-1}}(s_{i-1},j)|
           \le \left(\frac b\lambda+\frac2H\right)(L+\Delta).
                                                               \tag{15}
$$

First $\xi_{z_p}\le\lambda$ by comparison with $u$. Prepending any
of the suffixes of the path loses at most $\lambda+bL$ outputs, by
optimality of $A$. The loss is an integer, so it vanishes. Also
$\xi_{s_i}\le\lambda+bL$. The estimate following (13) now excludes a
low fibre missing $p_i$, and $p_i s_i=j_*$ at every cut.

Write $m_i=m(p_i,s_i)$. From (1), $m_{i-1}\le m_i+|w_i|/H$.
On a route $g$ from $q$ to $p$, comparison with $gz_p$ gives
$$
     W_q(\lambda)\le W_p(\lambda)+(b+\lambda/H)|g|.
$$
Use a reverse route to bound $W_p(\lambda)-W_{p_0}(\lambda)$.
Comparing the minimum at $p_0$ to $s_0$ then gives
$$
       \lambda(m_l-m_0)\le (b+\lambda/H)\Delta+bL .
$$
The total decrease of the $m_i$ is at most $L/H$. This proves
(15). $\square$

The comparison has two limiting cases. Under the hypotheses of
Corollary 3 take (9) with $|v|=o(n^2)$ and $B=\sigma n^2$ for
fixed $\sigma>0$. In this section take $H=\sigma n^2/2$ and pass
to a limit $d\to d_*\in[0,1]$. For each fixed $0<\lambda<1$,
$$
          W_q(\lambda)=\min(\lambda,1-d_*)+o(1)
$$
uniformly in $q$. The following conclusions hold for every minimizer.

* If $\lambda<1-d_*$, then $m(q,z_q)=1$ exactly and
  $\xi_{z_q}=0$ eventually, by (13).
* If $\lambda>1-d_*$, then $m(q,z_q)=o(1)$ and
  $\xi_{z_q}=1-d_*+o(1)$, by (13) and (14).

At equality (14) does not choose a case. In all cases (15) is
$o(1)$ through every subquadratic path.

## 4. A consequence for every fibre of a near minimizer

Keep the fixed price and the extraction of Section 3. The number $d_*$
is independent of the chosen protected output, provided its selecting
word has subquadratic length and its separation time is bounded below
by a fixed positive multiple of $n^2$. Apply (11) with $t=0$ and
(12) to compare any two choices. Both transfer costs tend to zero.

The following gives a characterization using the original, unweighted
rank objective. No choice of a penalty parameter $\lambda$ is needed.

**Theorem 7.** Exactly one of the following cases holds on the extraction.

1. If $d_*<1$, there exist constants $\gamma,\kappa>0$ such that
   for every $y$ with $\xi_y\le\kappa$, every $|w|\le\gamma n^2$
   and every fibre $F$ of $y$, the trace $Qw\cap F$ is nonempty.
   **Each** $q\in Qw\cap F$ has a partner $j\in Qw\cap F$ with
   $\mu(q,j)>\gamma n^2$. In particular
   $|Qw|\ge 2r_y$. This applies to every minimizer $u$ in (2).
2. If $d_*=1$, there is **one** near minimizer $y_0$ with
   $\xi_{y_0}=o(1)$ having $P=v^{-1}\{a\}$ as a whole fibre.
   For every $s$ of subquadratic length and every $x\in Qs$
   separate from $Qs\setminus\{x\}$ through $|v|+\Delta$ letters,
   the set $s^{-1}\{x\}$ is a whole fibre of a word $y$ with
   $\xi_y\le \xi_{y_0}+b(|s|+\Delta)$. The choice of $y$ can depend
   on $s,x$.

**Proof.** In the first case choose $\gamma,\kappa$ with
$2\gamma<\sigma$ and $P_{\rm cost}\gamma+\kappa<1-d_*$, where
$P_{\rm cost}=bn^2$ denotes the fixed price coefficient. For all
large $n$, $r_y-r_{wy}\le \xi_y+h_w<1$, so every trace is nonempty.
If a trace lies in $N_{\gamma n^2}(q)$ for some $q\in Qw$, then
$$
   A-d-b(\Delta+|w|)
       \le J(Qw\setminus N_{\gamma n^2}(q))
       \le r_y-1+h_y=A+\xi_y-1
$$
by (11). The strict choice of constants excludes this.

In the second case take $z$ attaining $J(C)$. Since $d>h_v$ eventually,
$az\notin Cz$, as in Theorem 5. Hence $y_0=vz$ has the stated fibre
and $\xi_{y_0}=1-d+h_v=o(1)$. Given $s,x$, use a route $f$ from $x$
to a preimage of $a$ under $v$. Then $sfy_0$ has the designated
fibre because $fv$ cannot merge $x$ with any other element of $Qs$.
Prepending $sf$ increases the excess by at most $h_{sf}$. $\square$

In particular, on any further extraction the existence of even one
near minimizer of excess $o(1)$ with a singleton trace on a
subquadratic image implies the second case. This implication does
not require that the original singleton be known to be protected.

The second case has a local converse. If $P$ itself is a whole fibre
of $y_0$ with $\xi_{y_0}=o(1)$, choose a route $g$ of length at most
$\Delta$ from $a$ to a preimage of $a$ under $v$. By (9), $Cg$ misses
$P$. Therefore $J(C)\le r_{y_0}-1+h_{y_0}+h_g$ and $d_*=1$.

## 5. An integer obtained by deleting several fibres

There can be exceptional singletons. To count them without assuming a
density, minimize the total number of representatives of $k$ different
outputs, with $k$ fixed **before** passing to the limit. In this section
all limits are on one further extraction. We do not assume a value of
$d_*$.

For integers $k\ge1$, $j\ge0$ let $E_n(k,j)$ be the infimum, truncated
above at one, of
$$
       \xi_y+h_s,\qquad
       \sum_{F\in\mathcal H}|Qs\cap F|\le j,                    \tag{16}
$$
over all words $s,y$ and all families $\mathcal H$ of $k$ different
nonempty fibres of $y$. The empty infimum is assigned value one. Take
limits for all $k,j$, and put
$$
       M_k=\min\{j:\lim E_n(k,j)=0\}.
$$
Equivalently $M_k$ is the least total attainable with excess $o(1)$
and selecting word of length $o(n^2)$. The limit in (16) also gives
a **positive constant** lower bound on the cost of a smaller total for
each fixed $k$.

**Theorem 8.** There exist integers
$1\le m\le \lfloor1/\alpha\rfloor$, $D_0\ge0$ and $k_0>D_0+1$
such that
$$
                  M_k=mk-D_0\qquad(k\ge k_0).                  \tag{17}
$$
There is a constant $\zeta>0$ such that, for all large $n$,
simultaneously for every $\xi_y+h_s\le\zeta$ and every $k\ge k_0$
up to $r_y$, every choice of $k$ different fibres satisfies
$$
      \sum_{F\in\mathcal H}|Qs\cap F|\ge mk-D_0.
                                                               \tag{18}
$$
In particular $|Qs|\ge m r_y-D_0$. Also, writing
$D_1=\max_{1\le j\le k_0}(mj-M_j)$, we have
$$
   \sum_{F\text{ a fibre of }y} (m-|Qs\cap F|)_+\le D_1.       \tag{19}
$$
The right side improves to $D_0$ if at least $k_0$ traces have
size at most $m$. If $m=1$ then $d_*=1$. When $m>1$ the bound
permits a bounded number of exceptional singletons.

**Proof.** For $\xi_y+h_s<1$ no empty trace is possible, by comparing
$sy$ with the minimum $A$. Taking $s$ empty and the $k$ smallest
fibres of $u$ gives
$$
                   k\le M_k\le k/\alpha .
$$
For the upper bound their sum is at most $kn/R$, and the sums are
integers. Keeping the $j$ smallest of $k$ witnesses gives
$M_j/j\le M_k/k$ for $1\le j\le k$. Write $m$ for the limit of these
ratios. If $m$ were strictly between $a$ and $a+1$ for an integer $a$,
a family attaining $M_k$ would have at least
$k(1-m/(a+1))$ traces of size at most $a$. Taking $k$ sufficiently
large for each fixed $j$ gives $M_j\le aj$, a contradiction.

Choose $r$ with $M_r>(m-1)r$. Every family attaining $M_{k+1}$ for
$k+1\ge r$ contains a trace of size at least $m$, since otherwise
$r$ of its members contradict the choice of $r$. Removing the largest
one gives $M_{k+1}\ge M_k+m$. Thus the nonnegative integers $mk-M_k$
are eventually nonincreasing. They stabilize at $D_0$. Increase $k_0$
so that (17) holds and $k_0>D_0+1$.

For (18) take $\zeta<1$ strictly below all the positive limits of
$E_n(j,M_j-1)$ for $1\le j\le k_0$. The sum of the smallest $k_0$ traces is at
least $mk_0-D_0$. This already bounds the number of traces **below**
$m$ by $k_0-1$, since $k_0>D_0$. All further traces have size
at least $m$, proving (18). Applying the bound for $j$ equal
to the number below $m$ proves (19) when this number is positive.
If there are at least $k_0$ traces of size at most $m$, the smallest
$k_0$ capture the entire deficit with no offset from larger traces.
Finally $m=1$ implies $M_1=1$, so Theorem 7 applies. $\square$

### 5.1. Simultaneous protection at equality

**Theorem 9.** In the same extraction one can choose $s,y$ with
$\xi_y+h_s=o(1)$ and a number $k\to\infty$ of disjoint $m$-point
traces of fibres of $y$ on $Qs$. There is one constant $\beta>0$
such that every one of their $mk$ points $x$ satisfies
$$
     x\in Qrs,\qquad xt\notin (Qs\setminus\{x\})t
          \qquad (|r|,|t|\le\beta n^2).                        \tag{20}
$$
The same $s$ works for all these points, including the points in
different traces. In addition, for every $r$ with
$h_r\le\zeta/2$, all but at most $D_0$ fibres of $y$ meet $Qrs$
at least $m$ times. The same exceptional fibres work for every $r$.

**Proof.** For each fixed $j>k_0$ choose witnesses in (16) with total
$M_j$ and cost tending to zero. Eventually each of the $j$ traces
has size at most $m$. Otherwise discarding a largest trace would
contradict the lower bound $M_{j-1}$, by (17) and the positive
limit in (16) for one less. A slow diagonal choice gives $j\to\infty$
with these properties. Their total deficit is $D_0$ and at least
$j-D_0$ have size $m$.

For $h_r\le\zeta/2$ the $j$ traces can only shrink on $Qrs$.
By (18) their sum cannot decrease, so they persist in full.
By (19) in its stronger form, every other trace still has size
at least $m$. This proves the first assertion of (20) and
the assertion about the exceptional fibres.

For clarity, the separation implication used here is uniform in
the number of marked points. Choose $\lambda_0>0$ with
$\lambda_0<1$, $P\lambda_0<\min(1,\zeta/2)$, where $P=bn^2$.
The mass-$n$ row $(n/R)\mathbf1_Z$ has all entries bounded by
$2/\alpha$ through $H_0=\lfloor\lambda_0 n^2\rfloor$ by (2).
The fibre $s^{-1}\{x\}$ meets every image through $H_0$.
Apply [L-UNAVOIDABLE-MASS](../research/lem-unavoidable-mass.md) and
[T-PROTECTED-OUTPUT](../research/thm-protected-output.md).
In their notation $G$ is bounded by a constant depending only on
$\lambda_0,\alpha$, and the available length is at least $H_0/2$.
Thus (AA12) there and $|s|=o(n^2)$ give the second assertion in
(20), with a common positive $\beta$. $\square$

For $m=1$ this gives a characterization. There are unboundedly many
simultaneous singleton traces at vanishing cost if and only if $m=1$.
The forward implication follows by keeping any fixed number of them.
In contrast, Theorem 7 needs just one singleton for $d_*=1$.

### 5.2. Selection for different terminal words

**Proposition 10.** There are constants $\rho,\gamma>0$ and integers
$h_n\to\infty$ with the following property. Take an image $X=Qs$,
$|s|\le\rho n^2$, and finitely many lists of fibres, each list
coming from its own word $y$ of excess $\xi_y\le\zeta/4$.
Within a list use distinct fibres. Request at most $h_n$ fibres
in total. Then there is **one** $I\subseteq X$ on which all words
through $\gamma n^2$ act injectively, such that in each list
$\mathcal H$
$$
              \sum_{F\in\mathcal H}(m-|I\cap F|)_+\le D_1.       \tag{21}
$$
One arbitrary prescribed element of $X$ may be included in $I$.
If the list has at least $k_0$ fibres, then
$\sum_{F\in\mathcal H}|I\cap F|\ge m|\mathcal H|-D_0$.

**Proof.** Use (9) with $B=\sigma n^2$, $|v|=o(n^2)$, also requiring
$a\in Qrv$ through $B$. Set $l=|v|+\Delta$.
Choose $2\rho<\sigma/2$, $2P\rho<\zeta/2$ and
$(mk_0h_n+1)l\le\rho n^2$. Take $\gamma=\sigma/3$.

Start with the current suffix $d=s$ and no marked points. To mark
$x\in Qd$, prepend $vg$ with $g$ routing $a$ to a preimage of
$x$ under $d$. As long as the total length is at most $2\rho n^2$,
each previously marked point survives by the first part of
[R-QUADRATIC-PROTECTION](../research/cor-quadratic-protection.md).
The new point cannot meet any other member of the new image through
$\gamma n^2$ further letters, by (9) applied to $gd$ followed by
the continuation. Later prepends only shrink the image.

Mark the prescribed point first if there is one. For each requested
fibre $F$ in turn, mark points of $Qd\cap F$ until at least $mk_0$
are marked or no unmarked point there remains. This takes at most
$mk_0h_n+1$ operations. At the end let $I$ be the marked set. For
every requested fibre $|I\cap F|\ge\min(mk_0,|Qd\cap F|)$.
Apply (19) to each list. For the last assertion, the smallest $k_0$
counts on $I$ total at least $mk_0-D_0$. Indeed one count reaching
$mk_0$ suffices, and otherwise all these counts agree with those on
$Qd$, where (18) applies. All further counts are at least $m$.
$\square$


## 6. Where the next representative is forced

There is a single length controlling two estimates. At lengths much
smaller than this one, the price argument requires an additional
representative in almost every fibre. At a small fixed quadratic
length, the same length controls a rank gap in **points**, even when
the gap in density could vanish.

Let $G_t$ be the simple graph on $Q$ with edges $ij$ for
$0<\mu(i,j)\le t$. Use (9) with $|v|=o(n^2)$, $B=\sigma n^2$ and
$a\in Qrv$ for every $|r|\le B$. Fix small positive $\rho,\kappa$
with $4\rho<\sigma$, $4P\rho<\zeta$ and $4\kappa<\sigma$.
Put
$$
 I=n+\min\{|d|: G_{\kappa n^2}[Qd]\text{ has an isolated vertex}\}.
                                                               \tag{22}
$$
All the statements below are on the extraction of Theorem 8.

**Theorem 11.** We have $n=o(I)$ and $I=o(n^2)$. For some
$c_0,c_1,C>0$ and integer $K$ independent of $n$, for all
$\xi_y\le\zeta/4$ and $|s|\le c_0 n^2$,
$$
 \begin{split}
    |Qs| &\ge m r_y+c_1 n^2/I,\\
    |Qs| &\ge (m+1)r_y-Cn\left((n+|s|)/I\right)^{1/K}.          \tag{23}
 \end{split}
$$
In the second estimate the same error bounds the number of fibres
having at most $m$ representatives. In particular all images of
length $o(I)$ have rank at least $((m+1)\alpha-o(1))n$, and
$(m+1)\alpha\le 1$.

First recall the following implication from
[PR 42, Section 14](pr-42.md#14-which-vertices-have-a-partner).
For $p\in Qd$, $|v|+\Delta\le t$ and $|r|+|d|+\Delta\le B$,
$$
       p\text{ isolated in }G_t[Qd]\quad\Longrightarrow\quad
       p\in Qrd .                                             \tag{24}
$$
Route $p$ to a preimage of $a$ under $v$ by a word $g$ of length
at most $\Delta$. Some point of $Qrd$ maps to $a$ under $gv$.
It must be $p$ by isolation. Taking $v$ itself in (22) gives
$I=o(n^2)$. If $I=O(n)$ on a subsequence, (24) supplies a set
$d^{-1}\{p\}$ required through $B/2$ and coalesced in linear
length. This contradicts the second consequence in
[Su, Section 5](https://hexagonmath.org/pdf/2612.08625v1#page=5).
The independent image needed there is $Z$ from (2), through any
fixed quadratic window of coefficient below $1/P$. Thus $n=o(I)$.

Take $d$ attaining (22). Its fibre at $p$ is proper since
$|Qd|\ge R$ for large $n$ by (2). It is required through $B/2$.
Choose $c_0\le\rho$. Starting at $Qs$, make
$\lfloor \rho n^2/I\rfloor$ rank drops by
[L-DIAMETER-AVOIDANCE](../research/lem-diameter-avoidance.md)
with this fibre and diameter bound $|d|$. More explicitly, at each
step a word of length at most $n$ sends a count different from
one into the fibre. Zero is impossible by (24) and the total
length bound. Appending $d$ gives a drop. The final length is
at most $2\rho n^2$, so (18) bounds the final rank below by
$m r_y-D_0$. Here and below $r_y\ge k_0$ eventually, since
$r_y+h_y\le A+\zeta/4$ implies $r_y/n\to\alpha$ by the same
strict price comparison as in [R-CUBIC-PRICE](../research/cor-cubic-price.md).
As $n^2/I\to\infty$, this proves the first bound.

### 6.1. Counting neighbours on the other side

Write $X=Qs$ and
$$
      U=\bigcup_{|F\cap X|\le m}(F\cap X)
$$
where $F$ runs over the fibres of $y$. By (19)
$$
              |U\setminus Qrs|\le D_1\qquad (|r|\le\rho n^2).
                                                               \tag{25}
$$
Indeed each missing point here increases the deficit by one.
For **every** $x\in X$,
$$
              |N_{2\kappa n^2}(x)\cap(U\setminus\{x\})|\le D_1 .
                                                               \tag{26}
$$
Prepend $vg$ as in Proposition 10 to mark $x$. Its neighbours at
this time disappear by (9). This is a single prepend of length
$o(n^2)$, so (25) applies.

We include the needed lower bound on the other degrees from
[PR 42, Section 9](pr-42.md#9-counting-neighbours-by-deleting-candidates).
Choose a fixed $K>1/\alpha$. A smallest fibre of $u$, enlarged
to $K$ points, meets every image through $J=\lfloor n^2/(2P)\rfloor$
by (2). For $l\ge1$ suppose
$$
 (6l)^K(n+|s|)\le \min\{I-n-1,J,\lfloor\kappa n^2\rfloor\}.
                                                               \tag{27}
$$
Then every $x\in X$ has degree at least $l$ in
$G_{2\kappa n^2}[X]$.

Indeed, at level $i=K,\ldots,1$ take a set of size $i$ required
through $T_i=(6l)^i(n+|s|)$. If deleting one specified element
$p$ leaves a set required through $T_{i-1}$, descend. Otherwise
obtain a word $w$ of length at most $T_{i-1}$ meeting the set
just at $p$. This must happen at some level. Since $|w|<I-n$,
a second point $q$ of $Qw$ merges with $p$ within $\kappa n^2$.
For $\ell=2n+|w|$ we have $|s|+l\ell\le T_i$.
Thus $p\in Qszw$ whenever $|z|\le (l-1)\ell+\Delta$.

For completeness, suppose $x$ has fewer than $l$ neighbours.
At a current extension $b$ keep $xb$ and its different neighbours
in $Xb$ through $\kappa n^2+(l-j)\ell$ after $j$ steps. Initially
this horizon is at most $2\kappa n^2$. Each step costs at most
$\ell$ and decreases the horizon by $\ell$, so a new neighbour
must lift to a previous one. While the neighbour list is nonempty,
merge two members of the list together with the centre as an
allowed participant, if possible in $\ell$ letters. Otherwise use
[the two-prefix argument](../research/thm-one-remaining-output.md#two-prefixes-with-the-same-first-image)
on the centre and the list, with terminal $w,p$. Two words of
length at most $\ell$ ending in $w$ send the centre to the same
point and give opposite answers to whether the list hits $p$.
On the negative branch $p$ is nevertheless in the whole image
by the preceding presence bound. Thus it is too far from the
new centre to be a new neighbour. Take the positive branch to
lose a list member. Each step reduces the list, so it empties in
at most $l-1$ steps. Now route the centre to a preimage of $q$
under $w$ and append $w$. The guaranteed presence of $p$ and its
merger with $q$ contradict the empty list.

Sum (26) over $x\in X$ and use the lower bound at vertices of
$U$ to get $l|U|\le nD_1$. If $(I/(n+|s|))^{1/K}$ is sufficiently
large we may take $l$ a fixed positive fraction of this quantity,
rounding down, since $I=o(n^2)$. Otherwise $|U|\le n$ suffices.
No trace is empty. Thus at most $|U|$ traces have size at most
$m$, and the total rank is at least $(m+1)r_y-m|U|$.
This proves (23). $\square$

## 7. A common subspace with a length bound on the error

We now work with a longer intermediate image. The number of
representatives on it need not equal $m$ in Theorem 8. Here the
relevant integer is the ratio of two limiting ranks. The point of
using an average of quadratic forms is that we can use more and
more partitions **without multiplying the error by their number**.

Use the extraction of Corollary 3. Take a word $z$ and an integer
$T$ with
$$
 |z|=o(n^3),\qquad n^2=o(T),\qquad T=o(n^3),\qquad
 Y=Qz,\qquad \max_{|w|\le T}(|Y|-|Ywz|)=o(n).                    \tag{28}
$$
For instance take limits of minimum ranks divided by $n$ at
$jn^2 f(n)$ for each fixed integer $j\ge1$, where
$1\ll f(n)\ll n$. These limits decrease to a positive limit.
Take $j$ increasing sufficiently slowly, $T=\lfloor jn^2 f(n)\rfloor$
and $z$ attaining the minimum through $T$. The minimum ranks
at $T$ and $3T$ differ by $o(n)$, giving (28).

Take a further extraction so that $|Y|/R\to k$. By
[L-RANK-INTERSECTIONS](../research/lem-rank-intersections.md),
$k$ is a positive integer. Indeed use $\lfloor T/n\rfloor$
coupling steps there. The error from returning to $Y$ is $o(n)$
by (28), the uncovered term is $o(n)$, and the error in the
final rank is $o(n)$ by (2) for any intervening word of
subcubic length. Thus all but $o(n)$ fibres of $u$ have
$k$ preimages in $Y$ after any such word. The exceptional
cells together use $o(n)$ members of $Y$.

Put
$$
                 H_*=e+b(T+|z|),\qquad J(X)=\min_s(|Xs|+h_s).
$$

**Theorem 12.** There is one subspace $V\subseteq\mathbb R^Y$
of dimension $o(n)$ such that, simultaneously for **every**
$X\subseteq Y$,
$$
 \begin{split}
  (1-o(1))\operatorname{dist}_2^2
      \left(\mathbf1_X-k^{-1}\mathbf1_Y,V\right)
      &\le R-J(X)+H_*\\
      &\quad +(k-1)(|X|-J(X)+H_*).                              \tag{29}
 \end{split}
$$
In particular, for **every** word $w$, taking $X=Zwz$ gives
$$
   (1-o(1))\operatorname{dist}_2^2
      \left(\mathbf1_{Zwz}-k^{-1}\mathbf1_Y,V\right)
               \le k\left(e+b(T+2|z|+|w|)\right).                \tag{30}
$$
The factors $1-o(1)$ are uniform. In particular there is no
additive $o(n)$ on the right sides.

### 7.1. Recovering a point from many different sets

We use the following input from
[PR 43, Sections 28.5 and 29.2](https://github.com/dongxuelian2/cerny-direct-attack/blob/daa57fbc47fcd298e484ed195c115c6defb89084/drafts/pr-43.md#292-many-disjoint-ways-of-reading-a-point).
Under (28) we can choose $j\to\infty$ words $v_i$, $|v_i|\le T$,
so that, except at $o(n)$ points $q\in Y$, the cells containing $q$
in the partitions of $Y$ induced by
$$
                           t_i=v_i z u
$$
have size $k$ and are disjoint outside $q$. We recall the reduction
to the matching assertion there. At each fixed step take the graph
of pairs in the earlier size-$k$ cells. Its degree is bounded.
Use the bounded-degree version of Corollary 47 of PR 43 with
the target graph of pairs in size-$k$ cells for $u$ on $Y$.
The image under the new $v_i z$ of only $o(n)$ old edges
belongs to this graph. Only $o(n)$ inputs on $Y$ can be in
nontrivial fibres of this return by (28). The same bound therefore
holds for inputs going to exceptional cells on the target side.
Together with the size count after (28) these are all the exclusions
at this step. After any fixed number of steps their union has
size $o(n)$. Use a slow diagonal choice. This is the only use of
the pair dispersion result in (29).

For each $i$ form a positive semidefinite matrix on $Y$ and
take its average as follows.
$$
      G_i=\sum_{\substack{D\text{ a cell of }t_i\text{ on }Y\\ |D|=k}}
                    \mathbf1_D\mathbf1_D^{\mathsf T},
               \qquad G=\frac1j\sum_{i=1}^j G_i.
$$
Here indicators are columns. At a good point the row of $G$
has diagonal one and $j(k-1)$ different off-diagonal entries
$1/j$. On each exceptional row the sum is at most $k$.
Consequently
$$
               \|G-\mathrm{Id}\|_{\rm F}^2
                   \le |Y|(k-1)/j+o(n)=o(n).                    \tag{31}
$$
Choose $\epsilon_n\downarrow0$ slowly enough that the left side
is $o(\epsilon_n^2 n)$. The spectral subspace $V$ of $G$ for
eigenvalues below $1-\epsilon_n$ has dimension $o(n)$ and
$$
             (1-\epsilon_n)\operatorname{dist}_2^2(f,V)
                        \le f^{\mathsf T}Gf                       \tag{32}
$$
for every $f$.

### 7.2. Paying for each error only once

For $f=\mathbf1_X-k^{-1}\mathbf1_Y$, a size-$k$ cell contributes
$(|D\cap X|-1)^2$ to $f^{\mathsf T}G_i f$. Empty intersections
cost one each. A nonempty one with $l$ inputs costs at most
$(k-1)(l-1)$. The number empty is at most $R-|Xt_i|$.
The sum of the excesses is at most $|X|-|Xt_i|$. Since
$|Xt_i|\ge J(X)-H_*$, this proves the right side of (29)
for **each** form. Average and apply (32).
Finally $J(Z)=R$ by (2), so $J(Zwz)\ge R-h_w-h_z$.
Use $|Zwz|\le R$ to get (30). $\square$

One consequence is a list valid at positive cubic lengths with
a numerical error bound. Fix $c>0$. There are $\exp(o(n))$
sets $S\subseteq Y$ such that for every $|w|\le cn^3$ one of
them satisfies
$$
                    |S\mathbin\triangle Zwz|
                        \le (4kPc+o(1))n .                       \tag{33}
$$
Indeed project onto $V$ and cover the ball of radius $\sqrt n$
there by a net of radius $\delta_n\sqrt n$, with $\delta_n\to0$
so slowly that $(1+2/\delta_n)^{\dim V}=\exp(o(n))$. This size
bound follows by packing disjoint balls of half the net radius.
Add $k^{-1}\mathbf1_Y$ to each net point and round at $1/2$.
By orthogonality, replacing the projection by a net point costs
at most $\delta_n^2 n$ in squared error. Each wrong bit costs at
least $1/4$ before rounding, which gives (33).

## 8. Comparing two points before the terminal word

The preceding argument used a return to $Y$. We next remove this
requirement. For two inputs $i,j$ distinguish the events
$$
        iW=jW,\qquad iWu=jWu\ \text{ but }\ iW\ne jW .
$$
Only the second event will be made rare. This distinction is essential
since we work on all of $Q$ and allow arbitrary ranks for individual
letters.

**Lemma 13.** Fix $\epsilon>0$. There is a constant $C$ such that
for any prescribed budget $T=o(n^3)$, $T\ge Cn$, there is a random
word $W$, $|W|\le T$, with events $E_i$ on the same probability
space for all $i\in Q$. Write
$$
     \lambda=1-(1-1/n)^{\lfloor T/(Cn)\rfloor},\qquad
     \delta_T=(bT+e)/R.
$$
Then for all large $n$,
$$
 \begin{aligned}
 \Pr(E_i)&=\lambda,\\
 \big\|\mathcal L(iWu\mid E_i)-\mathrm{Unif}(Z)\big\|_{\rm TV}
       &\le \delta_T,\\
 \Pr(iW\ne jW,\ iWu=jWu\mid E_i)&\le\epsilon+\delta_T
                                     &&(i,j\in Q).             \tag{34}
 \end{aligned}
$$
The events need not be determined by $W$ alone. The law, including
the events, precedes both inputs. In particular if $n^2=o(T)$
one law gives the last two conclusions with error $o(1)$ and
**without** the conditioning.

**Proof.** We use the following linear-length assertion from
[PR 43, Lemma 49](https://github.com/dongxuelian2/cerny-direct-attack/blob/daa57fbc47fcd298e484ed195c115c6defb89084/drafts/pr-43.md#301-dispersing-one-row-away-from-a-prescribed-point).
For any probability row $r$, any $a,p\in Q$ and any fixed $\eta>0$
there is a random $t$ of length at most $Cn$ such that
$$
          at=p,\qquad \mathbb E (r M_t)(q)\le\eta\quad(q\ne p).
                                                               \tag{35}
$$
The constant can be taken uniform in $r,a,p$. This use of (35)
requires only single-state destinations. We change the target law
in the first-selection argument of Theorem 50 of the same draft.
In particular $p$ will always be chosen in $Z$.

Fix an arbitrary probability distribution on ordered requests
$(i,j)$. We first design an experiment for the mean of the last
event in (34). Use $\lfloor T/(Cn)\rfloor$ independent stages.
Each stage chooses a fresh uniform state $a$. For analysis, input
$i$ is selected the first time its current position is $a$.
Write $E_i$ for selection by the end. The conditional chance of
first selection, while unselected, is $1/n$.

Let $v$ be the random past before a stage. For each possible $a$
compute the probability row $r_a$ of $jv$ conditional on first
selection of $i$ now and on the chosen state $a$. At null events
use any row. This is a deterministic calculation from the request
law and the preceding stage laws. Draw $p$ uniformly from $Z$
and use (35) for $r_a,a,p$. This specifies the stage law without
seeing the actual request or past. The remaining stages are also
sampled independently.

Condition on the selecting stage, its $a$ and the whole later
word $s$. Under this conditioning $p$ is uniform on $Z$.
For **each individual** $i$ the final output of $i$ under $Wu$
is $psu$. Its law differs from uniform on $Z$ by exactly
$(R-|Zsu|)/R\le\delta_T$. Indeed each occupied output has mass
at least $1/R$, and (2) applies. This proves the first two
estimates for every request law.

Choose an integer $K$ with $n/(KR)\le\epsilon/2$ for all large
$n$ and take $\eta=\epsilon/(2K)$ in (35). At most $n/K$
outputs of $su$ have more than $K$ preimages in $Q$. Hence
$$
                \Pr\big(|(su)^{-1}\{psu\}|>K\big)
                                \le n/(KR)+\delta_T .          \tag{36}
$$
For every other $p$, a hit by the second input in the same
terminal fibre without meeting the first input requires
$$
                  jvt\in (su)^{-1}\{psu\}\setminus\{p\}.
$$
The conditional law of $jv$ averaged over requests is still
$r_a$. The displayed set is independent of that request, so
(35) bounds the probability by $K\eta$. This proves the
last bound in (34) on average. Choosing $p$ in the priced image
is what makes the exceptional probability in (36) small while
keeping the rest of the experiment independent of the past.

Apply finite minimax to the indicators of the last event
intersected with $E_i$, divided by $\lambda$. The experiment
outputs the transformation of $W$ and all the selection flags.
All experiments used above meet the first two bounds, which
are preserved by mixing since $\Pr(E_i)$ is fixed. The finite
game on these outputs, or the convex hull of the permitted laws
on them, gives (34) simultaneously. When $T/n^2\to\infty$,
first fix $\epsilon$, so that $\lambda\to1$, and then use
a slow diagonal choice. $\square$

## 9. One comparison for all inputs on the full state set

No intermediate word $z$ or stability hypothesis (28) is used
here. Keep $Z,u,R,e,b$ from the fixed price. For any $d_n=o(n)$
with $d_n\ge0$ let
$$
 \mathcal X=\{X\subseteq Q: |X|\le R+d_n,\quad J(X)\ge R-d_n\}.
                                                               \tag{37}
$$
This contains **all** $Zw$ through any prescribed subcubic
budget $L$ if $d_n\ge bL$. For the result we can also put an
arbitrary random word $d$ of maximum length $L=o(n^3)$ after
these sets. Its distribution is given before the comparison.
The empty word is allowed.

**Theorem 14.** For every $T$ with $n^2=o(T)$ and $T=o(n^3)$
there is a random word $W$, $|W|\le T$, independent of $d$,
and a partition of $\mathcal X$ into $\exp(o(n))$ classes
such that
$$
    \mathbb E_{d,W}|XdW\mathbin\triangle X'dW|=o(n)
                 \quad(X,X'\text{ in the same class}).           \tag{38}
$$
The same assertion holds for the $\ell^1$ distance of the
rows retaining multiplicities. The error is uniform in the two
sets. The law of $W$ need not use the law of $d$.

There is a second version with $T=o(n^2)$ chosen sufficiently
slowly below $n^2$. With the flags of Lemma 13 it gives
$$
  \sum_{i\in X}\Pr\big(
       |X'\cap(dW)^{-1}\{idW\}|\ne1 \ \big|\ E_{id}\big)=o(n)
                 \quad(X,X'\text{ in the same class}).           \tag{39}
$$
In particular for $d$ empty, outside $o(n)$ points of $X$,
each $i$ has a partner in $X'$ at merging time $o(n^2)$,
possibly $i$ itself. For any fixed number of comparison sets
in the same class, one word of length at most $T$ can make the
meeting with all of them at once for this $i$. The word can
depend on $i$. In (39) the conditioning is different for
different inputs. We do not claim (38) at this shorter length.

### 9.1. Keeping the two kinds of equality separate

Here and in the proof write $a=dW$. Uniformly for every
realization and $X\in\mathcal X$,
$$
  |X|-|Xau|\le D,\qquad
  R-|Xau|\le D,\qquad
  D=2d_n+b(L+T)+e=o(n).                                          \tag{40}
$$
This follows immediately from (37). In particular at most
$2D$ points of $X$ have a second input of $X$ in their
terminal fibre.

First work with a fixed integer $h\ge3$, take $\epsilon=h^{-6}$
in Lemma 13, and keep $T$ as in (38) or take
$T=\lfloor n^2/h\rfloor$. Then $\lambda$ is bounded below by a
positive constant for this $h$. Greedily add sets of $\mathcal X$
to a union $A$ while this adds more than $n/h$ points. There are
at most $h$ example sets and
$$
                     |X\setminus A|\le n/h\quad(X\in\mathcal X).
$$
For each realization of $a$ delete from $A$ every point having
a second input in its terminal fibre in any one of the example
sets containing it. Denote the remainder by $B_a$. We have
$$
    |A\setminus B_a|\le 2hD,\qquad
    |B_a\cap(au)^{-1}\{q\}|\le h\quad(q\in Q).                    \tag{41}
$$
The example sets make this bound independent of the sizes of
the fibres on $Q$.

Form the following real matrix on the **original** labels
$i,j\in A$,
$$
 L_{ij}=\lambda^{-1}\Pr\big(
 i,j\in B_a,\ E_{id},\ ia\ne ja,\ iau=jau\big).                   \tag{42}
$$
Here $L_{ij}$ denotes a matrix entry, separately from the word
budget $L$. Conditional on $d$, the two inputs to Lemma 13
are $id,jd$. Thus (34) and (41) give
$$
 \begin{split}
      0\le L_{ij}&\le\epsilon+\delta_T,\qquad
                \sum_j L_{ij}\le h,\\
      \sum_{i,j} L_{ij}^2&\le hn(\epsilon+\delta_T).
                                                                    \tag{43}
 \end{split}
$$
We have used $\Pr(E_{id})=\lambda$ for each $i$. No independence
between the flags is needed.

For $x=\mathbf1_{X\cap A}$, by (40) and (41),
$$
                       x^{\mathsf T} L x\le 2hD/\lambda .        \tag{44}
$$
In this display and the next ones $L$ in a quadratic form
denotes the matrix (42). Indeed only the inputs in nontrivial
terminal fibres on $X$ contribute, with at most $h$ partners.

### 9.2. A partition with few classes

Record $X\setminus A$ exactly and record $Lx$ to Euclidean
accuracy $\sqrt n/h$. There are at most
$$
       \left(\sum_{l\le n/h}\binom nl\right)
                  \exp\big(O(h^3(\epsilon+\delta_T)n)\big)        \tag{45}
$$
possible records. To see the second factor, cover the image
under $L$ of the unit ball to accuracy $1/h$. Discard singular
values below $1/(2h)$. In the remaining $r$ dimensions a
maximal $1/(2h)$-separated family in the ellipsoid serves as
a net. Balls of radius $1/(4h)$ around it lie in twice the
ellipsoid. Comparing volumes gives the upper bound
$\prod_{l\le r}8h s_l$ for singular values $s_l$ retained.
Its logarithm is $O(h^2\sum s_l^2)$, proving (45) by (43).
This argument does not require a column sum bound in (43).

Suppose now $X,X'$ have the same record, with columns $x,x'$.
By (44) and Cauchy–Schwarz,
$$
                  x^{\mathsf T} L x'
                      \le 2hD/\lambda+2n/h .                     \tag{46}
$$
For each realization, discard the at most $2D$ points $i\in X$
in nontrivial terminal fibres on $X$. The remaining points give
different terminal outputs. At most $2D$ of them have a terminal
output with other than one supplier in $X'$, by the two bounds
in (40). Consider one of the rest and call its unique supplier
$j\in X'$. If $ia\ne ja$, then $i\in X\setminus X'$ and
$j\in X'\setminus X$ by uniqueness on both sides. Consequently
both lie in $A$, since the sets agree outside $A$. At most
$4hD$ such comparisons have an endpoint outside $B_a$ by (41).
On $E_{id}$ every remaining failure of the test in (39)
contributes to (42). Thus the sum in (39) is at most
$$
                 (4+4h)D/\lambda+x^{\mathsf T} L x'
                   \le (4+6h)D/\lambda+2n/h .                    \tag{47}
$$
This use of the exact record outside $A$ avoids paying
$n/(h\lambda)$ for the discarded part. The selection probability
can be very small as a function of $h$.

First let $n$ increase for fixed $h$. Then let $h$ tend to
infinity sufficiently slowly. Equations (45) and (47) give
the class count and (39). With $T/n^2\to\infty$ the same
choice can ensure $\lambda\to1$. Summing the unconditional
miss probabilities costs at most $(1-\lambda)n$ more.
Interchange $X,X'$ for the other side of (38). Each multiplicity
row differs from the indicator of its support by at most $D$
in $\ell^1$, by (40). This proves all assertions, using a union
bound in (39) for the fixed number of comparison sets. $\square$

## 10. Paying for a comparison in short returns

There is a way of using the comparison at **every** length between
$C n$ and $n^2$, even when $e$ is much larger than the expected
rank loss at this length. Inside a long experiment insert a prescribed
return after each short block. A collision already made during a block
persists. This gives a rank bound without charging $e$ at each return.

For $Y\subseteq Q$, $Qz\subseteq Y$ and an integer $t\ge1$, put
$$
          l(Y,z,t)=\max_{|v|\le t}(|Y|-|Yvz|).
$$
Keep (37). Logarithms of cardinalities below are natural.

**Theorem 15.** Fix $\delta>0$. There are $C_\delta,c_\delta>0$
such that the following holds on the cubic sequence. Suppose
$$
            C_\delta n\le t\le n^2,\qquad |z|=o(nt).
$$
If $|\mathcal X\cap 2^Y|\ge 2^{\delta n}$, then
$$
                        l(Y,z,t)\ge c_\delta\,t/n .              \tag{48}
$$
In particular, an image $Y=Qz$ with $n\ll t\le n^2$,
$|z|=o(nt)$ and $l(Y,z,t)=o(t/n)$ contains only
$\exp(o(n))$ members of (37). There is no requirement that
$t/n$ dominate the error $d_n$ or the price $e$.

We prove a version in terms of distances. Given $\eta>0$ there is a
constant $C_\eta$ such that whenever $C_\eta n\le t\le n^2$
and $|z|=o(nt)$, there is a partition of $\mathcal X\cap 2^Y$
into at most $\exp(\eta n)$ classes with
$$
        |X\mathbin\triangle X'|
              \le \eta n+4\lceil C_\eta n^2/t\rceil\,l(Y,z,t)     \tag{49}
$$
for any two members of one class.

### 10.1. Allowing prescribed intervening words

In Lemma 13 one may use $N$ random stages, each of length at most
$Cn$, with arbitrary **fixed** words inserted before, between and
after them. The conclusions hold with $\lambda=1-(1-1/n)^N$
and $\delta_T$ computed at the total upper length $T=o(n^3)$.
Indeed the fixed words are just part of the past and future when
conditioning at any one stage. The same proof of (34) applies.
Consequently (41)–(47) hold with these parameters and $d$ empty.

Choose $h$ large in that proof, then take $C$ from Lemma 13 with
$\epsilon=h^{-6}$. Put $C_\eta=2C$ and use $m=\lceil C_\eta n^2/t\rceil$
blocks. Each contains
$\lfloor t/(Cn)\rfloor$ stages followed by $z$. For $t\ge2Cn$
the number of stages is at least $n$. The whole word $W$ has
length at most $m(t+|z|)=o(n^3)$. Thus $\lambda$ is bounded below
by $1-\exp(-1)>1/2$. By (45) the logarithm of the number of
classes, divided by $n$, tends to zero as $h$ increases after the
limit superior in $n$.

In each realization,
$$
                |Y|-|YW|\le m\,l(Y,z,t).                         \tag{50}
$$
Each block maps $Y$ into $Y$ and its loss on a subset is at most
its loss on $Y$. This applies after every preceding block.

For $i\in X\setminus X'$ count a success when $E_i$ holds and $iW$
has a supplier in $X'$. Every successful $i$ belongs to a
nonsingleton fibre on $Y$. In a fibre of size $j\ge2$ we can
charge at most $j\le 2(j-1)$ such inputs, counting both directions
of the comparison together. By (47) the expected number in both
directions is at least
$$
            \lambda\big(|X\mathbin\triangle X'|-4n/h\big)
                         -2(4+6h)D ,
$$
where $D=2d_n+bT+e=o(n)$ for this fixed $h$.
By (50) the same number is at most $2m\,l(Y,z,t)$. Take $h$
large in terms of $\eta$ to get (49).

For (48), choose a small $\gamma>0$ so that a Hamming ball
of radius $\gamma n$ has fewer than $2^{\delta n/2}$ subsets
for large $n$, by the binomial bound. Choose
$\eta<\min(\gamma/2,\delta\log(2)/2)$. Two members of one
class have distance greater than $\gamma n$, or one ball per
nonempty class would cover the entire family with fewer than
$2^{\delta n}$ elements. Apply the bound just proved to this
pair to obtain (48). $\square$

## 11. Two comparisons and an integer at a finite cost

One can also count representatives **before** making the returns.
Here it suffices to transport a fixed fraction of the mass in each
direction. The two uncovered fractions disappear when we round the
counts. This permits $O(n)$ routing steps for an error bound even of
constant order. A coupling with an additive uncovered fraction would
need order $n\log n$ steps for this precision.

**Theorem 16.** In a strongly connected action with $n\ge2$ let
$u,z$ be arbitrary words, $Z=Qu$, $R=|Z|$, $Qz\subseteq Y$,
$M=|Y|$, $q=M/R$, and let $k$ be a nearest integer to $q$. Let
$\Delta$ be the diameter, $t\ge\Delta$ an integer and $s$ any word.
Put
$$
 \begin{gathered}
 m=\left\lceil\frac{n\log(4(1+\lceil n/R\rceil))}
                            {\lfloor t/\Delta\rfloor}\right\rceil,
       \qquad L=m(t+|z|),\qquad d=m\,l(Y,z,t),\\
 D_s=\max_{|w|\le L}(R-|Zwsu|),\qquad
 c_j=|\{y\in Y:ysu=j\}|\quad(j\in Z).
 \end{gathered}
$$
Then
$$
             |M-kR|\le\sum_{j\in Z}|c_j-k|
                            \le 8(d+qD_s).                        \tag{51}
$$
In the maximum for $D_s$ it suffices to use products of at most $m$
blocks $vz$, $|v|\le t$. No synchronization assumption is necessary.

**Proof.** Normalize both $Y,Z$ to have mass $M$, by putting
$y=\mathbf1_Y$ and $x=q\mathbf1_Z$. Use the argument of
[L-SUFFIX-DOMINATION](../research/lem-suffix-domination.md)
with $N=m\lfloor t/\Delta\rfloor$ routing steps. Insert $z$ after
every $\lfloor t/\Delta\rfloor$ steps, including the last.
For clarity, with first row $f$ and second row $g$, both of
mass $M$, remove a parcel of size
$$
                \frac M n(1-1/n)^{i-1}
$$
from a largest unused entry before step $i$. Route its position
to a state with probabilities $g/M$, at cost at most $\Delta$.
Apply the average map to the unused part, including each scheduled
$z$ in its place. The route laws are therefore determined before
sampling the words. The used parcel has mean proportional to $g$
just after the route, **before** any scheduled $z$. Consequently
for the full random product $W$ and a random suffix $W'$ we have
$$
               \mathbb E fM_W\ \ge\ \lambda\,\mathbb E gM_{W'},
       \qquad \lambda=1-(1-1/n)^N.                                \tag{52}
$$
For $W'$ choose the suffix just after a route with probability
proportional to its parcel. Both words are of the indicated block
form, with a possibly empty first $v$.

After any such word the row $y$ on $Y$ has moved by at most $d$
in total positive discrepancy and likewise in negative discrepancy,
by (50). This remains true after applying the same $su$ to both
rows. The row $x$ after such a word followed by $su$ differs
from $q\mathbf1_Z$ by at most $qD_s$ in either direction.

Apply (52) first with $(f,g)=(y,x)$, then with $(f,g)=(x,y)$.
Test both inequalities after $su$. The two laws may differ.
This gives
$$
       \sum_j[\lambda q-c_j]_+\le d+\lambda qD_s,\qquad
       \sum_j[\lambda c_j-q]_+\le\lambda d+qD_s .                 \tag{53}
$$
For $K=\lceil n/R\rceil$ we have $k\le K$ and
$1-\lambda\le 1/(4(K+1))$. If $c_j<k$, then
$\lambda q-c_j\ge k-c_j-1/2-1/4\ge(k-c_j)/4$.
If $c_j=k+a$ with $a\ge1$, then
$$
        \lambda c_j-q\ge a-\tfrac12-(k+a)/(4(K+1))\ge a/4.
$$
Summing proves (51). $\square$

For example take $Y=Qz$ and a rank minimizer $z$ through $t$.
Then $l(Y,z,t)\le r(t)-r(3t)$ for the minimum rank function $r$.
For a priced terminal word the other term in (51) satisfies
$$
                  D_s\le e+b(L+|s|)                              \tag{54}
$$
by (2). In particular if $\Delta\le t\le n^2$ and
$r(t)-r(3t)=o(n/(1+n\Delta/t))$, then $|Y|/R$ is within
$o(1)$ of an integer. Formula (51) also controls the exceptional
points in every partition of $Y$ by $su$ for $|s|=o(n^3)$.
For this conclusion the mixing length $n\Delta$ can exceed $t$.
The charge in (51) uses the loss on **one** short return.

## 12. Equations on an arbitrary set without a return

A point can be read at the stage when its current position is
selected. Count only the cells that have few suppliers and whose
suppliers reached the terminal word separately. We will remove
**rows** from the resulting system of equations. No input variable
is removed, even if its own equation has to be dropped.

For $Y\subseteq Q$ and an integer $T$ put
$$
 l_T(Y)=\max_{|s|\le T}(|Y|-|Ys|),\qquad
 D_T(X)=R+|X|-2J(X)+2(e+bT).
$$
This time $Y$ need not be a word image. We use the fixed price
on the cubic sequence as in Section 8.

**Theorem 17.** Fix an integer $K>8/\alpha$ and $\epsilon>0$.
Take $C,T,\lambda,\delta_T$ as in Lemma 13. There is an exceptional
set $E\subseteq Y$ of size at most $4(K+2)l_T(Y)/\lambda$ and
there are coefficients on $Y$ satisfying
$$
 B_{ii}=0,\qquad 0\le B_{ij}\le 2(\epsilon+\delta_T),\qquad
                   \sum_j B_{ij}\le 2K.
$$
For **every** $X\subseteq Y$, with $x=\mathbf1_X$,
$$
     \sum_{i\in Y\setminus E}
         \left|x_i+\sum_j B_{ij}x_j-1\right|
                  \le \frac{2K}{\lambda}D_T(X).                  \tag{55}
$$
In particular the rank loss on $Y$ does not enter the right side.
There is a single affine subspace $L\subseteq\mathbb R^Y$ with
$$
 \begin{aligned}
   \dim L &\le 4|E|+16K(\epsilon+\delta_T)|Y|,\\
   \operatorname{dist}_2^2(x,L)&\le 16K^2D_T(X)/\lambda
                                        &&(X\subseteq Y).         \tag{56}
 \end{aligned}
$$

**Proof.** Use the experiment of Lemma 13. Retain the following
additional guarantee from (36). At the first selection of $i$,
write $s$ for the later word and $p$ for the uniform target.
Conditionally on $E_i$,
$$
       \Pr\big(|(su)^{-1}\{psu\}|>K\ \big|\ E_i\big)
                         \le n/(KR)+\delta_T\le1/4 .             \tag{57}
$$
This holds for each $i$ under **every** law used before minimax.
One may keep the indicated failure flag in the finite outcome
space when taking the mixture. In particular its bound holds
together with (34).

Delete from $Y$ all inputs in nonsingleton fibres of $W$ on $Y$.
There are at most $2l_T(Y)$ deletions. Call the remaining set $A$.
For an $i\in A$ selected as above, the cell of $Wu$ containing
$i$ on $A$ has size at most the cardinality tested in (57).
Indeed all its members had different positions just after the
selecting stage, as they still have different positions after $W$.

Use the cells of $Wu$ on $Y$ of size at most $K$ **entirely
contained in** $A$. Denote this collection by $\mathcal D$.
In addition to the deleted inputs, at most $K l_T(Y)$ inputs
in cells of size at most $K$ on $A$ fail to be used. Indeed each
such spoiled cell has a deleted $W$-fibre in its full cell on $Y$,
and there are at most $l_T(Y)$ such fibres. In every realization
the two reasons for exclusion apart from (57) thus concern a set
$U$ of at most $(K+2)l_T(Y)$ inputs. Take
$$
                 E=\{i\in Y:\Pr(i\in U)>\lambda/4\}.
$$
This gives the claimed size bound.

On $Y$ form the matrix
$$
     M_{ij}=\lambda^{-1}\Pr(E_i,\ i,j\text{ in one }D\in\mathcal D).
$$
For $i\notin E$, (57) gives $M_{ii}\ge1/2$. The row sums are at
most $K$. For $i\ne j$ the event in the definition requires
$iW\ne jW$ and $iWu=jWu$, so $M_{ij}\le\epsilon+\delta_T$ by
(34). Set $B_{ij}=M_{ij}/M_{ii}$ for $i\notin E$, $i\ne j$,
and zero elsewhere.

Before averaging, the sum over the selected rows of the absolute
count errors is at most
$$
 \begin{aligned}
       K\sum_{D\in\mathcal D}\big||D\cap X|-1\big|
          &\le K(R+|X|-2|XWu|)\\
          &\le K D_T(X).
 \end{aligned}
$$
The first inequality counts one unit at each empty output of
$Z$ and the excess above one at each occupied output. The second
uses $|XWu|\ge J(X)-bT-e$. Average, divide by $\lambda$ and
then divide each retained row by its diagonal. This proves (55).

Let $N$ have rows of $\mathrm{Id}+B$ outside $E$ and zero rows
on $E$. Then
$$
        \|N-\mathrm{Id}\|_{\rm F}^2
                   \le |E|+4K(\epsilon+\delta_T)|Y|.
$$
There are at most four times this many singular values below
$1/2$, by testing on the corresponding orthonormal right
singular vectors. Let $L$ consist of the solutions of
$Nx=\mathbf1_{Y\setminus E}$ projected onto the **left**
singular directions of singular value at least $1/2$, meaning
that we impose just those projected equations. They are consistent,
as each retained right singular direction can be set independently.
The squared distance to $L$ is at most four times the squared
residual norm. Since each absolute residual for an indicator is at
most $2K$, (55) proves (56). $\square$

**Corollary 18.** Suppose $n\ll T\le n^2$ and
$$
                l_T(Y)=o(T/n),\qquad d_n+e=o(T/n).
$$
Then $|\mathcal X\cap 2^Y|=\exp(o(n))$, with (37).
In particular at $T=\lfloor c n^2\rfloor$, $0<c\le1$, the only
extra hypothesis on $Y$ is $l_T(Y)=o(n)$. The conclusions apply
to any independent set through $T$.

Indeed for each fixed $\epsilon$ we have
$\lambda\ge c_\epsilon T/n^2$ for large $n$. Also
$D_T(X)\le3d_n+2(e+bT)$ on this family. Take $\epsilon$ to
zero slowly in (56). Both the dimension and the squared error
are $o(n)$, uniformly in the sets. Cover the parts of the affine
space within distance $\sqrt n$ of its point nearest the origin
by a net and round as in (33). The projections of the indicators
are in this ball. Restoring the $o(n)$ wrong bits multiplies
the count by at most $\exp(o(n))$, proving the assertion.

## 13. Matching sets to partitions exactly

We now change the payoff. In the additive games of
[PR 42, Section 57](pr-42.md#57-a-law-on-sets-and-a-law-on-terminal-words)
and
[PR 43, Section 13](https://github.com/dongxuelian2/cerny-direct-attack/blob/daa57fbc47fcd298e484ed195c115c6defb89084/drafts/pr-43.md#13-inserting-a-word-between-two-random-words)
one can pay for errors in the number of occupied cells. Here the
payoff is **zero unless every cell has exactly one input**. In
particular there will be no error term in the number of cells on a
successful match.

Write $X\pitchfork s$ if $s$ maps $X$ bijectively onto $Qs$.
We want the same supply of sets and the same supply of partitions
before and after an insertion. We will allow the matching between
the supplies to change. The logarithm of the number of ways to
repair a set will determine the length scale.

Use (2), put $A=R+e$, and define
$$
 \begin{gathered}
       g(s)=r_s+2h_s,\qquad g_0=\min_s g(s),\\
       \ell=1+\log\frac{n}{1+e},\qquad K=(1+e)(2+\ell).
                                                               \tag{58}
 \end{gathered}
$$
We have $1+e\le n$ by comparison with the empty word, and
$A\le g_0\le A+e$. In the finite statements in this section the
alphabet acts by arbitrary maps on $Q$. Neither a reset nor
connectivity is needed.

**Theorem 19.** Fix $\beta\ge160K$. There are probability laws
$\pi$ on sets $X\subseteq Q$ and $\mu$ on terminal words $s$ with
the following properties.

1. There is a coupling with $X\pitchfork s$ almost surely.
2. There is a family $\mathcal S$ of words of $\mu$-probability
   at least $1-e^{-16K}$ satisfying $g(s)\le g_0+40K/\beta$.
   With $\pi$-probability at least $1-2e^{-16K}$ one can write
   $X=Dd$ with
   $$
       |D|=|X|,\qquad |D\mathbin\triangle Z|\le180(1+e),
                  \qquad h_d\le60K/\beta .                       \tag{59}
   $$
3. For every word $w$ with $h_w\le1/4$ there is a coupling of the
   **same** laws such that
   $$
    \Pr\big(|X|=|Xw|,\ Xw\pitchfork s,\ Qws=Qs\big)
                 \ \ge\ e^{-3\beta h_w}(1-e^{-16K}).             \tag{60}
   $$
   The successful part can be chosen on $s\in\mathcal S$, with
   density at most $e^{44K}$ relative to $\pi\otimes\mu$.
   More precisely there is a subprobability measure of successful
   matches, dominated in its first marginal by $\pi$, with second
   marginal exactly $e^{-3\beta h_w}\mathbf1_{\mathcal S}\mu$.
   For **each** $s\in\mathcal S$ and **every** such $w$,
   $$
          \Pr_\pi(|X|=|Xw|,\ Xw\pitchfork s)
                           \ge e^{-44K-2\beta h_w}.              \tag{61}
   $$

On the cubic sequence $K=o(n)$. Thus we can take $K\ll\beta\ll n$,
using $\ll$ here to mean a ratio tending to zero. The terminal
excess at the doubled price and the initial price in (59) then
tend to zero. Equations (59)–(60) work with probability tending
to one for every linear insertion. They also work for any
prescribed $o(n^2/K)$ insertion budget by choosing $\beta/K$
to diverge sufficiently slowly. A matching with the specified
marginals permits dependencies between the sets and the words.

### 13.1. The price of an exact transversal

The maximizing strategy is a pair $(D,d)$ where $D\subseteq Q$,
$d$ a word and $|Dd|=|D|$. The minimizing strategy is a word $s$.
Use the positive weight
$$
       a(D,d,s)=\exp\{\beta(g(s)-h_d)-\ell|D\mathbin\triangle Z|\}
$$
and the matrix
$$
              B((D,d),s)=a(D,d,s)\mathbf1_{\{Dd\pitchfork s\}}.
                                                               \tag{62}
$$
Both players can use shortest representatives. A longer word with
the same action is worse for the corresponding player or gives the
same zero entry. In particular the finite minimax inequalities
also apply to deviations by concatenation at their actual lengths.

Take optimal laws $\pi_0,\mu$, value $V$, and let $\pi$ be the law
of $X=Dd$ under $\pi_0$. The following lower bound is important.
A uniform random subset would charge order $n$ in the exponent.

For each $s$ keep one point of $Z$ in every cell it meets and
add one point of each missing cell. The resulting transversal $D_s$
satisfies
$$
      |D_s\mathbin\triangle Z|
        =R+r_s-2|Zs|\le r_s-R+2h_s=e+g(s)-A.                     \tag{63}
$$
As a competing row law choose $d$ empty and flip membership in
$Z$ independently at every point with probability
$p=(1+e)/(2n)$. For any $D$ the probability of this outcome is
at least
$$
              \exp\{-2(1+e)-\ell |D\mathbin\triangle Z|\},
$$
since $p\le1/2$, $\log(1/p)\le\ell$ and $\log(1-p)\ge-2p$.
Use just the outcome $D_s$ against each column. The mean payoff
against $s$ is at least
$$
 \begin{aligned}
 \exp\{\beta g(s)-2(1+e)-2\ell(e+g(s)-A)\}
   &\ge \exp\{\beta g_0-4K+(\beta-2\ell)(g(s)-g_0)\}.
 \end{aligned}
$$
The minimizing player can use a minimizer of $g$. Comparing the
two strategies, also against the optimal law $\mu$, gives
$$
 \begin{split}
     e^{\beta g_0-4K}\le V\le e^{\beta g_0},\qquad
     \mathbb E_\mu\exp\{(\beta-2\ell)(g(s)-g_0)\}\le e^{4K}.
                                                               \tag{64}
 \end{split}
$$
Take $\mathcal S$ to be the support points with
$g(s)\le g_0+40K/\beta$. Since $\beta-2\ell\ge\beta/2$,
the exponential bound gives $\mu(\mathcal S^c)\le e^{-16K}$.
For all these good columns and $h_w\le1/4$,
$$
        r_s-r_{ws}\le g(s)-g_0+2h_w<1.                            \tag{65}
$$
Thus $Qws=Qs$ simultaneously for the whole range. The same argument
on appending gives injectivity of $w$ on $Qs$.

### 13.2. The two marginal inequalities

Multiply the product measure $\pi_0\otimes\mu$ by $B/V$.
The result has the original marginals since every supported
strategy attains the value against the opposite law. It is
supported entirely on exact transversals. This proves part 1.
On $\mathcal S$ its density is at most
$$
            \exp\{44K-\beta h_d-\ell|D\mathbin\triangle Z|\}.
$$
Outside an event of probability at most $2e^{-16K}$ we have
$\beta h_d+\ell|D\mathbin\triangle Z|\le60K$, using first the
second marginal to exclude $\mathcal S^c$. Since $K/\ell\le3(1+e)$,
this proves (59).

Now use the density
$$
 \frac{e^{-\beta h_w}a(D,d,s)}{V}\,
      \mathbf1_{\{s\in\mathcal S,\ |Ddw|=|D|,\ Ddw\pitchfork s\}}
                                                               \tag{66}
$$
relative to the same product law. Its first marginal is dominated
by $\pi_0$. Indeed each row with $|Ddw|=|D|$ can be played as
$(D,dw)$ against $\mu$. The prefactor in (66) pays exactly
for this extension. All other rows have zero mass.

For a column in $\mathcal S$, (65) says that the two conditions on
$Ddw$ together are equivalent to $Dd\pitchfork ws$.
The column $ws$ has expected payoff at least $V$ against $\pi_0$.
Its weight in (62) has $g(ws)=g(s)+2h_w$, so integrating (66)
over $\pi_0$ gives at least $e^{-3\beta h_w}$ at this column.
Reduce the column by a scalar factor to give exactly this mass.
Project $(D,d)$ to $X$ and complete the coupling by pairing the
unused parts of the two marginals, normalized to their common mass.

The density of (66) is at most $e^{44K-\beta h_w}$ by (64).
The projection cannot increase a uniform density bound. Before
reducing a column, comparing this bound with $e^{-3\beta h_w}$
gives (61). This proves all the claims. $\square$

## 14. Keeping the initial labels and a shared observation

In Theorem 19 even $D$ in (59) could change when a new matching
was chosen for a given terminal word. We now keep $D$ on both
sides of the comparison. One can also keep an observation of the
whole product. For a list of insertions, there will be a single
choice of $D,d,s$ that admits two replacements per insertion,
one keeping $d$, the other keeping $s$.

The device is a prediction game. Each side predicts a common
answer. The square root of the ratio of the two predicted
probabilities multiplies (62). The two optimal predictions are
then conditional laws of the answer under the **same** matching.
The cost of adding $N$ possible answers to the exponent bound
is $\log N$. This permits comparison of conditional laws even
when an independent pair would match with very small probability.

Keep (58). Fix a function $\psi(D,z)$ with values in
$\{1,\ldots,N\}$, where $z$ is a word. It suffices that the
dependence on $z$ factor through any finite monoid, which need
not be the transition monoid. For instance one can record the
literal word up to a prescribed length and a common symbol for
all longer words. The monoid and the function can depend on $n$.
Put
$$
       M=K+\log N,\qquad \beta\ge160M,\qquad
       k_w=\psi(D,dws).
$$
For nonnegative measures $p,q$ on a finite space write
$\mathsf H^2(p,q)=\sum_x(\sqrt{p(x)}-\sqrt{q(x)})^2$.

**Theorem 20.** There is a probability law $\nu$ on triples
$(D,d,s)$ such that $|D|=|Dd|$ and $Dd\pitchfork s$ throughout
its support. Outside an event of probability at most $2e^{-15M}$,
$$
       g(s)-g_0\le40M/\beta,\qquad
       \beta h_d+\tfrac12\ell|D\mathbin\triangle Z|\le70M.         \tag{67}
$$
For every $w$ with $\beta h_w\le1$ there is a nonnegative
measure $\nu_w$ supported on triples with
$$
        |D|=|Ddw|,\qquad Ddw\pitchfork s,\qquad Qws=Qs.
$$
Use $P,Q'$ for the laws of $(D,d,k_\varepsilon)$ and
$(D,s,k_\varepsilon)$ under $\nu$, where $\varepsilon$ is the
empty word. Use $P_w,Q'_w$ for the corresponding measures
with $k_w$ under $\nu_w$. There is an absolute $C$ such that
$$
       \mathsf H^2(P_w,P)+\mathsf H^2(Q'_w,Q')
                 \le C(\beta h_w+e^{-8M}).                       \tag{68}
$$
One may restrict $\nu_w$ to (67) with the same order of error.
For $\beta h_w=o(1)$ on the cubic sequence, normalizing $\nu_w$
to a probability measure preserves this order as well.

**Consequence for a whole list.** On the cubic sequence take
$M=o(n)$ and a list of nonempty words of total length $L$ with
$ML=o(n^2)$. Choose $\beta/M\to\infty$ slowly enough that
$\beta L=o(n^2)$. With $\nu$-probability $1-o(1)$, the **one**
sample $(D,d,s)$ satisfies (67) and admits for every listed $w$
two words $d',s'$ with
$$
 \begin{aligned}
        |D|=|Ddw|=|Dd'w|,\quad &Ddw\pitchfork s',\quad
                                   Dd'w\pitchfork s,\\
        \psi(D,dws')&=\psi(D,ds)=\psi(D,d'ws).
                                                               \tag{69}
 \end{aligned}
$$
Both triples $(D,d,s')$ and $(D,d',s)$ satisfy (67).
The choices $d',s'$ may depend on $w$. Indeed the mass of a
measure on the zero set of a second one is bounded by their
squared Hellinger distance. Apply this in each direction
of observation in (68), with the restriction to (67), and
sum over the list. Here $K\ge\log n$ and the list has
at most $L$ elements. This argument pays the squared distance,
which is why the lengths can be summed directly.

### 14.1. The game

Use rows $i=(D,d)$ and columns $s$ as in (62), taking shortest
representatives in the product of the transition monoid and the
monoid for $\psi$. Write $p_D$ for the probability of $D$ under
the independent flips in Section 13.1. Set $\eta=e^{-8M}$. With
row $i$ choose a probability vector $l_i$ on the $N$ answers.
With column $s$ choose a probability vector $r_s^*$ on pairs
$(D,k)$ satisfying
$$
             r_s^*(D,k)\ge\eta p_D/N .
$$
The star distinguishes this prediction from the rank $r_s$.
Multiply the payoff $B(i,s)$ by
$$
                  \sqrt{l_i(k_\varepsilon)/
                           r_s^*(D,k_\varepsilon)}.               \tag{70}
$$
A saddle with laws $\pi_0,\mu$ on the indices and one prediction
per index exists. Indeed use finite nets of the compact prediction
sets and matrix minimax. Conditional on each index replace the
mixed prediction by its mean. This helps the maximizing player
by concavity of the square root and the minimizing player by
convexity of the inverse square root. Pass to limits using
uniform continuity for this fixed finite problem. The deviation
inequalities again apply to concatenations.

Let $V$ denote this game's value. Use the competitors of (64),
now with uniform row prediction for the lower bound and column
prediction $p_D/N$ for the upper bound. In the latter comparison
$$
           e^{-\ell|D\triangle Z|}/\sqrt{p_D}
                \le e^{1+e-\ell|D\triangle Z|/2}.
$$
It follows that
$$
 \begin{aligned}
 e^{\beta g_0-4K}/\sqrt N&\le V\le e^{\beta g_0+1+e}\sqrt N,\\
 \mathbb E_\mu e^{(\beta-2\ell)(g(s)-g_0)}&\le e^{5M}.             \tag{71}
 \end{aligned}
$$
Take $\mathcal S$ as before with $40M/\beta$ in the cutoff.
Now $\mu(\mathcal S^c)\le e^{-15M}$. On $\mathcal S$, the
payoff divided by $V$ is bounded above by
$$
       \exp\{50M-\beta h_d-\tfrac12\ell|D\triangle Z|\}.           \tag{72}
$$
Here the floor on the prediction adds $4M$ to the exponent.
Let $\nu$ be the product law $\pi_0\otimes\mu$ weighted by the
payoff divided by $V$. As in Section 13.2 it has both original
index marginals and is supported on exact matches. The bound
(72) proves (67).

### 14.2. Two inequalities for the predictions

At a supported row $i$, group its normalized mean payoff by the
answer $k$, before multiplication by $\sqrt{l_i(k)}$. Write the
resulting nonnegative vector as $u$. The best prediction gives
$\max_l\sum u_k\sqrt{l(k)}=\|u\|_2$ by Cauchy–Schwarz. The value
here is one, so $u_k=\sqrt{l_i(k)}$. In particular
$$
                   \mathcal L_\nu(k_\varepsilon\mid i)=l_i .
                                                               \tag{73}
$$

We give the minimizing comparison also for a nonoptimal column
that will arise after insertion. Suppose the contributions to a
normalized column at a prediction $r$ are $z q_j$, indexed by
$j=(D,k)$, where $q$ is a probability vector and $z>0$. If
every permitted prediction gives at least $b_0>0$, then
$$
     z\ge b_0,\qquad
     z\mathsf H^2(q,r)\le 4\big(z-b_0\sqrt{1-\eta}\big).           \tag{74}
$$
Indeed try $r'=(1-\eta)(r+q)/2+\eta(p_D/N)_{D,k}$. We have
$$
 \frac{b_0\sqrt{1-\eta}}{z}
    \le\sum_j q_j\sqrt{\frac{2r_j}{r_j+q_j}}
    \le\left(1-\frac12\sum_j\frac{(q_j-r_j)^2}{q_j+r_j}\right)^{1/2}
    \le 1-\frac14\mathsf H^2(q,r).
$$
The middle inequality is Cauchy–Schwarz followed by expansion.
For a supported column of the original game, $z=b_0=1$.
Thus its conditional law of $(D,k_\varepsilon)$ under $\nu$
has squared distance at most $4\eta$ from $r_s^*$.

### 14.3. Changing the word

Define $\nu_w$ by using the following density relative to
$\pi_0\otimes\mu$:
$$
  \frac{a(D,d,s)}{V}
      \sqrt{\frac{l_i(k_w)}{r_s^*(D,k_w)}}\,
      \mathbf1_{\{s\in\mathcal S,\ |Ddw|=|D|,\ Ddw\pitchfork s\}}.
                                                               \tag{75}
$$
Here (65) still applies on $\mathcal S$ since $1/\beta\le1/4$.
Write $t=\beta h_w$ and let $m$ be the total mass of (75).

For a supported row $i$ write its contributions after averaging
over $\mu$ as $\sqrt{l_i(k)}u_{i,k}$, grouping by $k_w$.
Then $\|u_i\|_2\le e^t$. Indeed the row $(D,dw)$ can make
any prediction, paying $e^{-t}$ for appending $w$. Dropping
columns outside $\mathcal S$ can only lower this row payoff.
For a disallowed row extension use the zero vector.
This proves $m\le e^t$. Also, by (73) and
$(\sqrt a-\sqrt b)^2\le (a-b)^2/b$ for $a\ge0$, $b>0$,
$$
       \mathsf H^2(P_w,P)\le
            \mathbb E_{\pi_0}\|u_i-\sqrt{l_i}\|_2^2
                           \le e^{2t}+1-2m .                    \tag{76}
$$
Coordinates with $l_i(k)=0$ contribute zero on the left.

At each supported column $s\in\mathcal S$ write (75) averaged
over $\pi_0$ in the form $z_s q_s(D,k)$. As in Section 13.2
one can play $ws$ and make any permitted prediction. The weight
in (62) for that column costs a factor $e^{2t}$, so (74)
applies with $b_0=e^{-2t}$ and $r=r_s^*$. In particular
$$
             e^{-2t}(1-e^{-15M})\le m\le e^t .
$$
Put $z_s=0$ on the other columns. Summing (74) on $\mathcal S$
bounds $\mathbb E_\mu z_s\mathsf H^2(q_s,r_s^*)$ by
$O(t+\eta)$, with an arbitrary $q_s$ at zero mass. Moreover
$\mathbb E_\mu|z_s-1|=O(t+\eta)$, because $z_s\ge e^{-2t}$
on $\mathcal S$ and its mean is at most $e^t$. The triangle
inequality for the Euclidean distance between square roots,
first changing the conditional law, then the mass, then using
the original column estimate after (74), gives
$\mathsf H^2(Q'_w,Q')=O(t+\eta)$. Together with (76) this proves
(68).

The density in (75) satisfies (72). Restricting to (67) removes
at most $e^{-20M}$ mass. On either projection the squared
distance to its restriction is at most the removed mass.
Normalization of a measure of mass $m$ costs exactly
$(1-\sqrt m)^2$ in squared distance. The remaining assertions
now follow by the triangle inequality. $\square$

## 15. A section of the entire output map

There is a different way of obtaining exactness, at much lower
cost when we want to observe an entire transformation. Put a
**partial inverse** in the maximizing strategy. A missing value
can then be filled by changing one entry. The probability estimate
for this operation costs only a polynomial in $n$, even with a
prediction having $n^n$ possible values.

For a word $s$ let a section of $s$ mean a map $f:J\to Q$ with
$J=Qs$ and $f(j)s=j$ for all $j\in J$. For a word $d$ require
also that
$$
              f(j)\in Qd\quad\Longleftrightarrow\quad j\in Qds .
                                                               \tag{77}
$$
Thus the points in $f(J)$ outside $Qd$ are in bijection with the
outputs missed by $Qd$. In what follows we write $fw$ for the
map $j\mapsto f(j)w$. Equality of products in this section means
equality on **all inputs**.

**Theorem 21.** Assume (2), $n\ge2$ and
$\beta\ge100\log(n+1)$. Put $B=n\log(n+1)$ and
$D_*=e+B/\beta$. There is a law $\nu$ on $(d,J,f,s)$ and, for
every word $w$ with $t=\beta h_w\le1$, a nonnegative measure
$\nu_w$ on the same space. Write $T=ds$ and $T_w=dws$ as
transformations.

* With $\nu$-probability $1-O(n^{-10})$, $f$ is a section of
  $s$ satisfying (77), and
  $$
       h_d+h_s+|r_d-R|+|r_s-R|+|r_T-R|\le 200 D_* .               \tag{78}
  $$
* We may take $\nu_w$ supported where (78) holds with $T_w$ in
  place of $T$, $r_{dw}=r_d$, $Qws=Qs$, and $fw$ is a section
  of $s$ satisfying (77) with $dw$ in place of $d$. Moreover
  $$
       f(j)\in Qd \quad\Longleftrightarrow\quad
              f(j)w\in Qdw\quad\Longleftrightarrow\quad j\in QT_w
              \qquad (j\in J).                                  \tag{79}
  $$
* Project $\nu$ to $(d,J,f,T)$ and $(s,T)$. Project $\nu_w$
  in the same two ways using $T_w$. The sum of the two squared
  Hellinger distances is $O(t+n^{-10})$.

The law of $s$ also satisfies the following exponential estimate,
even for words outside the stated range:
$$
             \mathbb E_\nu \exp\{\beta(r_s-r_{ws})\}
                                  \le e^{10\beta h_w}.           \tag{80}
$$

**One section for a list.** On the cubic sequence let the sum of
the lengths of a prescribed list of nonempty words be
$o(n^2/\log(n+1))$. Choose $\beta/\log(n+1)$ tending to infinity
sufficiently slowly. With probability $1-o(1)$ a single sample
$(d,J,f,s)$ satisfying (77)–(78) admits, for every word $w$ in
the list, replacements $s'$ and $(d',J,f')$ such that
$$
 \begin{gathered}
       dws'=ds=d'ws,\qquad Qws'=Qs'=Qs=Qws,\\
       f(j)ws'=j=f'(j)ws\quad(j\in J),\qquad
       r_{dw}=r_d,\quad r_{d'w}=r_{d'} .                         \tag{81}
 \end{gathered}
$$
Both replacements have the bounds in (78) and the membership
test (79). In particular both have exactly the same set of
outputs needing extra representatives, $J\setminus QT$.
Every word $d,d',s,s'$ has length $o(n^3)$ and rank $R+o(n)$.
The same zero-set argument as after (69) proves this claim.
In the replacement keeping $s$ the domain of $f'$ must be $Qs$,
so it really is the original $J$.

The full transformation observation in
[PR 43, Section 13](https://github.com/dongxuelian2/cerny-direct-attack/blob/daa57fbc47fcd298e484ed195c115c6defb89084/drafts/pr-43.md#13-inserting-a-word-between-two-random-words)
compares products of two independent laws. Here we use a coupling.
This gives an actual inverse on all outputs, including every
output not in the image of the product. Neither the map $f$
nor its restriction to $J\setminus QT$ is asserted to be a word.

### 15.1. Moving a partial inverse

Use rows $i=(d,J,f)$, where $J\subseteq Q$ and $f:J\to Q$ is
any injection. Use words $s$ as columns, and let
$E(i)=|f(J)\setminus Qd|$. The predicted answer is the
transformation $T=ds$, with $N=n^n$ possible answers. In
particular **the answer does not use $J$ or $f$**. Take the
predictions of Section 14 with no additional label $D$,
uniform column floor $\eta/N$, $\eta=n^{-20}$. The payoff is
$$
  \begin{aligned}
   &\exp\{\beta F(i,s)\}
        \sqrt{l_i(T)/r_s^*(T)}\,
           \mathbf1_{\{ f(j)s=j\ (j\in J)\}},\\
   &F(i,s)=2r_{ds}-r_d+r_s+|J|-\tfrac12 E(i)+6h_s-4h_d .
  \end{aligned}                                                  \tag{82}
$$
As in Section 14 take a saddle, write $\pi,\mu$ for the two
laws on indices and $V$ for the value. Use shortest words for
the actions. Weight $\pi\otimes\mu$ by the payoff divided by
$V$ to define $\nu$.

For the moment define $\widetilde\nu_w$ without discarding any
indices. In the density of $\nu$ replace $ds$ by $dws$ in
both the rank and the prediction, and use $f(j)ws=j$ in the
indicator. Leave all other terms unchanged. Write $m$ for the
total mass. As before put $t=\beta h_w$.

The row $(dw,J,fw)$ can play any prediction if $fw$ is injective.
Otherwise this row of the new measure has zero mass. The changes
$r_d-r_{dw}$ and $E(i)-E(dw,J,fw)$ are nonnegative. Together
with the extra cost $4h_w$ they give the following bound on
the new density at this row relative to the normalized payoff
of the extended row playing the original prediction:
$$
         \exp\{4t-\beta(r_d-r_{dw})
                       -\tfrac12\beta(E(i)-E(dw,J,fw))\}.        \tag{83}
$$
The bound is a multiplier, so it applies also at zeros.
In particular, in the notation of (76) we have
$\|u_i\|_2\le e^{4t}$. In the other direction use the column
$ws$. For each $s$ the mean $z_s$ of the new density over
$\pi$, even with any allowed column prediction, is at least
$$
                   b_s=\exp\{\beta(r_s-r_{ws})-6t\}.
$$
Thus $\mathbb E_\mu b_s\le m\le e^{4t}$, proving (80).

For $t\le1$ we obtain the two projection bounds for
$\widetilde\nu_w$ just as in Section 14.3. Explicitly the
first squared distance is at most $e^{8t}+1-2m$ by (73) and
(76), and $m\ge e^{-6t}$. For the other, apply (74) with
$b_0=b_s$, using
$$
 \mathbb E_\mu |z_s-1|=O(t),\qquad
 \mathbb E_\mu(z_s-b_s\sqrt{1-\eta})=O(t+\eta).
$$
Use (74) also at the original columns as in Section 14.2.

### 15.2. Filling every missing output

Work first with the extended row in (83), at its original
prediction. For fixed $j\notin J$, $q\in Q$, consider columns
on which this row succeeds and $qs=j$. The player can extend
$fw$ by assigning $q$ to $j$. This is an injection on the event
in question. Off the event the competitor need only have
nonnegative payoff. The gain in $|J|-\tfrac12 E$ is at least
$1/2$, and the prediction and its answer are unchanged. The
normalized mass of this event for the extended row is at most
$e^{-\beta/2}$ by the maximizing inequality.

Next, if $j\in J$ and $f(j)w\notin Qdw$, for each $q\in Qdw$
with $qs=j$ change the value at $j$ to $q$. Again, whenever
the event of success and $qs=j$ is possible, this is an
injection. The gain is $1/2$ with the same prediction. Summing
both tests over $j,q$ and using (83), outside mass at most
$2n^2 e^{4t-\beta/2}$ one has $J=Qs$, $Qws=Qs$ and
$f(j)w\in Qdw$ exactly for $j\in Qdws$.

By (83) the mass with a strict drop of either integer in that
display is at most $e^{4t-\beta/2}$. Since membership in $Qd$
implies membership in $Qdw$ after applying $w$, equality of
the two exceptional counts gives (79). The argument includes
the empty $w$, giving (77) for $\nu$ with the asserted error.

### 15.3. Length and rank

Use the competing row $d=u$ with uniform prediction and a
uniform choice of a partial injection, of which there are at
most $(n+1)^n$. For each $s$ at least one such choice is a
section. On $Zs$ choose a preimage in $Z$, and on
$Qs\setminus Zs$ choose any preimage. Then
$E=r_s-r_{us}$ and $r_{us}\ge R-h_s$. Hence
$$
 F(i,s)\ge 3R+\tfrac32(r_s-R)+\tfrac72 h_s-4e
          \ge 3R+|r_s-R|+h_s-4e ,
$$
since $r_s-R\ge-h_s$. On the other side play $s=u$ with
uniform prediction. Every successful entry has
$F(i,u)\le 3R+6e-|r_d-R|-4h_d$. This proves
$$
 \begin{split}
   e^{\beta(3R-4e)-3B/2}\le V\le e^{\beta(3R+6e)+B/2},\\
   \mathbb E_\mu e^{\beta(|r_s-R|+h_s)}
                                 \le e^{10\beta e+2B}.           \tag{84}
 \end{split}
$$

Discard $|r_s-R|+h_s>12D_*$. Its $\mu$-probability is at most
$e^{-2\beta e-10B}$. For the new measure one must check the
column mass as well. The successful entries of its exponent
satisfy
$$
  2r_{dws}-r_d+2r_s+6h_s-4h_d
               \le 3r_s+6h_s-|r_d-r_s|-4h_d .
$$
The discarded mass for $\widetilde\nu_w$ is at most
$e^{-2\beta e-10B}+O(t)$, by the estimate on
$\mathbb E_\mu |z_s-1|$. On the remaining columns use
$|J|\le r_s$ and the last display. The density is bounded by
$$
       \exp\{\beta(91D_*-|r_d-R|-4h_d)\},
$$
using (84) and $\sqrt{N/\eta}\le \exp(B/2+10\log n)$.
Discarding $|r_d-R|+4h_d>105D_*$ costs at most $e^{-14B}$.
Now
$$
         R-h_d-h_w-h_s\le r_{dws}\le r_s,\qquad h_w\le D_* .
$$
These estimates give (78) with $T_w$ as claimed. Restrict
$\widetilde\nu_w$ by these bounds and Section 15.2 to get
$\nu_w$. The squared distance on each projection to the
restriction is at most the discarded mass. This proves
Theorem 21. $\square$

## 16. Prescribing a trajectory inside the factorization

Here is a way to use both transports at once. Fix an input $x_0$,
a state $p$ at the cut and a final output $j_0$. We will prescribe
an actual walk of this input on either side of the cut. We also
keep the merger times of the other inputs with one another
**along the word**, in the following sense.

For a word $z$ of length $l$ let its record consist of

* its length and full transformation,
* the kernel partition of its prefix of length $i$ for every
  $0\le i\le l$,
* the image of $Q$ under the remaining suffix at every such $i$.

This specifies the first time any two inputs become equal along
$z$. In contrast, $\mu$ below is the shortest possible merging
length using arbitrary words, as in (1).

Consider a path $w$ of length $L$ with starting state $p_0$ and
endpoint $p_L$. Write $v_i$ for its prefix of length $i$ and
$u_i$ for its remaining suffix, and $p_i=p_0v_i$. Suppose we use
a product $dws$, a section at the end given by $fw$ on $J=Qs$,
and $f(j_0)=x_0d=p_0$. The following arrays are indexed by the
cuts of the path:
$$
 \begin{aligned}
   a_i(x)&=\mu(p_i,xdv_i)                         &&(x\in Q),\\
   b_i(j)&=\mu(p_i,f(j)v_i)                        &&(j\in J),\\
   c_i(j)&=\max\{\mu(p_i,x):xu_i s=j\}             &&(j\in Q).
 \end{aligned}                                                     \tag{85}
$$
Use zero for an empty maximum. Write $\mathcal V(d,f,w,s)$ for
the sum of the absolute changes of **all** entries of these
arrays over consecutive cuts. It counts original letters, without
a normalization by $n^2$. We will not truncate $\mu$.

**Theorem 22.** Work on the cubic sequence. For any $x_0,p,j_0$
and any two prescribed lists of paths, one starting at $p$ and
one ending at $p$, suppose
$$
            L_*=\sum_{\text{both lists}}(|w|+n)
                          =o(n^2/\log(n+1)).                       \tag{86}
$$
There is one product $ds$ with $x_0d=p$, $ps=j_0$ and a section
$f$ on $J=Qs$ with $f(j_0)=p$ satisfying (77). For each path
there is a product $D w S$ with **exactly the same record** as
$ds$ and a map $g:J\to Q$ as follows.

* For an outgoing path take $D=d$, $g=f$. The new word $S$
  has length $|s|-|w|$.
* For an incoming path take $S=s$. The new word $D$ has length
  $|d|-|w|$, and $g(j_0)=x_0D$ is the prescribed starting state.

For either choice, $x_0D=p_0$, $p_L S=j_0$ and
$$
 \begin{gathered}
  r_D=r_{Dw},\qquad QwS=QS=J,\qquad g(j)wS=j\quad(j\in J),\\
  g(j)\in QD\ \Longleftrightarrow\
        g(j)w\in QDw\ \Longleftrightarrow\ j\in Qds .              \tag{87}
 \end{gathered}
$$
All the words $D,S,d,s$ have length $o(n^3)$, and their ranks
and that of $ds$ are $R+o(n)$, uniformly. One can arrange
$$
                      \sum_{\text{both lists}} \mathcal V(D,g,w,S)
                                      = O(n L_*).                 \tag{88}
$$

In particular, for a fixed number of linear paths, (88) gives
$O(n^2)$ total change in the full merging lengths over all the
cuts, inputs, representatives and maxima together. The contribution
allowed just by (1) in the decreasing direction for the first two
arrays is already of this order. On a loop at $p$ one can ask
for both directions of replacement using the same initial sample.
In (87) the middle path preserves both ranks all the way through,
by monotonicity. The cost in (86) concerns the given paths only.

### 16.1. The number of possible records

Up to length $n^4$ the record has $\exp(O(n\log(n+1)))$ possible
values. The prefix kernels coarsen. Encode every union of two
classes by its time and two names of elements, using a succession
of binary unions at the same time for a larger merger. There are
at most $n-1$ unions. The suffix images increase with the cut,
so one entry time for each state suffices. The transformation
itself costs at most $n\log n$ in the logarithm.

Use one common answer for longer words. The answer factors
through a finite monoid by retaining words through length $n^4$
literally and sending all longer words to a zero. We can also
include in the record any further prescribed observation of the
whole word with $\exp(O(n\log(n+1)))$ possible values up to that
length. Denote the answer by $k(z)$ and its number of values by
$N$. The truncation in length will not apply to the products
obtained in the proof.

### 16.2. One game at each state

Keep the prescribed endpoints $x_0,j_0$. At state $p$, play (82)
under the restrictions
$$
       x_0 d=p,\quad j_0\in J,\quad f(j_0)=p,\quad ps=j_0 .
$$
Use the record $k(ds)$ as the predicted answer. As in Section 14
take shortest representatives in the joint monoid and use the
floor $n^{-20}/N$. Write
$$
 \begin{aligned}
  A_p(d,f)&=n^{-2}\left(\sum_{x\in Q}\mu(p,xd)
                               +\sum_{j\in J}\mu(p,f(j))\right),\\
  C_p(s)&=n^{-2}\sum_{j\in Qs}\max_{xs=j}\mu(p,x).
 \end{aligned}
$$
Multiply (82) by
$$
                      \exp\{\omega(A_p(d,f)+C_p(s))\},            \tag{89}
$$
where $0<\omega\le1$. All these scores together are at most
$2n$, since $\mu(x,y)\le\binom n2$ by a shortest path on pairs.
Define $V_p,\pi_p,\mu_p,\nu_p$ as in Section 15 for this game,
using $\mu_p$ for the column law. The first projection of $\nu_p$
retains the row and the record. The second retains the column
and the record.

We give the cost bounds to justify the use of the long record.
Let $B'=n\log(n+1)+\log N$, $e'=e+b\Delta$ and
$D_*=e'+B'/\beta$. Take $\beta\ge100\log(n+1)$. The analogue
of (84) is
$$
 \begin{split}
   e^{\beta(3R-7e')-3B'/2}
            &\le V_p\le e^{\beta(3R+6e')+3B'},\\
   \mathbb E_{\mu_p}e^{\beta(|r_s-R|+h_s)}
            &\le e^{13\beta e'+5B'} .                           \tag{90}
 \end{split}
$$
Indeed in the competing row use $d=u r$ with a route $r$ of
length at most $\Delta$ to send $x_0u$ to $p$. We have
$r_d\le R$ and $r_{ds}\ge R-b\Delta-h_s$. We can again select
a section with $E=r_s-r_{ds}$, including the prescribed choice
at $j_0$. Use the uniform law on the allowed partial injections.
The lower estimate in Section 15.3 loses at most
$(5/2+4)b\Delta$ in $F$. For the competing column use $s=u r'$
with a route from $pu$ to $j_0$, so $r_s\le R$, $h_s\le e'$.
The extra logarithm from (89) is at most $2n$.

In particular outside $\nu_p$-probability $O(n^{-10})$
we have, uniformly in $p$,
$$
        |r_s-R|+h_s\le 18D_*,\qquad |r_d-R|+4h_d\le 180D_* .       \tag{91}
$$
The first estimate follows from (90). On these columns, using
$|J|\le r_s$, $F\le 3r_s+6h_s-|r_d-r_s|-4h_d$ and the prediction
floor as in Section 15.3 bounds the density by
$\exp\{\beta(150D_*-|r_d-R|-4h_d)\}$. This gives the second
estimate. The section and (77) hold outside the same order of
error. In Section 15.2 a missing entry cannot be $j_0$, and
$f(j_0)=x_0d$ never needs correction. Each change can lose at
most one in the logarithm of (89).

### 16.3. A path between the games

For any path from $p$ to $q$ with word $w$ of length $L$ put
$$
       a=\beta h_w+\omega L/n,\qquad
       \delta=10a+\log V_q-\log V_p .
$$
Use the product law $\pi_p\otimes\mu_q$. Form (82) as in the
definition of $\widetilde\nu_w$ in Section 15.1, using the record
$k(dws)$ for both predictions. Use $A_p(d,f)+C_q(s)$ in (89).
Multiply this payoff by $e^{6a}/V_p$ to define a measure
$\lambda_w$ relative to the product law.

For (85) define the nonnegative numbers
$$
   U=A_q(dw,fw)-A_p(d,f)+2L/n,\qquad
   W=C_q(s)-C_p(ws)+L/n .
$$
For $U$ use (1) for the two sets of trajectories. For $W$,
a maximizing input of a fibre before a step maps into the
corresponding fibre after it. Thus each $c_i(j)$ can decrease
by at most one per letter, even under the convention for absent
outputs. In particular on success
$$
             \mathcal V(d,f,w,s)/n^2\le U+W+3L/n .              \tag{92}
$$
This follows by writing the total variation as the signed change
plus twice the sum of the decreases.

Write $m=\lambda_w(1)$ and let $z_s$ be its column density
relative to $\mu_q$. We will see that $z_s\ge1$. Divide each
column by $z_s$ to get a probability law $\lambda'_w$. Then
$$
       1\le m\le e^\delta,\qquad
       \omega\int(U+W)\,d\lambda'_w\le 2(e^\delta-1).
                                                               \tag{93}
$$
To see the row bound, extend $(d,J,f)$ to $(dw,J,fw)$ in the
game at $q$. This has the correct value at $j_0$. As before, if
the extension is not injective its mass is zero. Relative to
the normalized payoff of the extended row at $q$ using the same
prediction, the multiplier is at most
$$
       \exp\{\delta-\omega U-\beta(r_d-r_{dw})
                     -\tfrac12\beta(E(i)-E(dw,J,fw))\}.           \tag{94}
$$
Indeed the charge for $4\beta h_w+2\omega L/n$ is at most $4a$.
The same bound holds on making **any** row prediction on both
sides. Consequently $\int e^{\omega U}d\lambda_w\le e^\delta$.

For the column use $ws$ in the game at $p$. Its anchor condition
is $pws=j_0$. On averaging over $\pi_p$, for any permitted column
prediction, the new density has mean at least
$$
                       \exp\{\beta(r_s-r_{ws})+\omega W\}.
$$
In fact the normalization pays $6a\ge6\beta h_w+\omega L/n$.
In particular $m\ge\mathbb E_{\mu_q} e^{\omega W}\ge1$
and $\delta\ge0$ for every path. Since $z_s\ge1$,
$\lambda'_w\le\lambda_w$ and the column law of $\lambda'_w$
is $\mu_q$. Thus the exponential moments of $\omega U$ and
$\omega W$ under $\lambda'_w$ are each at most $e^\delta$.
The inequality $1+x\le e^x$ proves (93).

Suppose $\delta\le1$. The two projections of $\lambda'_w$,
keeping the answer $k(dws)$, have total squared Hellinger
distance $O(\delta+n^{-20})$ to the **row projection at $p$**
and the **column projection at $q$**, respectively. Indeed
for $\lambda_w$ the row norm in (76) is at most $e^\delta$,
by (94). The first squared distance is at most
$e^{2\delta}+1-2m$. For the columns apply (74) with $b_0=1$
and use $\mathbb E_{\mu_q}(z_s-1)=m-1$. Dividing by $z_s$
only removes mass $m-1$. This proves the claimed order by
the triangle inequality.

We may restrict $\lambda'_w$ to (91) and the equalities on
ranks, images and representatives in (87), with $dws$ in place
of $ds$ in the last test. The projection errors are then
$O(\delta+n^{-10})$. For (91) use the two projection bounds and
$P(E)\le2Q(E)+2\mathsf H^2(P,Q)$ for an event $E$. For (87)
apply Section 15.2 to (94): the two local changes in the
extended row keep the predicted record and cost at most one in
the extra logarithm (89). They still avoid changing the entry
at $j_0$. Thus the exceptional mass here is at most
$(2n^2+1)e^{\delta+1-\beta/2}$. Restricting can only decrease
the integral of the nonnegative variation in (92).

### 16.4. Choosing the replacements

Use (93) in both directions between any two states, taking
routes of length at most $\Delta$. For any given path,
$$
    0\le\delta\le 10(\beta b+\omega/n)(L+\Delta).                 \tag{95}
$$
Choose $\beta/\log(n+1)\to\infty$ sufficiently slowly that
$\beta(L_*+n)/n^2\to0$. Choose $\omega$ tending to zero with
$\beta/n=o(\omega)$ and $\omega(L_*+n)/n\to0$. These choices
are possible by (86). Then $D_*=o(n)$, and the sum of all
the $\delta$ in the lists is $o(1)$. From (92), (93) and
(95) the restricted measure for each path satisfies
$$
                 \int\mathcal V\,d\lambda'_w
                                  =O\big(n(L+n)\big).             \tag{96}
$$
Here and below the starting and ending states in the construction
of $\lambda'_w$ are the actual endpoints of that path.

Sample from $\nu_p$. For an outgoing path the required projection
is the row with the record, and for an incoming path it is the
column with the record. Call its baseline law $P$ and the corresponding
projection of the restricted measure $P'$. Except on a set of
$P$-probability at most
$(1-1/\sqrt2)^{-2}\mathsf H^2(P,P')$ we have $P'\ge P/2$
pointwise. Discard the exceptional sets for both lists and the
failures of (91), (77) and the section condition for the baseline.
The total discarded probability is $o(1)$.

On each remaining projection take a witness minimizing
$\mathcal V$ in the restricted measure over that projection.
The integral of this minimum over the retained baseline samples
is at most twice (96). This holds for either direction, with
the same baseline sample. Summing and using that the mass retained
tends to one proves (88) for some sample.

All lengths are now $o(n^3)$ by (91), (86) and the fixed price,
so equality of records really does include equality of lengths.
The unchanged factor fixes one side of the cut. The length of
the other factor follows by subtraction, and the conclusions
about the rank of the full product follow from (2). This proves
Theorem 22. $\square$

## 17. Any fixed number of exclusions at quadratic separation

We now change the order in which a word is constructed. The
last request comes first in the choice of parameters. Once it
has a positive success probability uniform in its starting
point, we know how many alternatives the preceding request
needs. This gives a joint conclusion for any fixed number of
inputs, with a single law chosen before the inputs are known.

A set $F$ has diameter at most $D$ here if
$\mu(x,y)\le D$ for all $x,y\in F$. The merging words can
depend on the pair. This includes every fibre of any word
of length at most $D$. We use no metric triangle inequality
on states.

**Theorem 23.** On the cubic sequence there is a constant
$\gamma>0$ with the following property. Fix an integer $m\ge1$,
a real $0<\sigma\le\gamma$ and $0<\epsilon<1$. Put
$D=\lfloor\gamma n^2\rfloor$ and $L=\lfloor\sigma n^2\rfloor$.
For all large $n$, for any $a,p\in Q$ there is a law of a
word $W$ of length at most $L$ taking $a$ to $p$.
For **every** list $b_1,\ldots,b_m$ there is an event $E$
of probability at least $c=c(m,\sigma,\epsilon)>0$ such that
for all sets $F_i$ of diameter at most $D$,
$$
 \Pr\big(\exists i:\ b_iW\ne p,\ b_iW\in F_i\mid E\big)
                                                    \le\epsilon.
                                                               \tag{97}
$$
The law includes auxiliary marks. The event uses the inputs
and marks, independently of which sets we will test. There
is no distinctness hypothesis on the inputs. In particular,
if for each $i$ either $p\notin F_i$ or $\mu(a,b_i)>L$,
the probability of simultaneously avoiding all the $F_i$
is at least $c(1-\epsilon)$ without conditioning.

The separation horizon is independent of the number of requests
and of the cost coefficient $\sigma$. For fixed $m$, by letting
$\sigma$ and $\epsilon$ decrease sufficiently slowly one gets
a word of length $o(n^2)$ for simultaneous avoidance, still
with the same **positive quadratic** diameter bound. Here the
positive lower bound on unconditioned probability is asserted
for fixed parameters. For comparison,
[PR 43, Section 33](https://github.com/dongxuelian2/cerny-direct-attack/blob/daa57fbc47fcd298e484ed195c115c6defb89084/drafts/pr-43.md#33-two-other-inputs-and-two-long-forbidden-fibres)
has a stronger $O(n\log n)$ length for two specified inputs.
The present conclusion allows any fixed number and the law of
$W$ works for all tuples.

### 17.1. An operation at one state

Take $\gamma>0$ with $4\gamma<1/P$ where $b=P/n^2$.
We use
[PR 43, Corollary 54](https://github.com/dongxuelian2/cerny-direct-attack/blob/daa57fbc47fcd298e484ed195c115c6defb89084/drafts/pr-43.md#321-a-linear-cost-and-a-quadratic-separation-interval).
For each fixed integer $k\ge2$ there is $C_k$ such that for
any $y$ there is a random word $U_y$ of length at most $C_k n$
fixing $p$ with the following property. For every word $s$
of length at most $L$ fixing $p$ and every $F$ of diameter
at most $D$,
$$
             \Pr(yU_y s\in F\setminus\{p\})\le 1/k.               \tag{98}
$$
Indeed use $Z$ of (2), independent through
$H=\lceil 1/b\rceil-1$, of size at least $\alpha n/2$ for
large $n$. If $p,y$ merge within the linear cutoff of the
corollary, merge and route back to $p$. Otherwise use the
corollary with first input and destination both $p$. The $k$
images of $y$ are independent through $H-n$.
Two successes in (98) would give a merger in $L+D\le H-n$.
Increasing $C_k$ covers both cases, including $y=p$.

Only the final $s$ in (98) needs to be independent of the
choice inside $U_y$. No assertion about the law of $ys$ is
used.

### 17.2. Choosing the stages in reverse order

Route $a$ to $p$ in at most $n-1$ letters. Use $m$ stages,
each allotted $\lfloor L/(2m)\rfloor$ letters. At stage $i$
take $k_i$ alternatives in (98) and put
$$
   t_i=\left\lfloor\frac{\lfloor L/(2m)\rfloor}{C_{k_i}n}
          \right\rfloor,\qquad
   \lambda_i=1-(1-1/n)^{t_i}.
$$
At each of its $t_i$ steps take an independent uniform $y\in Q$
and append an independent draw of $U_y$. The whole schedule
uses only $p,n$ and the chosen parameters. For each fixed
$k_i$, all large $n$ satisfy
$$
             \lambda_i\ge
      c_i=1-\exp\big(-\sigma/(4m C_{k_i})\big)>0 .
$$
Starting at $i=m$ and working down to $1$, take finite $k_i$
so large that
$$
                   \frac{1}{k_i}\le
                     \frac{\epsilon}{m}\prod_{j>i} c_j .         \tag{99}
$$
At this point the constants in the product are already fixed.
There is no estimate required on the growth of $C_k$ with $k$.

For the given tuple let $E_i$ say that at some step of stage
$i$ its sampled state is the current position of $b_i$. Conditional
on the entire history before that stage, the probability is exactly
$\lambda_i$. At each still eligible step the chance is $1/n$.
Thus $E=\bigcap_i E_i$ has probability
$\prod_i\lambda_i\ge\prod_i c_i$.

On $E_i$, expose the past up to and including the sampled state
at the **first** such step, and expose all later operations.
The draw of $U_y$ at this step still has its prescribed law.
In this argument we condition on $E_1,\ldots,E_i$ only.
In particular we have not tested whether the later selections
take place. By (98),
$$
 \Pr(E_1\cap\cdots\cap E_i,\ b_iW\in F_i\setminus\{p\})
                         \le \frac{\prod_{j\le i}\lambda_j}{k_i}.
$$
Intersecting the event on the left with the remaining selections
can only decrease the probability. Divide by $\Pr(E)$ and use
(99). The result is at most $\epsilon/m$ for each $i$,
proving (97). The route and stages fit within $L$ for large $n$.
$\square$

## 18. Simultaneous comparisons after different long continuations

We can also leave the destination free and ask for small
probabilities of specified **relations between outputs**.
In particular the two outputs in a forbidden pair can be
taken after different words. The test can use the law but
does not see the draw.

**Theorem 24.** On the cubic sequence fix an integer $m\ge2$,
$K\ge1$, $\epsilon>0$, $\sigma>0$, and a length bound
$M=o(n^3)$. For any $a_1,\ldots,a_m\in Q$ there is a law of
$W$, $|W|\le \lfloor\sigma n^2\rfloor$, such that for all
choices of words $s_i$ of length at most $M$ and relations
$G_{ij}\subseteq Q\times Q$, $|G_{ij}|\le Kn$, $i<j$,
$$
   \Pr\big(\exists i<j:\ a_iW\ne a_jW,\
              (a_iWs_i,a_jWs_j)\in G_{ij}\big)\le\epsilon.        \tag{100}
$$
Moreover for some constant $C$ depending on the fixed
parameters and the sequence, each $B\subseteq Q$ satisfies
$$
     \Pr(a_iWs_i\in B)\le
                       C\big(|B|/n+(M+n^2)/n^3\big).              \tag{101}
$$
The law in this theorem may depend on the input tuple.
The constants are uniform in that tuple. The two sides of a
relation can have unrestricted degrees, and loops are allowed.

For example take any bounded number of inputs independent
through a fixed positive quadratic time. There is a law with
$|W|=o(n^2)$ for which the probability in (100) is $o(1)$
uniformly for all the displayed continuations and relations,
**without** the test $a_iW\ne a_jW$. This follows by a slow
diagonal choice of the fixed parameters, taking $\sigma$
below the independence coefficient. In particular for any
one prescribed subcubic word, all these inputs still have
different images after the continuation with probability
$1-o(1)$. Taking the graph of any function as $G_{ij}$ rules
out predicting one output from the other, even for unequal
continuations.

### 18.1. Keeping the later factors independent

We may take $0<\sigma,\epsilon\le1$. Use $m$ stages, giving
each at most $\lfloor\sigma n^2/m\rfloor$ letters. Stage $i$
has a parameter $\eta_i>0$, chosen below. At each step choose
a fresh uniform state $a$ and a fresh uniform $p\in Z$.
Use (35) to send $a$ to $p$ in at most $C_i n$ letters with
the indicated dispersion parameter $\eta_i$. Put
$$
  t_i=\left\lfloor \frac{\lfloor\sigma n^2/m\rfloor}{C_i n}
                 \right\rfloor,\qquad
  \lambda_i=1-(1-1/n)^{t_i},\qquad
  c_i=1-e^{-\sigma/(2m C_i)} .
$$
Use $t_i$ steps. For large $n$, $\lambda_i\ge c_i>0$.

Here are the rows for (35). For each step of stage $i$
and each possible $a$, condition on the earlier stages
having selected their designated trajectories, and on this
being the first selection of $a_i$ in stage $i$, at state
$a$. As before, selection means that the sampled state
equals the current position. Take $r_a$ to be the average
of the conditional laws of the current positions of $a_j$,
$j>i$. At null events or $i=m$ use any probability row.
The previous step laws suffice to compute these rows.
For each possible $p$ use (35) at $r_a,a,p$. The draws of
the operations at different steps are independent. In
particular later operations use no information about
whether this step selected anyone.

Write $E_i$ for selection in stage $i$, $A_i=\bigcap_{j\le i}E_j$
and $E=A_m$. Then $\Pr(A_i)=\prod_{j\le i}\lambda_j$.
We use as the law of $W$ the concatenation **conditioned on**
$E$. In the proof write $\mathbb P$ for the original law of
the experiment and $W_0$ for its concatenation. For any event
$B'$,
$$
     \mathbb P(B'\mid E)\le
       \Lambda_i^{-1}\mathbb P(B'\mid A_i),\qquad
                     \Lambda_i=\prod_{j>i}c_j .                  \tag{102}
$$
The multiplier does not use $C_i$.

Conditional on $A_i$, on the step and state $a$ of its
first selection, and on the entire remaining word $v$ after
that step, $p$ is uniform on $Z$. For each $j>i$, conditional
also on $p$, the position $y$ of $a_j$ immediately after
this operation satisfies
$$
             \mathbb P(y=q\mid A_i,\text{step},a,v,p)
                                       \le m\eta_i\quad(q\ne p).
                                                               \tag{103}
$$
This uses the nonnegativity of the rows in the average
defining $r_a$. It would in general be invalid to fix
the actual positions of the companions before applying (103).

For any $s$ of length at most $M$ and any set $B$ the chance
that $pvs\in B$, under the conditioning before drawing $p$,
is bounded by
$$
                  |B|/R+\delta_n,\qquad
           \delta_n=b(\sigma n^2+M)/R=o(1).                      \tag{104}
$$
The rank loss on $Z$ is at most $b(|v|+|s|)$ by (2).
The set $B$ in (104) may depend on $v$. Equations
(102) and (104) give (101).

### 18.2. Removing large degrees at the correct stage

Fix a tolerance $\theta=\epsilon/(10m^2)$.
In reverse order of $i$, choose an integer $D_i$ so large
that
$$
                       2K/(\alpha D_i)\le\theta\Lambda_i .
$$
In each relation discard pairs incident at coordinate $i$
to a vertex of degree greater than $D_i$, using the
corresponding side of the relation. These vertices form a
fixed set of size at most $Kn/D_i$ in that coordinate.
By (102) and (104) at **its own** stage their cost per
relation is at most $\theta+o(1)$. Do this at both ends.
Call the remaining relation $G'_{ij}$.

For $j>i$, at the first selection in stage $i$ consider
the outputs with more than $B_i$ preimages under $vs_j$.
There are at most $n/B_i$ of them. In the first coordinate
their neighbours in $G'_{ij}$ number at most $D_j n/B_i$.
Choose $B_i$ so large that
$$
               2\max(1,\max_{j>i} D_j)/(\alpha B_i)
                                         \le\theta\Lambda_i ,
$$
using one for the maximum when $i=m$. By (104) this
exceptional event for $pvs_i$ costs at most
$\theta\Lambda_i+o(1)$ under $A_i$. Otherwise at most
$D_i B_i$ states $y$ have
$(pvs_i,yvs_j)\in G'_{ij}$. When the two trajectories
are different at the end of $W_0$, we must have $y\ne p$
at this step. Apply (103) and choose $\eta_i$ so small that
$$
                        m\eta_i D_i B_i\le\theta\Lambda_i .
$$
Only now take $C_i$ from (35) and fix $c_i$. All the
parameters needed for earlier stages are available. This
explains why even very large constants in (35) cause no
circularity.

Applying (102) to these last two costs and restoring the
discarded vertices gives error at most $4\theta+o(1)$
per pair. A union bound proves (100). $\square$

## 19. A common return inside a tuple orbit

We now allow the number of inputs to grow as a power of $n$.
Place the constraint on the **range of the tuples**. Every
tuple used in the argument must lie in a fixed short image.
When a selected coordinate has been moved in several different
ways we use the same final return on all its alternatives.
This has two effects. It preserves their separation with an
and it reduces a long test to a
small set of points on the range.

We use the product constraints of
[PR 41, Part 18](pr-41.md#one-law-for-many-prescribed-inputs),
[T-PAIR-FANS](../research/thm-pair-fans.md) and
[T-UNIVERSAL-RECORDS](../research/thm-universal-records.md).
The range restriction also permits different long words on
the two coordinates of a pair. Two details remove the need
to separate the initial inputs. We maximize a weighted sum
that rewards coincidences. On slices where a coincidence
cannot be forced in one step, reverse the two coordinates of
the fan and count the common outputs as in
[PR 43, Corollary 54](https://github.com/dongxuelian2/cerny-direct-attack/pull/43).
This changes the separation time of the alternatives from
the short time available on the slice to the full time of
an independent set.

### 19.1. Finite bounds

Suppose $n\ge2$, $v$ has a point $p_0\in Qv$ satisfying (9)
with $a=p_0$ and horizon $B$. Choose a word $d$ and put
$Y=Qd$. Fix integers $T\ge1$, $2\le j\le n$ and a set
$Z$ of size $R\ge 1$ independent through $T$. Put
$$
   b_0=\Delta+|d|,\quad
   c=(\lceil jn/R\rceil-1)(2n+|v|)+\Delta,\quad
   b_1=c+b_0,\quad
   l=\lfloor (T-b_0)/b_1\rfloor\ge1,\quad
   A=\exp(3m\log(n)/l).
$$
Assume $c\le B$. For a set $D$ write
$$
       K_Y(D)=|Y\cap D| .
$$

**Lemma 25.** Suppose $m\ge1$ and fix $a_1,\ldots,a_m$.

1. Prescribe $aW=p$ for $p\in Y$. There is a law with
   $|W|\le T$, $QW\subseteq Y$, $aW=p$, and
   $$
       \Pr(a_iW\in D\setminus\{p\})\le (A/j) K_Y(D)
                               \qquad (i\le m,\ D\subseteq Q).   \tag{105}
   $$
2. Without a prescribed output there is a law
   with $|W|\le T$, $QW\subseteq Y$, such that
   $$
     \begin{aligned}
       \Pr(a_iW=x)&\le A/R                       &&(x\in Y),\\
       \Pr(a_iW=x,\ a_kW=y)&\le A/(Rj)
                  &&(x,y\in Y,\ x\ne y).
     \end{aligned}                                               \tag{106}
   $$
   Neither assertion requires any initial separation.

All costs include the returns. In particular $d$ can depend
on the prescribed destination.

**Proof.** For $b_0\le t\le T$ use the set of tuples
$(a_1g,\ldots,a_m g)$ reached in at most $t$ letters with
$Qg\subseteq Y$, additionally requiring $ag=p$ in part 1.
This set is nonempty. In part 1 route $a$ to a preimage
of $p$ under $d$, then apply $d$. In part 2 just apply $d$.
Use nonnegative measures $\nu$ on these tuples giving mass
at most one to each product of $m$ sets of diameter at
most $T-t$. Write $\rho$ for the number of coordinates
minus the number of distinct entries, including the fixed
coordinate $p$ in both counts in part 1. Let
$$
                 V(t)=\max_\nu\int n^{2\rho}\,d\nu .
$$
Singletons and $0\le\rho\le m$ show
$1\le V(t)\le n^{3m}$. The tuple sets grow and the list of
constraints shrinks, so $V$ is nondecreasing. At one of the
$l$ steps of size $b_1$ starting at $b_0$,
$$
                       V(t+b_1)\le A V(t).                        \tag{107}
$$
Choose a maximizing measure at this $t$, and use
$n^{2\rho}\nu/V(t)$ as the probability law. One common word
of length at most $b_1$ applied to any submeasure preserves
the product inequalities at $t+b_1$. Indeed the inverse
of a set of diameter at most $T-t-b_1$ has diameter at most
$T-t$, by (1). To return to the permitted tuples we will
end the word in $d$ and in part 1 fix $p$.

Consider a slice at a fixed ordered pair $(x,y)$ of
distinct entries, with $x=p$ in part 1. If $\mu(x,y)\le c$,
merge them and then use the route and $d$ to restore the
prescribed state in part 1, or just append $d$ in part 2.
This raises $\rho$ by at least one everywhere on the slice.
By (107) the probability of the slice is at most $A/n^2$.

Otherwise apply T-PAIR-FANS to $(y,x)$ through $c$.
In at most $c-\Delta$ letters this gives one common first
output and $\lceil jn/R\rceil$ second outputs independent
through $\Delta$. Route the common output in turn to each
$z\in Z$. For each such $z$ the second outputs stay distinct.
Among the resulting at least $jn$ pairs, one second state
occurs with at least $j$ different $z$. Returning to the
order $(x,y)$, in time $c$ we have a common first state
and $j$ second states **in $Z$**. No separation through the
unused part of $T$ was required of $x,y$.

For (105) append the same route from the common first state
to a preimage of $p$ and append $d$. The $j$ outputs at
coordinate $i$ are independent through $T-t-b_1$. So the
**sum** of these $j$ transports of the slice is feasible at
$t+b_1$. Only one can contribute to any product, and $\rho$
cannot decrease in any transport. Now (107) bounds the
probability at the chosen $y\ne p$ by $A/j$ in both cases.
Summing gives (105).

For the first line of (106), from the slice at $x$ route
$x$ to each $z\in Z$, then append $d$. The $R$ outputs
are independent through $T-t-b_1$, by the common last word
and $b_1\ge |d|$. Sum the transports as before. For the
second line on a slice with $\mu(x,y)>c$, send the common
first state just obtained to
each $z\in Z$ by a route followed by $d$, giving first
output $zd$. At most one $z$ contributes to a product and
for that $z$ at most one of its $j$ second outputs can
contribute. This gives $Rj$ copies. For the merging case
use $Rj\le n^2$. Choose a realizing word for each tuple.
$\square$

### 19.2. Choosing the return

For $L\ge0$ define
$$
    H_Z(D,L)=\max_{|s|\le L}|Zs\cap D|.
$$
When $Z$ is independent through $L$ and
$2n\lceil\log_2(n+1)\rceil\le L\le n^2$, there is a word $d_0$ of length
at most $L$ with
$$
      |Qd_0\cap D|\le A_0 H_Z(D,L)\quad(D\subseteq Q),\qquad
      A_0=O\big((n/R)(1+n^2\log^2(n+1)/L)\big).                   \tag{108}
$$
Indeed use the row $(n/R)\mathbf1_Z$ in (AA2) of
T-UNIVERSAL-RECORDS, taking $D_0=\lceil\log_2(n+1)\rceil$
steps there and parameter
$\min(n,\lfloor L/(nD_0)\rfloor)$. That construction gives
a convex combination of the transported rows through $L$
bounded below on $Qd_0$ by the parameter divided by $4nD_0$.
Testing the row on $D$ proves the displayed estimate.
It is the same $d_0$ for all tests.

If necessary append a route $r$ of length at most $\Delta$
so that $p\in Qd$ for $d=d_0 r$. If $Z$ is independent through
$L+\Delta$, we get simultaneously
$$
                 K_Y(D)\le A_0 H_Z(D,L+\Delta).                  \tag{109}
$$
Indeed apply (108) to $r^{-1}D$ and use injectivity of $r$
on each $Zs$ with $|s|\le L$. Another useful test is
$D=s^{-1}U$ for an arbitrary word $s$. By (2), provided
$Z$ is independent through $L+\Delta$,
$$
       |Y\cap s^{-1}U|\le A_0\big(|U|+b(L+\Delta+|s|)\big).       \tag{110}
$$
Only the time on the right is charged for this word $s$.
It does not occur in $b_1$ of Lemma 25.

### 19.3. Polynomially many requests

On the subsequence of
[T-POLYNOMIAL-RELATION](../research/thm-polynomial-relation.md)
take $0<\xi\le1$ so that (9) holds with
$|v|\le n^{2-\xi}$, $B=n^{2-o(1)}$. Keep $Z,R,b$ of (2)
at the fixed price. We use natural logarithms except for
$\log_2$.

**Theorem 26.** Fix positive constants $\epsilon,\lambda,\delta$
with
$$
                      \epsilon+\lambda<\delta<\xi/2 .
$$
Let $T=\lfloor n^{2-\epsilon}\rfloor$,
$L=\lfloor n^{2-\delta}\rfloor$, and $1\le m\le n^\lambda$.
Given $a,p,a_1,\ldots,a_m$ with $\mu(a,a_i)>T$ there is a
law of $|W|\le T$ with $aW=p$ and
$$
       \Pr(a_iW\in D)\le
             O\big(n^{2\delta-\xi}\log^2(n+1)\big)
                         H_Z(D,L+\Delta)                         \tag{111}
$$
for every $i$ and every $D\subseteq Q$. In particular for a
constant $\gamma>0$ independent of the exponents one may set
$H_Z(D,L+\Delta)\le1$ on the right for **every** $D$ of
diameter at most $\gamma n^2$. One may also use $D=s^{-1}U$
and replace this factor by $|U|+b(L+\Delta+|s|)$.

To prove this take (109) and
$j=\lfloor n^{\xi-\delta}\rfloor$. Then
$b_1=O(n^{2-\delta})$, $l=\Omega(n^{\delta-\epsilon})$
and $A=1+o(1)$. Equation (105) proves (111).
For the diameter assertion use $2\gamma<1/P$ and (2).
The last substitution is (110).

Suppose in addition that
$$
                        2\delta+\lambda<\xi .                    \tag{112}
$$
One word suffices to keep each $a_i$ out of its own such
set. In fact the **total** number of requested exclusions
may be as large as $n^\theta$ for any $\theta<\xi-2\delta$,
using the same $m$ starting points. This is the union bound
in (111). In particular the conclusion is available whenever
$2\epsilon+3\lambda<\xi$, by a choice of $\delta$. This
extends the fixed list in
[R-PRESCRIBED-POINT](../research/cor-prescribed-point.md).

For completely arbitrary tuples the same proof using (105)
at length at most $T$ proves (111) for the event
$$
                         a_i W\in D\setminus\{p\}.                \tag{113}
$$
The use of $D\setminus\{p\}$ matters for inputs already equal
to the distinguished one. There is no cost per merged input.

### 19.4. A law for all $n$ inputs on one prescribed union

Here the test comes before the law, but **no** list of
starting points is needed. We will return to two images
at different costs. The outer return makes the list of
possible hits small. The inner return of Lemma 25 disperses
that list, including against the pullbacks by all subsequent
outer returns.

**Theorem 27.** Put $\zeta=\xi/100$. There is a constant
$\gamma_0>0$ such that, for all large $n$, given $a,p$
and $F\subseteq Q$ with
$$
     \max_{|s|\le \lfloor\gamma_0 n^2\rfloor}|Zs\cap F|
                                                    \le n^\zeta ,
                                                               \tag{114}
$$
there is a law with $aW=p$,
$$
      |W|\le n^{2-\zeta},\qquad
      \max_{x\in Q}\Pr(xW\in F\setminus\{p\})\le n^{-\zeta}.
                                                               \tag{115}
$$
In particular $F$ may be a union of at most $n^\zeta$ sets
of diameter at most $\gamma_0 n^2$. For a union of fibres
of one longer word $s$, (114) also holds if the number of
selected fibres plus $b(|s|+\gamma_0 n^2)$ is at most
$n^\zeta$. This follows from (2).

Take $4\gamma_0<1/P$. Use (109) at length
$L_0=\lfloor n^{2-5\zeta}\rfloor$ to get an outer return
$d$ with $p\in Y=Qd$. Then
$$
             |Y\cap F|=O(n^{6\zeta}\log^2(n+1))\le n^{10\zeta}.
$$
Route $a$ to a preimage of $p$ under $d$ and apply $d$.
This fixes the initial condition for the experiment.
Let $r$ denote one fixed route from $p$ to a preimage
of $p$ under $d$.

Use (113) with $\lambda=10\zeta$, $\epsilon=20\zeta$,
$\delta=40\zeta$ on the entire list $(Y\cap F)\setminus\{p\}$
with distinguished input and destination both $p$.
If the list is empty the first route and return already
suffice. Otherwise obtain a word law $U$ fixing $p$ with
$|U|\le n^{2-20\zeta}$. For **every** word $s$ fixing $p$
of length at most $\gamma_0 n^2/2$ and each listed $x$,
$$
                    \Pr(xUs\in F\setminus\{p\})\le n^{-3\zeta}.
                                                               \tag{116}
$$
Indeed apply (113) to the preimage of $F\setminus\{p\}$ by
$s$. It omits $p$ and its $H_Z$ in (111) is at most $n^\zeta$,
by (114) and injectivity on $Z$ through the relevant lengths.
The factor in (111) is $O(n^{-20\zeta}\log^2(n+1))$.
It is essential here that the choice of law does not use
the continuation $s$.

After the initial return take $J=\lceil n^{2\zeta}\rceil$
independent steps $U r d$ and stop at a uniform one of the
$J$ step ends, independently of the words. Even the entire
sequence has length $O(n^{2-3\zeta})$. Every step fixes $p$.
For a fixed initial state $x$, its first visit to
$F\setminus\{p\}$ at one of the indicated ends contributes
at most $1/J$ to the probability of a hit at the stopping
time. Conditional on the prefix up to that first visit,
the current state belongs to our list. At any prescribed
later step end the probability of a hit is at most
$n^{-3\zeta}$ by (116), using the first fresh $U$ and
conditioning on the remaining word through that end. Hence
the total probability is at most $1/J+n^{-3\zeta}$.
The same experiment works for every $x$. $\square$

One can in particular take a union of long tests given
in advance, route one input into it and keep any prescribed
set of fewer than $n^\zeta$ other inputs out of the union,
provided they cannot meet the distinguished input in the
available length. The first visit is charged only once.
No factor for the number of subsequent step ends is lost.

### 19.5. Relations after two different words

In (106) each **point** is charged at the scale $1/R$.
This saves a factor in lifting a sparse graph. The points
with many preimages can be paid for with the first marginal,
once per coordinate.

**Theorem 28.** Use the subsequence of Theorem 26. Take
$\lambda,\epsilon>0$ and $\epsilon+\lambda<\delta<\xi$,
with the same $m,T,L$ as there. Given $a_1,\ldots,a_m$,
there is one law of $|W|\le T$ with the following property.
For any words $s_i$ of length at most $M$ and sets
$G_{ik}\subseteq Q^2$ for $i<k$, the probability that
$$
        (a_iWs_i,a_kWs_k)\in G_{ik}
        \quad\text{for some }i<k\text{ with }a_iW\ne a_kW
$$
is at most
$$
   \frac{2mAA_0}{R}\, b(L+\Delta+M)
       +\frac{4AA_0^2}{Rj}\sum_{i<k}|G_{ik}|,                    \tag{117}
$$
where $A=1+o(1)$, $A_0=O(n^\delta\log^2(n+1))$ and
$j=\lfloor n^{\xi-\delta}\rfloor$.

In particular suppose $M\le n^{3-\tau}$, $0<\tau\le1$,
$|G_{ik}|\le n^{1+c}$, $c\ge0$, and
$$
           \delta+\lambda<\tau,\qquad 3\delta+2\lambda+c<\xi .
$$
Then the failure probability is polynomially small.
A graph can for example be equality of the
two outputs after the two different continuations. It can
also test any prescribed list of pairs of nearby states
with the stated cardinality. The law precedes these choices.

**Proof.** Use (109) and part 2 of Lemma 25 as in Theorem 26.
For $c_i(q)=|Y\cap s_i^{-1}\{q\}|$, apply (110) to the
set of $q$ for which $c_i(q)>A_0$. This gives
$$
              \sum_q(c_i(q)-A_0)_+\le A_0 b(L+\Delta+M).
$$
Thus the states of $Y$ in fibres larger than $2A_0$ number
at most twice the right hand side. Sum the first bound of
(106) over these states and over $i$. Off these events
the lift of $G_{ik}$ to $Y^2$ has size at most
$4A_0^2|G_{ik}|$. Use the second bound of (106) on this
lift, counting only distinct preimages. This proves (117).
Finally the two terms in (117) are respectively
$O(n^{\lambda+\delta-\tau}\log^2(n+1))$ and
$O(n^{2\lambda+3\delta+c-\xi}\log^4(n+1))$. $\square$

## 20. Moving a cancellation before the long word

A difference of two large images may have small support.
It is then possible to account for its cancellation without
paying for a terminal word. This also works for a space of
signed rows and over fields of positive characteristic.
No estimates for the individual coefficients are needed.

Fix $0<\tau\le1$ and positive $\epsilon,\lambda,\delta$ with
$$
 \epsilon+\lambda<\delta,\qquad
 \delta+\lambda<\tau,\qquad 3\delta+2\lambda<\xi .
$$
Write $T=\lfloor n^{2-\epsilon}\rfloor$ as in Theorem 28.

**Corollary 29.** For every nonempty $D\subseteq Q$ of size
$m\le n^\lambda$ and every prescribed list of $n^{o(1)}$ words
$s$ of lengths at most $n^{3-\tau}$, a word $w$ of length at
most $T$ makes each such $s$ injective on $Dw$. More precisely,
one law of $w$ before the list is specified succeeds with
probability $1-O(n^{-c})$ for some $c>0$ depending on the
strict inequalities. If $D$ is independent through $T$,
then $|Dw|=m$.

Indeed take equality in $Q^2$ as the graph in Theorem 28,
using the same $s$ on both coordinates, and sum over the
list. Consequently, simultaneously for all rows $a$ supported
on $D$, the nonzero entries of $aM_w$ and $aM_{ws}$ are the
same up to relabelling. In particular over every field the
two maps have the same kernel on these rows. For real rows
and any one of the prescribed words,
$$
        \min_{|v|\le T}\|aM_v\|_1
                        \le\max_{|v|\le T}\|aM_{vs}\|_1.          \tag{118}
$$
This includes the case of exact zero on the right. In that
case there is one $w$ killing all such rows for the given
$D,s$, regardless of the number of rows. For a general
field replace the norm by the number of nonzero entries.

### 20.1. A separation estimate with no mixing error

Take $s=u$ in Corollary 29, assuming $|u|\le n^{3-\tau}$.
For any $X,X'\subseteq Q$ with $0<|X\triangle X'|\le n^\lambda$
put
$$
      d(X)=R+|X|-2J(X),\qquad a=\mathbf1_X-\mathbf1_{X'} .
$$
Here indicators denote rows. For every $v$,
$$
        \|\mathbf1_X M_{vu}-\mathbf1_Z\|_1
          = |X|+R-2|Xvu|\le d(X)+2(e+h_v).                        \tag{119}
$$
The analogous inequality on $X'$ and (118) prove
$$
       \min_{|v|\le T}\|aM_v\|_1
           \le d(X)+d(X')+4(e+bT).                                \tag{120}
$$
If $X\triangle X'$ is independent through $T$, then the
left hand side equals $|X\triangle X'|$. In general it
counts precisely the minimum number of unmatched signed
units after pairing opposite signs at equal outputs. All
pairings can use one common short word.

**Corollary 30.** Suppose $X=Zg$, $X'=Zg'$ and
$b\max(|g|,|g'|)+bT<1$. If
$|X\triangle X'|\le n^\lambda$, then a word $v$ of length
at most $T$ gives
$$
       |Xv\triangle X'v|
           \le 4e+2b(|g|+|g'|)+4bT .                             \tag{121}
$$
In particular the same bound holds for the number of members
of either difference at distance greater than $T$
from the entire opposite difference, counted over both sides.
If $e=o(n^\lambda)$, no two such sets on a common carrier
independent through $T$ can have distance between $4e+5$ and
$n^\lambda$, for large $n$.

Indeed all relevant maps on $X,X'$ are injections by (2).
Also $J(X)\ge R-h_g$, and likewise for $X'$. Use (120),
handling equality of the sets with the empty word.
For the last assertion the two extra terms on the right
of (121) together are at most four. The estimate in (120)
has no additive term of order $o(n)$ coming from a change
of carrier. The restriction to a small **difference**, not
to small $X$ or $X'$, makes this possible. $\square$

## 21. Factoring a choice of suppliers through physical states

We return to the obstruction in
[PR 42, Section 8](pr-42.md#8-restarting-the-same-image-on-equal-length-blocks).
A label must follow the actual letters, even at a cut where it
would be convenient to change suppliers. We give a rank formulation
in which this requirement is enforced by the zero pattern of
the letter operators. We will need a rank bound only on a finite
square of words. All the results in this section are finite.

Let $Y,F\subseteq Q$. Let $r$ be a word with $Qr\cap F=\varnothing$.
In a strongly connected synchronizing automaton there is such an
$r$ for every proper $F$. Fix an integer $h\ge1$ and suppose
$$
                  Yw\cap F\ne\varnothing\qquad(|w|\le2h).
                                                                  \tag{122}
$$
Write $\mathcal W_h$ for the words of length at most $h$, including
the empty word. Over any field, make any assignment
$$
   \sum_{a\in Y}\theta_a(w)=1,\qquad
   \theta_a(w)=0\quad\text{if } aw\notin F
                   \qquad (|w|\le2h).                             \tag{123}
$$
One may simply give weight one to one supplier. The choice may
use the entire literal word. It must be the same at every cut
of that word.

For $i\in Q$ form a matrix $C_i$ with rows $g\in\mathcal W_h$
and columns $t\in\mathcal W_h$, by putting
$$
                 C_i(g,t)=\sum_{\substack{a\in Y\\ag=i}}\theta_a(gt).
                                                                  \tag{124}
$$
Thus $C_i$ gives the weight passing through $i$ at this cut.
The two ranks of interest are
$$
  d=\dim\operatorname{span}\{\text{columns of all }C_i\},\qquad
  e'=\dim\operatorname{span}\{\text{rows of all }C_i\}.
$$
Each span is in one copy of the word space. Equivalently,
concatenate the matrices horizontally for $d$ and vertically
for $e'$. In particular a direction common to a thousand
states costs only one dimension.

**Theorem 31.** For every assignment (123),
$$
                          \max(d,e')>h .                         \tag{125}
$$
More generally this holds for **any** matrices satisfying
$$
 \begin{aligned}
  \sum_i C_i(g,\varnothing)&=1,\qquad
               C_i(g,\varnothing)=0\quad(i\notin F),\\
  C_i(gb,t)&=\sum_{j:\,jb=i} C_j(g,bt)
           \qquad (b\text{ a letter},\ |g|,|t|<h).
 \end{aligned}                                                   \tag{126}
$$
The first line applies to $|g|\le h$. The second line is
conservation at a change of cut. It holds for (124) since the
word $gbt$ has the very same assignment on both sides.

**Proof.** Suppose $d,e'\le h$. Regard
$$
          R_g=(C_i(g,t))_{i,t},\qquad S_t=(C_i(g,t))_{g,i}
$$
as rows and columns respectively. The span of all $R_g$ has
dimension $d$ and that of all $S_t$ has dimension $e'$.
The two empty-word vectors are nonzero. At some $k<h$ the
span of the $R_g$ through length $k$ already contains those
through $k+1$. Independently choose $l<h$ with the analogous
property for $S_t$. Use these two spans as row and column
spaces $U,W$. Choose bases from words of length at most $k,l$
respectively.

On $U$ define $N_b$ by $R_g N_b=R_{gb}$ on the chosen basis.
On $W$ define $M'_b$ by $M'_b S_t=S_{bt}$ on its basis.
There is no need for these prescriptions to hold on other
words. For each $i$ there is a bilinear pairing $D_i$ with
$$
                  R_g D_i S_t=C_i(g,t)
                  \qquad (|g|\le k+1,\ |t|\le l+1).
$$
Indeed prescribe it on the two bases. Any linear dependence
on either side holds in every entry on the other side, by
the definitions of $R_g,S_t$ using the **full** finite square.
This verifies the formula also on both enlarged word lists.

Now (126), tested on the bases, gives the operator identities
$$
          N_b D_i=\sum_{j:\,jb=i}D_j M'_b,\qquad
          N_w D_i=\sum_{j:\,jw=i}D_j M'_w                       \tag{127}
$$
for letters and then all words by multiplication in letter
order. Set $c=\sum_i D_i S_\varnothing$. We have $R_g c=1$
for the basis words and their one-letter extensions. Hence
$c\ne0$ and $N_b c=c$ for every letter. Also
$D_i S_\varnothing=0$ when $i\notin F$. For $i\in F$ we have
$N_r D_i=0$ by (127), since $Qr$ misses $F$. This gives
$N_r c=0$, a contradiction. $\square$

The scalar reading of the constant one admits a one-dimensional
representation. Here the representation is forced to split that
reading over the states. The two actions in (127) can even have
different dimensions. For the reset contradiction we only use
the empty terminal column of the splitting. This prevents a
nonzero invariant coordinate surviving on a reset outside $F$
as in the issue after
[R-JOINT-FUNCTIONAL](../research/cor-joint-functional.md).

Two useful forms of (125) follow from the proof.

* Use separate length bounds $h_1,h_2$ in the two directions,
  with (122) through $h_1+h_2$. Then $d>h_1$ or $e'>h_2$.
  In fact either the prefix vectors $R_g$ grow in span at
  **each** step from $0$ to $h_1$, or the suffix vectors
  $S_t$ do so at each step from $0$ to $h_2$. One equality
  in each direction would suffice, even at different steps.
* Take positive weights on $Y$ with row $x$ extended by zero
  off $Y$. Write $z_g=xM_g$, $u_t=\mathbf1_{t^{-1}F}$ as a
  column and $K(g,t)=1/(z_g u_t)$, the entrywise reciprocal.
  The choice proportional to the initial weights of the
  suppliers gives
  $$
                      C_i(g,t)=z_g(i)K(g,t)u_t(i).
  $$
  Thus $d\le\operatorname{rank}(K)\dim\operatorname{span}\{z_g\}$
  and $e'\le\operatorname{rank}(K)\dim\operatorname{span}\{u_t\}$.
  For example $\operatorname{rank}(K)>h/n$ in the square.
  Indeed each direction is spanned by pointwise products of
  the corresponding two lists of basis functions. The
  denominators are positive by (122).

### 21.1. An explicit choice with no multiplicities

There is another useful assignment. Order $Q$ arbitrarily.
For $t$ with $D\subseteq t^{-1}F$ nonempty let $b_t(D)$
be the winner of the following comparison on $D$. Follow
all its trajectories along $t$ and order their state lists
lexicographically **starting at the end**. Use the least
list, including the initial point as the last tie breaker.
Thus for a letter $a$,
$$
                         b_{at}(D)a=b_t(Da).
$$
For the whole word $w$ choose $b_w(Y\cap w^{-1}F)$. At cut
$g,t$ the state of this supplier depends only on $Yg,t$.
In particular
$$
             C_i(g,t)=\mathbf1_{\{b_t(Yg\cap t^{-1}F)=i\}} .
$$
For each fixed $t$ put the elements of $t^{-1}F$ in this
order, denoted by $\prec_t$. For $i\in t^{-1}F$ the last
display has the expansion
$$
       \mathbf1_{\{i\in Yg\}}
           \prod_{j\prec_t i}(1-\mathbf1_{\{j\in Yg\}})
         =\sum_{\substack{i\in D\subseteq Yg\cap t^{-1}F\\
                          i\text{ last in }D\text{ under }\prec_t}}
                         (-1)^{|D|-1}.                           \tag{128}
$$
The order on the product is the order within $t^{-1}F$.
For $i\notin t^{-1}F$ the entry is zero.

Let $\mathcal D$ be the union of the nonempty subsets of
$Yg\cap t^{-1}F$ over the given rectangle of words.
Counting prefix functions $\mathbf1_{\{D\subseteq Yg\}}$
and suffix functions indicating that $D\subseteq t^{-1}F$
with a specified last member gives
$$
                   d\le|\mathcal D|,\qquad
                   e'\le\sum_{D\in\mathcal D}|D| .
$$
This calculation charges each subset of physical states
only once on the prefix side, even if its preimages have
many different sizes.

### 21.2. A triangular version with just one copy of each subset

We can obtain an exact count without the last-member data by
allowing cancellations. Let $H$ be an integer with $Yw\cap F$
nonempty through $H$. Count
$$
 \mathcal B_H=\{D\ne\varnothing:\ D\subseteq Yg\cap t^{-1}F,\
                                      |g|+|t|\le H\}.
$$
This family contains the intermediate positions on every
successful path of a nonempty **set** of inputs through $H$.

**Proposition 32.** If some word takes $Y$ off $F$, then
$|\mathcal B_H|>H$. In fact the shortest such word has length
at most the number of different nonempty intermediate sets on
all successful paths of strictly smaller length, where a path
is successful if it ends inside $F$.

**Proof.** Take a row coordinate for each member $D$ of
$\mathcal B_H$. On reading $a$ send the coordinate to $Da$
when available and to the zero vector otherwise. Initially
put $(-1)^{|D|-1}$ on $D\subseteq Y$ and zero on the others.
At the end sum over $D\subseteq F$. Every input subset
$A\subseteq Y$, $A\ne\varnothing$ with $Aw\subseteq F$ and
$|w|\le H$ is counted. Indeed for each cut $w=gt$ the set
$Ag$ is in $\mathcal B_H$, so its contribution is never
discarded. No other term contributes. The result through $H$
is therefore
$$
                   \sum_{\varnothing\ne A\subseteq Y\cap w^{-1}F}
                              (-1)^{|A|-1}=1 .
$$
On any word taking $Y$ off $F$ the result is zero, regardless
of the length. A surviving term always follows its actual
nonempty image. Adjoin the constant coordinate and use the
increasing spans of rows starting with the initial row.
They stabilize by length $|\mathcal B_H|$, as in the proof of
[L-INCIDENCE](../research/lem-incidence.md). Hence
$|\mathcal B_H|>H$. Apply this with $H$ one less than the
shortest avoidance length for the last assertion. $\square$

## 22. Deleting inputs after the size of a matching is chosen

One can dispense with guessing the entire section if some of its
positions may be left free. We give a version at a prescribed state.
It has two features useful in comparing the transports. The cost of
moving the state has no factor depending on $n$ at any fixed retained
fraction. Also, after seeing a row one can choose which of its entries
to delete. The choices can be different for different insertions.

Use (2). Put $A=R+e$. Take a fixed $0<\delta<1/4$ and set
$$
 H=\delta R,\quad c=\log(1/\delta),\quad C=3+c,\quad
 D=b\Delta,\quad E=(C-1)e+(C+c)D .
$$
We prove the statements on the cubic sequence, giving the estimates
before taking limits. Thus $D=O(1/n)$, $E=o(R)$ and $H$ is linear.
Fix a common final state $j$. For each $p$ and each integer
$1\le r\le (1-2\delta)R$ play the following finite game.

* A row is an $r$-set $X$ containing $p$.
* A column is a word $s$ with $ps=j$ and $h_s\le H$.
* The row maximizes and the column minimizes
  $$
          \exp(r_s+C h_s)\,\mathbf1_{\{|Xs|=r\}} .               \tag{129}
  $$

Write $V_{r,p}$ for the value and $\pi_{r,p},\mu_{r,p}$ for any
optimal strategies. Weight their product by (129) divided by
$V_{r,p}$ to form $\nu_{r,p}$. This probability law has the very
same two marginals, by optimality at each supported strategy.
Here a matching means injectivity. Its set of final outputs can
be a proper subset of $Qs$.

### 22.1. One estimate for all deletions

**Theorem 33.** Take $r'\ge r$ in the indicated range and
a path $pw=q$ with $h_w\le H/2$. Put
$$
        t=C h_w+\log V_{r,q}-\log V_{r',p},\qquad
        a=(1-\tau)e^{-t},\qquad \tau=e^{E-H}.
$$
Use the product $\pi_{r',p}\otimes\mu_{r,q}$ and the common
weight
$$
         W(s)=\frac{\exp(r_s+C h_s)}{V_{r,q}}\,
                         \mathbf1_{\{h_s\le H/2\}}.
$$
Write $\lambda$ for the finite measure obtained by multiplying
the product by $W(s)\mathbf1_{\{|Xws|=r'\}}$. The following hold
for all sufficiently large $n$.

1. The first marginal is dominated by $\pi_{r',p}$. At each
   $s$ with $h_s\le H/2$ the second marginal dominates
   $$
                 e^{-t+r_s-r_{ws}}\,\mu_{r,q}(s).
                                                                  \tag{130}
   $$
   Thus $a\le\|\lambda\|\le1$, where $\|\cdot\|$ denotes total
   mass. Both marginals are within $O(1-a+\tau)$ in $\ell^1$
   of their respective original probabilities when $|t|\le1$.
2. For **any** choice of $D_X\subseteq X$ of size $r$ containing
   $p$, replace the indicator by $\mathbf1_{\{|D_Xws|=r\}}$.
   The resulting measure dominates $\lambda$ and has total
   mass at most one. In particular the weighted mass on which
   deleting the other inputs repairs a failed matching is at most
   $1-a$. The choice may use $X,w$ but not $s$.
3. With $P=\pi_{r',p}$,
   $$
        P\{|Xw|<r'\}\le1-a,\qquad
        \mathbb E_{\mu_{r,q}}\big[
           \mathbf1_{\{h_s\le H/2\}}(\exp(r_s-r_{ws})-1)\big]
                     \le e^t-1+\tau .                           \tag{131}
   $$

These estimates use no predictions. In particular the bound is
linear in the loss of total mass. It concerns the distribution
before conditioning on any success on $w$.

**Proof.** First, uniformly over the games,
$$
 \begin{aligned}
       A-cD&\le \log V_{r,p}\le R+C(e+D),\\
       \mathbb E_{\mu_{r,p}}
          \exp\{(r_s+h_s-A)+2h_s\}&\le e^E .
 \end{aligned}                                                   \tag{132}
$$
For the upper bound take $u$ followed by a route of $pu$ to
$j$. For the lower bound take a word $g$ of cost at most $D$
in the $h$ units sending some point of $Z$ to $p$. Then $Zg$
has size $R$ since $D<1$. Use a uniformly random $r$-subset of
$Zg$ containing $p$. For any column $s$, one can delete
$l=R-|Zgs|\le h_s+D$ points from $Zg$, keeping $p$, to leave
$s$ injective. The probability of avoiding these $l$ points is
$$
        \prod_{i=0}^{l-1}\frac{R-r-i}{R-1-i}\ \ge\ \delta^l.
$$
Indeed $l-1<H$ since $D<1$ and $h_s\le H$. Hence the average
payoff on this column is at least
$\exp(r_s+3h_s-cD)$. Apply (2), and also average over an
optimal column strategy and use the upper bound. This gives
(132). In particular the column probability of $h_s>H/2$ is
at most $\tau$.

If $D_Xw$ has $r$ distinct points, it is a legal row at $q$
and its mean payoff on the optimal columns there is at most
$V_{r,q}$. Otherwise its contribution is zero. This proves the
first marginal domination even after the deletion. The full
success event implies the smaller success event. In the other
direction $ws$ is a legal column at $p$ on the displayed
cutoff. Its mean against $\pi_{r',p}$ is at least $V_{r',p}$.
Dividing out the column factor gives (130). Integration proves
the two mass bounds, including the second inequality of (131).
For the first inequality use the first marginal domination and
the fact that all mass on a noninjective row is lost. Finally
the negative part of the change of the column marginal has mass
at most $\tau+(1-e^{-t})_+$, and the total mass is at most one.
Together with $a\le1$ these facts give the stated distances.
$\square$

### 22.2. A choice of two sizes independent of both endpoints

**Corollary 34.** For $r'=r$ the bounds for $1-a$ and the
right side of (131) for $h_w\le1$ are
$O_\delta(h_w+D+\tau)$. More generally let $k\ge1$ satisfy
$k(1+E)=o(R)$. There is a single $r$ in
$[(1-4\delta)R,(1-2\delta)R-k]$ such that with $r'=r+k$ the
same bounds become
$$
              O_\delta\big(h_w+D+\tau+kE/R\big)                 \tag{133}
$$
for **all** $p,q$ and $pw=q$, $h_w\le1$. In particular a number
of entries tending to infinity can be left to the deletion rule
at a cost tending to zero.

For equal sizes apply $a\le1$ to routes in both directions of
length at most $\Delta$. This gives
$$
        |\log V_{r,p}-\log V_{r,q}|
                  \le C D-\log(1-\tau).
$$
At one fixed state the log values are nonincreasing with size,
by deleting points while keeping the state. Their entire range
is at most $E$ by (132). Among disjoint successive intervals of
size difference $k$ in the indicated range, one therefore has
drop $O_\delta(kE/R)$. Use the equal-size estimate twice to
change the endpoints. This proves (133).

For example, at equal sizes take a list of paths starting at
$p$ with $\sum_w(|w|+\Delta)=o(n^2)$. A single row $X$ of size
$\lfloor(1-2\delta)R\rfloor$ then survives every path. For each
path one can use a column at its destination with $|Xws|=|X|$,
$Qws=Qs$ and $r_s+h_s-A+2h_s\le E+O(\log n)$. Indeed discard
the bad columns by (131) and (132), using the lower bound
(130) on the good ones and the total mass bound to control
any excess. This costs $O_\delta(h_w+D+\tau+n^{-4})$ in mass
for each path. Use first marginal domination and sum the costs.
For a list ending at one state, the analogous choice is one
column with a separate row for each path. Here we use the second
marginal estimate instead. The states in a successful $X$ are
separate under $ws$ itself. The conclusion does not require them
to remain separate under unrelated longer words.

## 23. The rate on one word and on every interval of a concatenation

The preceding games compare the two sides of a cut. We now use
a different representation in which a loss is itself a set of
states that can be moved through later cuts. The following
application gives the **sharp initial cubic slope** as an upper
bound on the rate even along subcubic sequences above the cost of
the reference. It also realizes that rate on all long intervals
of one word, including cyclic intervals and changes in the order
of its blocks.

For a word $a$ mapping $Z$ into $Z$, write
$$
   H(a)=Z\setminus Za,\qquad d(a)=|H(a)|,\qquad
   N(a)=\{x\in Z:\exists y\in Z\setminus\{x\},\ xa=ya\}.
$$
These are the missing outputs, the defect and the inputs in
nonsingleton fibres, all on $Z$. In this section the argument of
$d$ is a word. For another such word $f$ let $\mathcal P(f)$ be
its partition of $Z$ into nonempty fibres. Then
$$
 \begin{aligned}
 d(af)&=d(f)+\#\{F\in\mathcal P(f):F\subseteq H(a)\},\\
 \tfrac12|H(a)\cap N(f)|
       &\le d(a)+d(f)-d(af)\le |H(a)\cap N(f)|.                  \tag{134}
 \end{aligned}
$$
Indeed an occupied output of $f$ is lost precisely when its
entire fibre is missing. In the second line a nonsingleton
fibre contributes its number of missing inputs minus one if
all are missing, and its number of missing inputs otherwise.
Singleton fibres contribute zero. In particular defect is
subadditive on these words. Each $x\in H(a)\setminus N(f)$
has a distinct image in $H(af)\setminus H(f)$ with a unique
preimage in $Z$ under $f$. Uniqueness holds at every prefix
of $f$, including cuts outside $Z$.

### 23.1. One law for joining arbitrary words

Take $T$ routing steps and put
$$
   L=T\Delta+|u|,\qquad \rho=bL,\qquad
   \epsilon=(1-1/n)^T+\rho/R .
$$
There is a law on words $c$ of length at most $L$ ending in
$u$ such that $d(c)\le\rho$ and
$$
              \Pr(xc\in D)\le |D|/R+\epsilon
                       \quad(x\in Q,\ D\subseteq Z).             \tag{135}
$$
For clarity, choose at each step independently a uniform state
of $Q$ and a uniform point of $Z$, and use a shortest route
from the first to the second. Append $u$ after the last step.
For a trajectory starting at $x$, the probability of never
choosing its current state as the first point is $(1-1/n)^T$.
At the first such choice the new position is uniform on $Z$
independently of the remaining steps. For each fixed remainder
including $u$, the image of this uniform law has total variation
distance at most $\rho/R$ from uniform on $Z$, by (2). This
proves (135), with the same law for all $x,D$. This use of
the first choice needs no control of other trajectories.

For every two fixed words $a,f$ mapping $Z$ into itself, we
therefore have
$$
 \begin{aligned}
       d(acf)&\le d(a)+d(f)+\rho,\\
       \mathbb E\,d(acf)&\ge d(a)+d(f)-\rho
                         -d(a)(2d(f)/R+\epsilon).                \tag{136}
 \end{aligned}
$$
Indeed $H(ac)\subseteq H(c)\cup H(a)c$. We have
$|N(f)|\le2d(f)$, so (135) bounds the expected intersection
of the second set with $N(f)$. Use (134) and $d(ac)\ge d(a)$.
One may condition on any earlier choices independent of the
new $c$.

### 23.2. The slope bounds every word above the reference scale

Use the cubic sequence of Section 1, with $b=P/n^2$ for a
fixed $P$ as there. Write $\mathcal A(t)$ for the limiting
minimum rank divided by $n$ at $tn^3$, using the extraction and
right-continuous version of
[T-CUBIC-SLOPE](../research/thm-cubic-slope.md). In particular
$$
     \lambda=\lim_{t\downarrow0}
                   \frac{\alpha-\mathcal A(t)}t\in[2,\infty).
$$
For an arbitrary word $w$ put $t_w=|w|/n^2$.

**Theorem 35.** Uniformly in the sequential sense, if
$1+e=o(t_w)$ and $t_w=o(n)$, then
$$
             R-|Zwu|\le(\lambda+o(1))t_w .                       \tag{137}
$$
In particular this holds for $R-r_w$ as well. There are
sequences attaining equality to first order for **both**
differences.

**Proof.** Use (135) with $T/n\to\infty$ so slowly that
$\rho=o(t_w)$. This is possible since $\Delta\le n-1$ and
$e=o(t_w)$. Put $f=wu$, $d=d(f)$, $t=t_w$. We have
$d\le Pt+e$ by (2). Take $m=\lfloor s n/t\rfloor$ copies
of $f$ with independent intervening words $c$ as above, for
fixed $0<s<1$. Before copy $i+1$ the accumulated defect
through $i$ copies is at most $i(d+\rho)$. Consequently
(136) gives an expected final defect at least
$$
    m d-m\rho-\tbinom m2(d+\rho)(2d/R+\epsilon).                 \tag{138}
$$
Choose one such outcome with at least this defect. Prepend
$u$ to start from $Z$. The full length is at most
$(s+o(1))n^3$, and the rank is at most $R$ minus (138).

Pass to a subsequence with $d/t\to l$. Dividing by $n$
and using $\epsilon=o(1)$ gives
$$
                  \mathcal A(s)\le\alpha-sl+s^2 l^2/\alpha.
$$
For the time cutoff one can first use continuity points
strictly above $s$ and take their limit from the right.
Let $s$ decrease to zero to get $l\le\lambda$. This proves
(137). For sharpness take minimum words at continuity points
$s\downarrow0$ sufficiently slowly, with budget
$\lfloor sn^3\rfloor$. Require $sn\to\infty$, $e=o(sn)$
and errors $o(s)$ in both normalized ranks $R/n$ and the
minimum at that budget. If necessary pad the minimum word
to the budget without increasing rank. Thus
$R-r_w=(\lambda+o(1))sn$. The other difference is at least
as large, so (137) proves the assertion. $\square$

The proof uses many copies at a **fixed positive cubic time**
to bound one word at a much smaller time. A pointwise limit
of normalized ranks at positive times alone would not give
(137).

### 23.3. A family of blocks in arbitrary order

**Theorem 36.** There are numbers $D\to\infty$, $m\to\infty$
with $1+e=o(D/m)$ and $D=o(n)$, and $m$ words
$a_1,\ldots,a_m$ starting and ending in $u$, such that
$$
       |a_i|=(1+o(1))D n^2/m,\qquad
       d(a_i)=(\lambda+o(1))D/m
$$
uniformly in $i$. For every word $v$ read on **any interval**
of **any permutation** of these blocks,
$$
              R-|Zvu|=\lambda t_v+o(D).                         \tag{139}
$$
The interval may wrap around the end of the permutation once,
using at most its total length. The error is uniform and
additive. If $t_v\ge\eta D$ for fixed $\eta>0$, one also has
$$
                        R-r_v=\lambda t_v+o(D).                  \tag{140}
$$
On an interval of complete, distinct blocks, the sum of
their defects differs from the product defect by $o(D)$.
In particular for any split $af$ of such an interval between
blocks, all but $o(D)$ points of $H(a)$ remain missing as
individual singleton images through $f$, in the sense of
(134). The exceptional count applies to the entire remaining
path at once.

**Proof.** Take a sharp word $w$ from Theorem 35 and write
$t=t_w$. Put $f=uwu$. Then $d(f)=(\lambda+o(1))t$, by
monotonicity from the lower bound on $R-r_w$ and (137)
for the upper bound (or (134) on adding $u$ to $wu$).
Use the law (135) with $\rho=o(t)$ as in that proof.

Initially take any fixed number $m$ and use
$a_i=c_i f$ with independent samples. The words $c_i$
end in $u$. To make the blocks also start in $u$, take
$a_i=u c_i f$ instead. The extra $u$ costs at most $e$
in defect. For an ordered list of distinct indices, the
expected sum of individual defects minus that of their
product is $o(t)$ for fixed $m$. Indeed each term is
at most $d(f)+\rho+e$, and in (136) use the preceding
product followed by $u$ as the first word. Its defect
is at least the preceding defect and is $O_m(t)$. The
expected defect gain is at least $d(f)-o(t)$ since
$t/R\to0$. This proves the estimate at every join.
The difference is nonnegative by (134). Summing over
the finitely many ordered lists and choosing an outcome
no worse than the mean gives the simultaneous assertion.
Take $m\to\infty$ sufficiently slowly that the total error
is $o(t)$ and $D=mt=o(n)$.

For a nonwrapping interval, round its endpoints inwards
and outwards to block boundaries. The lost or extra length
is $O(t n^2)$. A wrapping interval can first be read
from a block boundary by a cyclic change of the order,
except if it uses both ends of one block. In this latter
case the inward rounding still uses distinct whole blocks.
For the lower bound on $R-r_v$, when there is a whole
block use the inward product $g$. Its full rank is at
most $|Zg|+e$. Indeed its leading $u$ maps $Q$ to $Z$
and maps $Z$ to a set missing at most $e$ points of $Z$,
by (2). Thus $r_v\le r_g\le R-d(g)+e$. In the absence
of any whole block use just $R-|Zvu|\ge0$. These give
the lower bounds up to $o(D)$ since $t=o(D)$.

For the other direction (137) applies directly when
$t_v/D$ has positive lower limit, since $D=o(n)$.
When $t_v=o(D)$, (2) bounds $R-|Zvu|$ by $Pt_v+e=o(D)$.
A subsequence argument gives uniformity over all intervals.
This proves (139) and (140). Apply (134) at a split of a
list to get the assertion about its missing points.
$\square$

## 24. Reading every cut of the same word

The estimates for intervals have an interpretation using actual
state paths. Start a copy of every state at **each cut**. At
coincidences keep the copy with earliest starting time and discard
the others. A new copy at an occupied state is discarded immediately.
Use an arbitrary fixed rule for ties. Give a surviving copy its
starting time $a$ and the last cut $b$ through which it survives.
If the word has length $L$, use $b=L$ for a copy still present at
the end. Omit copies discarded immediately. A copy at input time
zero counts even if the first letter kills it. We use the discrete
interval $[a,b]$, so both endpoints count.

For cuts $i\le j$ write $W(i,j]$ for the intervening word and
$r(i,j)=|QW(i,j]|$. The empty interval has rank $n$.

**Lemma 37.** At cut $j$ the copies with starting time at most
$i$ occupy exactly $QW(i,j]$. In particular
$$
          r(i,j)=\#\{[a,b]:a\le i,\ b\ge j\}.                    \tag{141}
$$
The multiset of intervals is independent of all tie choices. For
$i\le j\le k\le l$ one has
$$
 \begin{aligned}
       r(j,k)-r(i,k)-r(j,l)+r(i,l)
         &=\#\{[a,b]:i<a\le j,\ k\le b<l\}\ge0 .                \tag{142}
 \end{aligned}
$$
At $i$ there is a copy of age at least zero at each state, and
none has starting time greater than $i$. From there on, a
collision involving a copy started through $i$ always leaves
one such copy at its output. This proves the assertion about
the occupied states by induction. Take differences in the two
indices to count intervals, using zero for the count in (141)
at a left index of $-1$ or a right index of $L+1$. This proves
uniqueness and (142).

We will use a word from Theorem 36 in any one order. It has
length $L=(1+o(1))D n^2$. Results below concern the original
letters, including the interiors of the blocks. Even at
this resolution there are the following simultaneous conclusions.
Call a copy old if it started at zero and new otherwise.

**Theorem 38.** In these words the following hold.

1. For fixed $0<\eta<1/2$, uniformly at
   $\eta L\le j\le(1-\eta)L$, the number of old copies which
   will be discarded before the end is
   $\lambda(L-j)/n^2+o(D)$. The number of new copies
   present at $j$ which will survive through the end is
   $\lambda j/n^2+o(D)$.
2. Only $o(D)$ copies which both start after zero and are
   discarded before the end have $b-a\ge\eta L$. This counts
   them over the **entire word**.
3. There is an integer $h=o(L)$ with $h/n^2\to\infty$
   such that at every cut $h\le j\le L-h$ the following
   statements hold, uniformly with error $o(D)$. Put
   $$
       X_j=QW(0,j],\quad Y_j=QW(j-h,j],\quad
       s_j=W(j,L],\quad J=QW .
   $$
   Then $X_j\subseteq Y_j$ and
   $$
       |Y_j|=R+o(D),\quad
       |Y_j\setminus X_j|=\lambda j/n^2+o(D),\quad
       |Qs_j\setminus J|=\lambda j/n^2+o(D).                   \tag{143}
   $$
   All but $o(D)$ points in $Y_j\setminus X_j$ are the
   **unique** representatives on $Y_j$ of distinct outputs
   in $Qs_j\setminus J$. These account for all but $o(D)$
   of those outputs. Their paths remain separate from every
   other path from $Y_j$ throughout the remaining word.
   Moreover every word $v$ of length at most $h$ loses
   only $o(D)$ points of $Y_j$, uniformly over $v$.

**Proof.** The two counts in part 1 are exactly
$r(0,j)-r(0,L)$ and $r(j,L)-r(0,L)$ by (141). Apply (140).
For part 2 take a fixed grid of cuts including $0,L$ with
mesh less than $\eta L/5$ and positive minimum spacing as
a fraction of $L$ for large $n$. For two grid cells
$(i,j]$ and $[k,l)$ separated by at least one full cell, insert
(140) into (142). The constants and all linear terms cancel.
Every interval in part 2 is counted for some such pair of
cells, by assigning its start to a cell open on the left
and its last cut to a cell open on the right. The finite sum
is $o(D)$.

For part 3 let the lower bound $\eta$ on relative length in
(140) decrease sufficiently slowly and take $h$ just above
$\eta L$. All four ranks with indices
$(j-h,j),(0,j),(j,L),(0,L)$ then give (143).
The number of labels missed by $Y_js_j$ within $Qs_j$ is
$$
          r(j,L)-r(j-h,L)=\lambda h/n^2+o(D)=o(D).
$$
Every point over a label outside $J$ belongs to
$Y_j\setminus X_j$. The number of these extra inputs minus
the number of represented extra labels is $o(D)$ by (143).
An input going into $J$ uses one unit of this difference,
and a group of $k\ge2$ over an extra label uses $k-1$
units. At most twice the difference can therefore be bad.
Separation through every prefix follows from the final
uniqueness. Finally the rank of $W(j-h,j]v$ is at least
$R-2b h$ by (2), proving the last claim. $\square$

### 24.1. An estimate at the scale of one letter

There is a way of retaining the small rate $\lambda/n^2$
itself. Read the word periodically, choosing a starting
cut uniformly among the $L$ positions of the period. Let
$f(k)$ be the expected rank of the next $k$ letters.
For each fixed $0<\eta<1/2$ one has
$$
       f(k)-f(k+1)=\frac{\lambda+o(1)}{n^2}
          \qquad (\eta L\le k\le (1-\eta)L).                    \tag{144}
$$
The error here is uniform, after multiplication by $n^2$.
Indeed the differences on the left are nonincreasing in $k$.
For a fixed ending letter the loss on appending it can only
decrease if the input image is made smaller by starting earlier.
Use the uniform phase to average with this ending letter fixed
in the comparison. Equivalently apply (142) on a longer word
made of repeated periods. Bound a difference by the two secants
of length $\lfloor\eta L/2\rfloor$ around it. Equation (140)
on wrapping intervals gives (144) since $L\sim Dn^2$.

There is also a joint assertion about the losses, beyond their
individual expectations. At a fixed cut subtract the loss on the
next letter with past length $\lfloor(1-\eta)L\rfloor$ from
that with past length $\lceil\eta L\rceil$. This is a nonnegative
integer. Its mean is $o(1/n^2)$ by (144). Thus on all but $o(D)$
cuts of the entire period, the one-letter loss is the very same
integer for **every** intervening past length. The sum of the
losses for even the longest of these pasts is
$(\lambda+o(1))D$. The same facts hold for prepending a letter
and varying the future length, by monotonicity of the difference
of nested image sizes under a common suffix.

## 25. An exact formula for any set of cuts

For a nonempty word $W$ of length $L$, take cuts modulo $L$.
The arc from a cut to itself means a whole turn unless explicitly
called empty. If $A$ is a nonempty set of cuts let
$$
           C_W(A)=\sum_{(i,j)\text{ successive in }A}
                         \big(n-r(i,j)\big) .                    \tag{145}
$$
Use the periodic reading in the given direction and include
the last arc back to the first cut. Put $C_W(\varnothing)=0$.
Thus $C_W(\{i\})$ measures the defect of a cyclic shift of the
whole word. We will represent (145) simultaneously on **one**
finite set, without a separate choice of paths for each $A$.

**Theorem 39.** There is a finite multiset $\mathcal P$ of
nonempty intervals of cuts on the circle, allowing the entire
circle, such that
$$
                    C_W(A)=\#\{B\in\mathcal P:B\cap A\ne\varnothing\}
                                      \quad(A\text{ arbitrary}). \tag{146}
$$
One can use actual state paths. In particular for the sets
$S_i$ of paths visiting cut $i$, we have
$$
 \begin{aligned}
   |S_i|&=n-r(i,i+L),\\
   |S_i\cap S_j|&=r(i,j)+r(j,i)-r(i,i+L)-r(j,j+L)
                                  \qquad (i\ne j).
 \end{aligned}                                                   \tag{147}
$$
Each intersection in (147) counts whole paths, even those
that make several turns. The symmetric matrix on the right
of the second equation, with diagonal $n-r(i,i+L)$, is
positive semidefinite.

**Proof.** Use the $nL$ vertices $(i,x)$, where $x$ is a state
and $i$ a cut. There is a single outgoing edge to the next cut
with the letter applied. For a vertex off the directed cycles
let its height be the maximum length of a walk ending there.
This is finite, since no walk leaving a cycle is possible.
Assign infinite height on cycles. At each vertex with incoming
edges keep just the edge from a predecessor of greatest height.
On a cycle this keeps the cycle predecessor. Resolve other
ties arbitrarily. The resulting components are cycles and
finite directed paths, counting isolated vertices as paths.
For each finite path put the set of its visited cuts into
$\mathcal P$ with one copy. These are intervals as asserted.

For any positive length $l$ the image rank of the corresponding
$l$ letters ending at phase $j$ counts the vertices at $j$ of
height at least $l$. These are exactly the vertices having
$l$ preceding edges in the retained graph. Indeed the finite
height drops by one on going back by a retained edge.
Thus $n-r(i,j)$ counts vertices of the finite paths at $j$
having no visit to $i$ the prescribed arc length earlier.
On any finite path meeting $A$, list all its visits to cuts in
$A$ in path order. Each visit after the first has a preceding
visit at exactly the required distance, even on a path running
around the circle repeatedly. The first visit alone contributes
one to (145). This proves (146). The counts (147) follow by
taking one and two cuts; the matrix is a Gram matrix of the
indicators of $S_i$. $\square$

Here are two ways to use the same formula. Repeated marked
cuts are allowed if we insert empty arcs of rank $n$ at
repetitions, retaining one full turn in total. Take $k$ independent
cuts with any common probability law $\pi$. The expected
sum of the $k$ defects is the concave polynomial
$$
            \sum_{B\in\mathcal P}\big(1-(1-\pi(B))^k\big).
                                                                  \tag{148}
$$
For $k=2$ put $K_{ij}=r(i,j)+r(j,i)$ off the diagonal and
$K_{ii}=n+r(i,i+L)$. Then for every signed row $z$ on cuts
of sum zero,
$$
                   zKz^{\mathsf T}=\sum_{B\in\mathcal P}z(B)^2.
                                                                  \tag{149}
$$
Indeed $K_{ij}=2n-|S_i\cup S_j|$, so terms depending on just
one index disappear. In particular costs of moving the cut
distribution can be computed from consecutive sums of its
changes on the circle.

### 25.1. The length distribution forced at the initial slope

Apply the theorem to the words in Section 24. Write $|B|$ for
the number of **different** phases visited by a path. A path
visiting all phases has $|B|=L$ regardless of its full length.

**Theorem 40.** For every fixed $0<\eta<1$,
$$
            \#\{B\in\mathcal P:|B|\ge\eta L\}
                              =\lambda D+o(D).                  \tag{150}
$$
In particular only $o(D)$ paths have between $\eta L$ and
$(1-\eta)L$ different phases, for $0<\eta<1/2$. At every
cut $i$ all but $o(D)$ of the paths with at least $\eta L$
phases are present, uniformly in $i$. The number of shorter
paths present there is $n-R+o(D)$.

**Proof.** Take any bounded number $k$ of marked phases with
successive gaps at least a fixed positive fraction of $L$.
By (140),
$$
             C_W(A)=k(n-R)+\lambda D+o(D).
$$
This holds uniformly also for every nonempty subset. The
common intersection of $k\ge2$ of their sets $S_i$ has size
$\lambda D+o(D)$ by inclusion and exclusion applied to unions.
Indeed the terms linear in the number of marks cancel and
the coefficient of the constant term is one.

Take a fixed equally spaced grid, rounded to cuts, with
maximum gap smaller than $\min(\eta,1-\eta)L/4$. All paths
meeting the entire grid have at least $\eta L$ different
phases, since the complement of their interval avoids the
grid. Conversely any path of at least $\eta L$ phases meets
at least two grid points. Each pair intersection contains
the total intersection and differs from it by $o(D)$.
There are only a fixed number of pairs. This proves (150).
For the uniform statement use a grid with the cut in question
as its origin. The final count follows from (147) and (140).
For the claim about the middle range one can subtract (150)
at $\eta$ and at $1-\eta/2$. $\square$

The distinction between paths and vertices matters here.
At a cut, a path making several turns can have many vertices
but is counted just once in $S_i$. No estimate on the number
of turns of such a path is needed.

## 26. A stationary optimization in the ordinary state space

We next choose the word by a different criterion. We want to see
both sides of a cut, to have an optimality inequality at **each**
original letter, and to be able to test a new word without choosing
its length in advance. A geometrically distributed distance to a
cut makes this possible in $n$ real coordinates. The rank being
optimized is still ordinary image rank.

Take $0<\gamma<1$, $\delta=1-\gamma$. A geometric length $K$
here has law $\Pr(K=k)=\delta\gamma^k$ for $k=0,1,\ldots$.
For $x\in[0,1]^Q$, viewed as a row of numbers, write
$$
 \begin{aligned}
      G(x)&=\sum_i x_i,\qquad
      (P_w x)_j=\max_{iw=j}x_i,\qquad \max\varnothing=0,\\
      T_a x&=\delta\mathbf1+\gamma P_a x
                    \qquad(a\text{ a letter}).
 \end{aligned}                                                   \tag{151}
$$
Use $T_w$ for successive updates in reading order. These maps
are continuous, with $T_a$ contracting the supremum norm by at
least the factor $\gamma$. Also $P_{vw}=P_w P_v$ in composition
notation.

On a doubly infinite sequence of letters, use $x_i$ for the
row at cut $i$, with entry at $p$ the probability that the
previous $K$ letters send some state to $p$. The images are
nested as the past length increases. Thus the probability of
meeting any set is the maximum of the individual probabilities
there. This gives exactly $x_{i+1}=T_{a_{i+1}}x_i$. Contraction
makes it the unique bounded history in the cube. For a finite
path from Section 24 continued to the left until its first
vertex, a state at its $j$-th vertex has entry $1-\gamma^j$,
starting at $j=1$. A state with predecessors arbitrarily far
back has entry one.

At an infinite future $\sigma$, let $s_l$ denote its prefix of
length $l$, and put
$$
 B(x,\sigma)=\delta\sum_{l\ge0}\gamma^l G(P_{s_l}x),\qquad
 D(\sigma)=B(\mathbf1,\sigma).
                                                                  \tag{152}
$$
For a past giving $x$, $B$ is the expected rank across the cut,
with independent geometric lengths in the past and future.
In particular $B(P_w x,\sigma)$ is the expected rank after
inserting $w$, using the **same** two lengths. The maximum
in (151) accounts for all multiplicities.

Let $c$ be the infimum of the average $G(x_i)$ over periodic
words, averaging over a uniform phase. The following finite-$n$
statement will be applied for $\gamma$ tending to one.

### 26.1. A comparison between any two cuts

**Theorem 41.** There is a stationary law on doubly infinite
words and a continuous real function $V$ on the cube such that
$\mathbb E G(x_i)=c$. Put
$$
  \sigma_i=a_{i+1}a_{i+2}\cdots,\quad D_i=D(\sigma_i),\quad
  B_i=B(x_i,\sigma_i),\quad A_i=\delta V(x_i),\quad C_i=B_i-A_i.
$$
Almost surely the following holds for every two cuts $i,j$
and every finite word $w$ of length $m$. Write $w_l$ for its
prefix through $l$. Then
$$
       A_i+C_j\ \le\
       \delta\sum_{l=0}^{m-1}\big(G(T_{w_l}x_i)-c\big)
                  + B(T_w x_i,\sigma_j).                        \tag{153}
$$
Equality holds for the actual segment from $i$ to $j$ if
$i\le j$. The cuts on opposite sides may even come from
different realizations in one set of full measure. In
particular $B(x_i,\sigma_j)\ge A_i+C_j$ with equality at
the matched cut.

**Proof.** We first verify the average cost equation
$$
          c+V(x)=G(x)+\min_a V(T_a x).                           \tag{154}
$$
For $0<q<1$, solve
$V_q=G+q\min_a V_q\circ T_a$ by iteration. The operator on
continuous functions contracts the uniform norm by $q$, and
iteration starting from zero bounds the Lipschitz constant
by $n/(1-q\gamma)$ for the supremum metric. Subtract $V_q(0)$
and take a uniformly convergent subsequence as $q\uparrow1$,
by boundedness and equicontinuity on the fixed compact cube.
The numbers $(1-q)V_q(0)$ lie in $[0,n]$. Take a limit too.
This proves (154) with some constant $c'$.

Summation on a periodic orbit gives $c'\le c$. Conversely
start anywhere and always use a minimizing letter. The first
$N$ costs have mean $c'+O(1/N)$ by telescoping, for fixed
$n,\gamma$. Repeat the first $N$ letters periodically. The
change in the sum of these costs on using the periodic history
is at most $n\sum_{l\ge0}\gamma^l=n/\delta$ by contraction.
This proves $c\le c'$.

Take a limit of stationary laws given by periodic words with
averages tending to $c$. One can take limits on all finite
windows by a diagonal extraction, giving consistent stationary
probabilities. The history and cost are continuous by the
uniform geometric tail bound. The limit therefore has mean
cost $c$. The nonnegative gap in (154) for the actual letter
has expectation zero by stationarity and hence vanishes at
all integer positions almost surely.

Fix any such future at $j$. Starting at a different row $x$,
use these very same letters. Subtract the equalities starting
at $x_j$ from the inequalities starting at $x$, and telescope
for $N$ steps. The difference of final potentials tends to zero
by contraction and continuity. For the cost differences use
$$
 G(T_{s_l}x)-G(T_{s_l}x_j)
       =\gamma^l\big(G(P_{s_l}x)-G(P_{s_l}x_j)\big).
$$
Indeed in each coordinate surviving from the initial cube
the additive contribution is $1-\gamma^l$ in both updates.
On the other coordinates both values are independent of the
initial row. Equivalently, the new copies starting later than
the initial cut have entries at most $1-\gamma^l$.
Multiplying the summed bound by $\delta$ gives
$$
       \delta\big(V(x)-V(x_j)\big)
                    \le B(x,\sigma_j)-B_j .
$$
Apply this at $x=T_w x_i$ after telescoping (154) along $w$.
This proves (153), including equality on the actual path.
$\square$

### 26.2. Exact prices of insertion and deletion

Put
$$
                   F_i=G(x_i)+D_i-B_i .
$$
For every letter $a$ we have
$$
 \gamma\big(B_i-B(P_a x_i,\sigma_i)\big)
                                  \le \delta(F_i-c).              \tag{155}
$$
For the letter actually read,
$$
 B(x_i,\sigma_{i+1})-B(P_{a_{i+1}}x_i,\sigma_{i+1})
   \ \ge\ \delta\big(G(x_i)-c+D_{i+1}
                         -B(P_{a_{i+1}}x_i,\sigma_{i+1})\big).
                                                                  \tag{156}
$$
These are opposite comparisons. The second uses the future
**after** the actual letter. For (155) apply (153) at $i=j$
and use
$B(T_a x,\sigma)=\delta D(\sigma)+\gamma B(P_a x,\sigma)$.
For (156) use (153) with the empty word at $i,i+1$ and
equality there with the actual letter. No error from the size
of the automaton occurs in either calculation.

For insertions of arbitrary length the useful bound is
$$
 \gamma^m\big(B_i-B(P_w x_i,\sigma_i)\big)
       \le \delta m\big(F_i-c+3n\delta m\big).                   \tag{157}
$$
For $m=0$ there is equality. For $m\ge1$ use
$G(T_{w_l}x_i)\le G(x_i)+nl\delta$, by (151) and
$G(P_a x)\le G(x)$. Entrywise
$T_w x_i\le (1-\gamma^m)\mathbf1+\gamma^m P_w x_i$,
including at outputs without an original preimage. Thus
$$
 B(T_w x_i,\sigma_i)
             \le(1-\gamma^m)D_i+\gamma^m B(P_w x_i,\sigma_i).
$$
Substitute in (153) and use $D_i\ge B_i$ and
$1-\gamma^m\le m\delta$ to get (157).

There is a path interpretation of $F_i$. At each transition
retain the incoming edge of a predecessor with largest age,
as in Section 24, breaking ties consistently at each vertex.
For a state $p$ at cut $i$ let $b_i(p)$ be the probability its
path is still retained after an independent geometric number
of future letters. For a fixed number of letters this procedure
chooses exactly one representative of each nonempty terminal
fibre, of greatest initial age among its members. A later birth
cannot displace a path from the cut. Hence
$$
     \sum_p b_i(p)=D_i,\qquad
     \sum_p x_i(p)b_i(p)=B_i,\qquad
     F_i=\sum_p\big[1-(1-x_i(p))(1-b_i(p))\big].                \tag{158}
$$
If a state is vertex $j$ on a finite path of $l$ vertices,
the two complementary factors are $\gamma^j$ and
$\gamma^{l-j+1}$. Their product $\gamma^{l+1}$ is **constant
along the path**. On a path infinite in either direction the
product is zero. Thus the term pricing insertion at a cut uses
both the age and the remaining lifetime of each path there.

## 27. A price per original letter, with independent past and future

We calibrate the preceding comparison on the cubic sequence.
Here the scale $D$ is chosen anew and is different from the
future value $D_i$. The error in the next result multiplies
the **number of letters changed**, even when this number is one.

**Theorem 42.** There is a choice $D=o(n)$ with
$D/\sqrt n\to\infty$, $1+e=o(D)$, and
$\delta=1/(D n^2)$, $\gamma=1-\delta$, such that
$$
 \begin{aligned}
      c&=R-\lambda D+o(D),\\
      G(x_i),\ D_i&=R-\lambda D+o(D),\\
      B_i&=R-2\lambda D+o(D),\qquad F_i=R+o(D).
 \end{aligned}                                                   \tag{159}
$$
The assertions at a cut hold in mean absolute error and on
a set of cuts of stationary probability $1-o(1)$ with a common
deterministic bound on the errors. Call these cuts good.

For good cuts $i\le j$ on the same optimal history, let $v$
be their intervening word, $m=|v|$, and let $w$ be an arbitrary
replacement of length $l$. Uniformly for $m=o(D n^2)$ and
$l=o(D^2 n)$,
$$
  B(P_w x_i,\sigma_j)-B(P_v x_i,\sigma_j)
     \ \ge\ \frac{\lambda(m-l)-o(1)(m+l)}{n^2}.                 \tag{160}
$$
For $l=0$ it is enough that the **terminal cut** $j$ be good.
For $i=j$ the result is the insertion bound
$$
  B_i-B(P_w x_i,\sigma_i)
                   \le (\lambda+o(1))|w|/n^2.                   \tag{161}
$$
These are expectations over two independently sampled lengths
at the indicated cuts. The history and both cuts can be fixed
before varying the replacement word. In particular for a good
terminal cut, deleting even its last letter must increase this
expected rank by at least $(\lambda-o(1))/n^2$.

### 27.1. Choosing the scale

Use the words $f=wu$ of (138) with
$t=|w|/n^2\to\infty$, $1+e=o(t)$ and
$d(f)=(\lambda+o(1))t$. Choose the law of $c'$ in (135) so
$\rho=o(t)$, $\epsilon=o(1)$. Use independent blocks $u c' f$
as in Section 23.3. For deterministic bounds $l_-,l_+$ their
lengths lie in $[l_-,l_+]$, where both endpoints are
$(1+o(1))tn^2$. Choose $D=o(n)$ so slowly below $n$ that
$$
                        nt=o(D^2).
$$
This gives $t=o(D)$ too. Form a random period of
$\lceil n/t\rceil$ independent blocks.

We give an upper bound on the mean periodic cost at the chosen
discount. Fix $M>0$ and a length $2l_+\le k\le MDn^2$.
Starting anywhere within any specified block, the following
$q=\lfloor k/l_+\rfloor-1$ blocks lie wholly inside the
interval. They have different indices for large $n$. The
expected defect of their product on $Z$ is at least
$$
                  q\big(d(f)-o(t)\big)
$$
uniformly in this range. Indeed up to the next independent
connector the defect is $O((q+1)t)=O_M(D)$ by (134).
The expected error at a join in (136) is at most
$\rho+O_M(D)(2d(f)/R+\epsilon)$. To make this $o(t)$
uniformly, take $T$ in (135) with
$(1-1/n)^T=o(t/D)$ and $\rho=o(t)$.
This can be arranged by taking $t$ from the sharpness
construction of Theorem 35 also with $\log n=o(t)$ and
$T=\lceil 3n\log n\rceil$. Then
$D\rho/R=o(t)$ as well. The extra leading $u$ at each
join cannot decrease the previous defect.

The full rank of a nonempty product of the complete blocks
is at most $R$ minus its defect on $Z$ plus $e$, by the
leading $u$. Rank can only decrease on extending the interval.
When averaging over a uniform phase of the random period,
the weights of the starting blocks depend on their lengths.
In a lower bound for the mean of the nonnegative defects
we can give each block $l_-/l_+$ times its uniform weight.
It follows that the mean rank over words and phases is at
most
$$
                     R-\lambda k/n^2+o_M(D)
                                      \quad(2l_+\le k\le MDn^2).
$$
For larger $k$ it is at most $R$, since the interval contains
a whole block. For $k<2l_+$ use $n$ as the upper bound.
The latter range costs $O(nt/D)=o(D)$ after geometric averaging.
Since $\delta K$ tends in law to an exponential of mean one,
with uniformly vanishing first moment tails (also immediate
by a geometric sum), first increasing $n$ and then $M$ gives
$$
                        c\le R-\lambda D+o(D).
$$
Here $c$ is bounded by the average over random periods since
it is the infimum over deterministic ones.

### 27.2. Concentration of all three readings

At every fixed $M$, (137) and (2) give uniformly over all
words $z$ of length at most $MDn^2$,
$$
                     r_z\ge R-\lambda |z|/n^2-o_M(D).             \tag{162}
$$
For lengths $o(Dn^2)$ use (2) directly, and otherwise
use (137) after passing to a subsequence. Beyond the cutoff
one still has $r_z\ge R-P|z|/n^2$.
Consequently $G(x_i)$ and $D_i$ are at least
$R-\lambda D-o(D)$ for every history and future.
The same holds for
$$
               \widehat D(z,\sigma)=
                    \delta\sum_{l\ge0}\gamma^l r_{z s_l}
                                                                  \tag{163}
$$
uniformly when $|z|=o(Dn^2)$. These bounds follow by the
same geometric tail estimate. Stationarity makes the means
of $G(x_i)$ and $D_i$ both equal to $c$. This proves their
assertions in (159), including the absolute error estimates.

For clarity let $r_k$ be the random rank of $k$ consecutive
letters in the stationary word. With one geometric length $K$
independent of it we have just proved
$$
          \mathbb E|r_K-R+\lambda K/n^2|=o(D).
$$
Indeed the negative part is $o(D)$ by (162) and the tail
estimate, and the signed mean is $o(D)$. With the sum of two
independent geometric lengths the probability at $k$ is
multiplied by $(k+1)\delta$. This factor is bounded on the
fixed cutoff. Beyond it the negative part is again controlled
by (2). For the positive part of $r_k-R$ use monotonicity of
$\mathbb E(r_k-R)_+$ in $k$: at $k\ge Dn^2$ it is $o(D)$ by
the one-length estimate and the probability of $K\le Dn^2$.
The remaining term $\lambda k/n^2$ has vanishing first moment
tails in units of $D$. Conditioning on the history now proves
the assertion for $B_i$, since its two lengths have just
this sum law. The claim for $F_i$ follows by subtraction.
Markov's inequality with a sufficiently slowly decreasing
relative error gives the stated good cuts.

### 27.3. Comparing a replacement with the actual segment

Along the actual segment,
$$
       A_i+C_j=B_j+\delta\sum_{k=i}^{j-1}(G(x_k)-c)
                          \ge B_j-\delta m\,o(D)                 \tag{164}
$$
by (154) and the uniform lower bound. Apply (153) to $w$,
using the estimates in the proof of (157). When $l>0$ this gives
$$
 \begin{aligned}
  \gamma^l\big(B(P_w x_i,\sigma_j)-B_j\big)
  &\ge -\delta m\,o(D)
        -\delta l\big(G(x_i)-c+nl\delta\big)\\
  &\quad -(1-\gamma^l)(D_j-B_j).
 \end{aligned}
$$
For $l=0$ keep only the first term, with no condition on $i$.
Now $nl\delta=o(D)$ in the stated range,
$\gamma^l=1-o(1)$ and $D_j-B_j=\lambda D+o(D)$. Thus
$$
       B(P_w x_i,\sigma_j)-B_j
               \ge -\big(\lambda l+o(1)(m+l)\big)/n^2.          \tag{165}
$$

Finally split the geometric past at $j$ according as it
passes through the entire actual segment or starts later.
For $v^{(k)}$ the last $k$ letters of $v$, this gives
$$
        B_j=\gamma^m B(P_v x_i,\sigma_j)
            +\delta\sum_{k=0}^{m-1}\gamma^k
                                \widehat D(v^{(k)},\sigma_j).
$$
All terms $\widehat D$ are at least $R-\lambda D-o(D)$
by (163) and at most $D_j$ by monotonicity of rank.
If $j$ is good they are therefore $R-\lambda D+o(D)$.
Subtract $\gamma^m B_j$ and use (159) to get
$$
          B_j-B(P_v x_i,\sigma_j)
                       =(\lambda+o(1))m/n^2 .                    \tag{166}
$$
This also holds at $m=0$ with both sides zero. Adding (165)
proves (160). $\square$

## 28. One forest reads all the actual continuations

The maximum in (151) looks nonlinear even for the expected
rank across one cut. It can be removed on the entire actual
path by using pairs. For a future $\sigma$ put
$$
  L_\sigma(p,q)=\min\{l\ge0:p s_l=q s_l\},\qquad
  K_\sigma(p,q)=\gamma^{L_\sigma(p,q)} ,
$$
with $\gamma^\infty=0$. This is a merging time along the
given word. For all pairs, including those merged already,
it satisfies
$$
            K_\sigma(p,q)\le\gamma^{\mu(p,q)} .
$$
Discounted times preserve the order of mergers and allow
ties. In contrast to the shortest times of Section 1, the
relations $L_\sigma(p,q)\le l$ are equivalence relations.

**Theorem 43.** For any $x\in[0,1]^Q$ and any word $w$,
$$
 G(x)-B(P_w x,\sigma)
      =\max_{\mathcal T}
         \sum_{\{p,q\}\in\mathcal T}
               \min(x_p,x_q)\,K_\sigma(pw,qw),                  \tag{167}
$$
where the maximum runs over spanning trees of the complete
graph on $Q$. Further, fix $x$ and a single actual future
$\sigma_i$. One tree works for **all** prefixes $v$ of this
future and the corresponding remaining tails $\sigma_j$,
using $(v,\sigma_j)$ for $(w,\sigma)$ in (167). It works for
every threshold on $x$ and every future length separately.

**Proof.** Order the states by decreasing $x_p$, breaking ties
once. For each state $q$ except the first choose an earlier
$p$ for which $qw$ and $pw$ first coincide as early as
possible in the future. If there is a tie, even at infinity,
choose any one of the minimizing earlier states. Join $q$
to $p$. Following the earlier endpoints gives a tree.

For a threshold $0<t\le1$ take the initial segment
$S_t=\{p:x_p\ge t\}$ of this order. After $w s_l$, inside
each nonempty fibre on $S_t$ every member except its first
has its chosen parent in the same fibre. Indeed it has an
earlier witness of coincidence by $l$, and all earlier
vertices still belong to $S_t$. The retained edges within
these fibres thus count exactly
$$
                         |S_t|-|S_t w s_l|.
$$
No forest can have more such edges. Integrating over $t$
gives the weights $\min(x_p,x_q)$, and averaging over
geometric $l$ gives $K_\sigma$. On the other side the
two integrals are $G(x)$ and $G(P_{w s_l}x)$, proving
(167). Now choose parents at the initial cut with $w$ empty
and future $\sigma_i$. The fibre argument already applies
to every prefix of this actual future, including $v s_l$.
Thus the same tree applies after every change of cut.
$\square$

In particular the unmerged edges of this tree project to
**different pairs** and form a tree on the current image.
Indeed the contracted fibres are connected subtrees. This
applies also on every nonempty $S_t$. After contraction,
the representative with largest initial $x$ in each surviving
component can be used to evaluate its weight.

Here is the form of the optimization at the scale of
Theorem 42. Fix an initial good cut $i$ and take the tree
just constructed with $x=x_i$. Use
$z_{pq}=\min(x_i(p),x_i(q))$ on its edges and zero elsewhere.
For $j=i+m$ good let $v$ be the actual segment. Then
simultaneously for every replacement $w$ in the range
of (160),
$$
 \begin{split}
 \sum_{\{p,q\}} z_{pq}
      \big(K_{\sigma_j}(pv,qv)-K_{\sigma_j}(pw,qw)\big)
       \ &\ge\
          \frac{\lambda(m-|w|)-o(1)(m+|w|)}{n^2} .                \tag{168}
 \end{split}
$$
Use (167) with equality on the actual segment and just the
same tree as a competitor on the replacement. Equation (160)
gives (168). At the initial cut
$$
             \sum_{\{p,q\}} z_{pq}K_{\sigma_i}(p,q)
                       =G(x_i)-B_i=\lambda D+o(D).                \tag{169}
$$
For each of these edges one has the exact identity
$$
         K_{\sigma_j}(pv,qv)=
                    \min(1,\gamma^{-m}K_{\sigma_i}(p,q)).
                                                                  \tag{170}
$$
Thus the row in (168) is a **fixed nonnegative row on at
most $n-1$ pairs** for all the terminal cuts, while the values
on its actual trajectories are already given by (170).
The left side is a difference of linear readings of pair
actions. More precisely one uses the action on unordered
pairs with an extra absorbing diagonal of value one. A
different tree on the replacement could only lower its
rank, so the necessary comparison holds for it too if its
own weights are used in the second sum.

## 29. Which pairs carry the rate?

The tree can be chosen consistently through time. We will count
the births of edges, then compare their actual lifetimes with
motion in the graph of **shortest** merging lengths.

Use the stationary law in Theorem 42 and put $H=Dn^2=1/\delta$,
rounding lengths to integers. At each letter keep a predecessor
of largest age at every output, using a fixed order of states
for ties. This rule commutes with shifts of the history.
A path has one vertex at each of its cuts. Its lifetime counts
vertices. Give an infinite lifetime to a path going infinitely
far in either direction. Almost surely there are no one-sided
infinite paths. Indeed there are at most $n$ births in the entire
history whose paths never die, by counting at a cut later than
any finite selection of such births. Stationarity gives expected
count zero at any cut. The argument at deaths is the same.

### 29.1. A pair for the whole life of each finite path

If a path ends at cut $b$, the next edge in the original graph
leads to a vertex whose selected predecessor at $b$ is on a
different path. Call the latter path its parent. The parent's
birth is at least as early as the child's, by the age rule, and
its last cut is strictly later. Join the two paths at each cut
of the child's life. This assigns an unordered pair of states
at each such cut. The pair moves by the actual letters until
the next letter at $b$ merges it. Prior to that merger its
endpoints are distinct. At any cut the resulting edges form a
forest: each vertex has at most one outgoing edge to a parent
and last cuts strictly increase along these edges. An undirected
cycle would have to be directed since the outdegrees are at
most one.

The forest has the property in Theorem 43, after connecting
the surviving infinite paths arbitrarily if necessary. Indeed,
among the vertices present at a cut which later go to one
point, follow all the parent edges corresponding to deaths
by that later cut. Each such edge stays in the fibre, since
its two endpoints have merged. Just one member of the fibre
survives. On any nonempty threshold of the initial ages in
that fibre, the parent stays in the threshold, so again the
edges connect all members. Infinite paths have entry one
and never merge with one another. Thus every required
threshold count is attained. In particular the positive
contributions in (169) may all use these finite paths. The
weight of each edge at the initial cut is the child's own
entry, since its parent is at least as old.

### 29.2. A rate for long paths

Let $N_l$ be the expected number, per cut, of births whose
path has at least $l$ vertices. Write $f(k)$ for the mean
rank of $k$ consecutive letters in the stationary history.

**Theorem 44.** For all fixed $0<s<t<\infty$,
$$
 \begin{aligned}
 f(k)&= R-\lambda k/n^2+o(D),\\
 N_{k+1}=f(k)-f(k+1)&=(\lambda+o(1))/n^2
                             \qquad (sH\le k\le tH).             \tag{171}
 \end{aligned}
$$
The estimates are uniform in the indicated range.
In particular the expected number per cut of births lasting
between $sH$ and $tH$ vertices is $o(1/n^2)$. At one cut,
the expected number of states whose age in vertices and
whose remaining life in vertices **both** belong to
$[sH,tH]$ is $o(D)$. By contrast, the expected number with
age in that interval alone is
$(\lambda(t-s)+o(1))D$, and likewise for remaining life alone.

**Proof.** The one-length absolute error estimate in Section 27.2
gives an $o(D)$ average error for $f(k)$ under the geometric
law. Monotonicity gives the first line of (171) on compact
subintervals of $(0,\infty)$ in units of $H$. In detail, an
error at least $\epsilon D$ in either direction persists with
at least half that size to one side over a fixed fraction of
$H$ positions, using the slope of the linear comparison.
The geometric law assigns this interval probability bounded
below. The same argument gives
$$
              \mathbb E|r_k-R+\lambda k/n^2|=o(D)               \tag{172}
$$
uniformly there, using (162) to bound the negative part.

At a cut, $r_k$ for the preceding $k$ letters counts the
vertices with at least $k$ predecessors on their paths,
by the earliest-start rule. The difference with $r_{k+1}$
therefore counts the vertices born exactly $k$ steps earlier.
Its expectation is $N_{k+1}$ by stationarity. These numbers
are nonincreasing. Take secants of $f$ on both sides of
$k$ of length $\lfloor sH/2\rfloor$ to prove the second
line. Subtract the two endpoint rates (enlarging the
interval if necessary for rounding). Summing $N_l$ over
the ages in the interval gives the stated age count. A
finite path has just one vertex of each remaining lifetime
up to its length, so the same calculation applies there
by stationarity. Finally both restrictions together require
a finite path of length between $sH$ and $2tH$, allowing
rounding at the endpoints. The birth rate of these paths
is $o(1/n^2)$ and each contributes at most $2tH+2$ vertices.
This proves the joint bound. $\square$

In particular, under counting at births conditioned on
surviving $sH$ steps, the probability of surviving $tH$
steps tends to one for **every** fixed $t>s$. This concerns
the actual word. In the automaton a pair can always be
merged in at most $\binom n2=o(H)$ steps.

### 29.3. A circulation on ordinary pairs

Let $\mathcal E_i$ be the edges at cut $i$ for children with
age in vertices between $\lceil sH\rceil$ and $\lfloor tH\rfloor$.
Only finite paths enter this age range. Denote
$M=\mathbb E|\mathcal E_i|=(\lambda(t-s)+o(1))D$.
Send one unit along the actual pair transition for every
edge in $\mathcal E_i$ whose child stays in the window
at $i+1$. Average at stationarity to obtain a nonnegative
flow $f$ on the directed graph of unordered distinct pairs.
One can keep the letter on every arc.

**Theorem 45.** One can discard mass $O_{s,t}(1)$ in total
from this flow to obtain a sum of nonnegative flows on
simple directed cycles. Before discarding, the total flow
is $M-O_{s,t}(1/n^2)$, every vertex has outgoing mass at most
one, and
$$
       \sum_{e\to e'} f(e,e')\,|\mu(e')-\mu(e)|
                                     \le 2M+O_{s,t}(1).          \tag{173}
$$
In particular the fraction discarded tends to zero and the
mean absolute change of the shortest merging length is at
most $2+o(1)$ per letter. No assumption on the support of
the alphabet is needed.

**Proof.** The incoming mass at a vertex equals its expected
occupancy minus the expected entrances there at the bottom
of the window. The outgoing mass is the same occupancy minus
the expected exits, including deaths. The total entrances
are $N_{\lceil sH\rceil}=O_{s,t}(1/n^2)$ by (171), and total
exits equal total entrances. The forest property bounds
every occupancy by one. The total positive divergence is
therefore $O_{s,t}(1/n^2)$. Remove cycles from the flow until
an acyclic flow remains, by subtracting the least weight
on any directed cycle found. An acyclic flow decomposes
into paths from vertices of positive divergence to vertices
of negative divergence, by successively following positive
edges from a source and subtracting the least available
path weight up to the two endpoint imbalances. Their
summed weights equal the total positive divergence, and
each uses fewer than $\binom n2$ arcs. This proves the
discard bound.

For (173), the weighted signed sum of changes is bounded
in absolute value by $\binom n2$ times the total positive
divergence, by summation at the vertices. The total negative
variation is at most the total flow, by (1) at single letters.
Add twice the negative variation. $\square$

The same argument applies to windows of remaining lifetime.
For these, the full history determines whether to retain
an edge. The fact that this choice uses the future does
not change the stationary count or the transition law
along the selected edges.

## 30. Forcing paths with long pasts and long futures

We can reverse the use of the path decomposition. Prescribe a point
at a series of cuts. The construction below forces a large rate at
the *shorter* scale on another stationary process, with one specified
state visited in the interior of every path in the count.

Consider a strongly connected complete synchronizing automaton and
a word $v$ with $|Qv|\ge2$. Suppose some $p\in Qv$ satisfies
$$
       p\in Qwv,\qquad pw\notin(Qv\setminus\{p\})w
                                   \quad(|w|\le B).              \tag{174}
$$
Take integer $B\ge0$ and $l=n+|v|$. One may prescribe arbitrary
intervening words. For simplicity fix a list $a_1,\ldots,a_m$,
possibly including empty words, to be repeated cyclically. Put
$\bar l=l+m^{-1}\sum_i|a_i|$.

**Theorem 46.** There is a periodic word consisting of steps
$a_i y v$, in the given order over some number of repetitions,
where $|y|\le n$ may vary from step to step. All steps are
nonempty. Take the stationary law of a uniform phase, and the
path decomposition of Section 25. The following properties hold.

* There are marks at step ends with rate at least $1/(2\bar l)$
  per letter, all at the state $p$. No trajectory from one mark
  reaches a later mark, even on continuing around the period.
* On the finite graph of phases and states the marks belong to
  **distinct finite paths**. Each has at least $B+|v|$ preceding
  edges and at least $B$ following edges on its retained path.
* Put $b=2B+|v|$ and let $f(k)$ be the mean rank of a block
  of $k$ letters. Then
  $$
          f(k)-f(k+1)\ \ge\ 1/(2\bar l)
                               \qquad(0\le k\le b).              \tag{175}
  $$
  If $T>b$, the rate of marked paths with at most $T$ vertices
  is at least
  $$
                  \frac1{2\bar l}-\frac{n-f(T)}{T}.              \tag{176}
  $$

**Proof.** Use the occupied sets of
[PR 42, Sections 7–8](pr-42.md#7-repeated-absence-of-one-point).
At a step starting with $U$ containing $p$, take $y$ of length
at most $n$ with
$$
                   |Ua_i\cap (yv)^{-1}\{p\}|\ne 1 .
$$
This is [L-INCIDENCE](../research/lem-incidence.md) on $Ua_i$
with the proper nonempty target $v^{-1}\{p\}$ and all weights
equal to one. Use a deterministic choice for each $U,i$ and set
$U'=Ua_i yv\cup\{p\}$. The step cannot be empty since in that
case the count would be one. Mark the new $p$ if absent before
adjoining it. At an unmarked step size decreases by at least
one. At a marked step it increases by at most one.

Iteration is eventually periodic on the pairs $(U,i)$. Use the
period only. Size balance gives marks on at least half the steps.
All previous marked positions travel inside $U$ at step boundaries,
which proves non-return and the rate bound.

In the finite graph a mark on a cycle would return to itself.
Two marks on one retained path would have a directed segment
between them. Both are ruled out by non-return. For the past,
apply (174) to the $B$ letters preceding the final $v$ at the
marked cut, reading on as many turns as needed. This gives height
at least $B+|v|$. For the future, all states of at least this
height at the mark belong to $Qv$. A competing path that could
displace the marked path within $B$ letters must have been born
no later, including in case of a tie. It therefore starts that
segment at another member of $Qv$ and would merge with $p$,
contrary to (174).

In a uniform phase, $f(k)-f(k+1)$ counts the number of finite
paths of at least $k+1$ vertices divided by the period length.
This follows by counting the vertex with exactly $k$ predecessors
on each such path, including paths longer than one turn.
This proves (175). Every path of more than $T$ vertices
contributes $T$ to the sum of the first $T$ differences before
division by the period length. That sum after division is
$n-f(T)$, proving (176). $\square$

One can equip these marked paths with the parent edges of
Section 29.1. At the marked cut the parent also lies in $Qv$.
Hence the merging length of this physical pair exceeds $B$,
and at the cut $j$ letters **after** the mark it still exceeds
$B-j$ for $0\le j\le B$, by (1). At earlier cuts we have a
pair surviving the specified segment. Its shortest merging
length need not be bounded below by that segment length.

Under [T-POLYNOMIAL-RELATION](../research/thm-polynomial-relation.md)
take $B=n^{2-o(1)}$ and $l\le 2n^{2-\xi}$, reducing $\xi$ to at
most one. With $\bar l=O(l)$ and $T=\lceil4n\bar l\rceil$,
(176) gives rate at least $1/(4\bar l)$ on lengths in
$[2B+|v|+1,T]$, where $T=O(n^{3-\xi})$. Thus one process may
have a rate larger by a power of $n$ than (171) on the
optimizing process. The lengths, too, differ. In Theorem 42
we may take $D$ increasing sufficiently close to $n$ that
$T=o(Dn^2)$. No comparison of rates on a common scale follows
from (175) alone.

## 31. Linear equations chosen by the frequency of integer errors

Fix a regular rank price as in (2). We now ask how many different
rows can satisfy most of the same equations. The rows will have
**integer** entries before any change of field. We use two facts
about a large collection of continuations. Its total number of
wrong answers can be small on every trajectory, and yet for any
one initial row there is a list of short words of full linear rank.
We will choose the list *after* the law of rows is known.

The entropy comparison here follows
[PR 43, Section 27.1](https://github.com/dongxuelian2/cerny-direct-attack/blob/daa57fbc47fcd298e484ed195c115c6defb89084/drafts/pr-43.md#271-a-finite-information-bound).
We use the entropy of the errors alone. We will need a simultaneous
conclusion on a Cartesian product of two sets of indices.

### 31.1. A rectangular collection of equations

Work first at finite $n$ under (2). Take $Z_0=Z$ or delete
one point from $Z$, requiring $r=|Z_0|\ge1$. Write $z_0$ for
its indicator row. For a length bound $T$ put
$$
 \begin{aligned}
       D&=\min\{R,\ 1+\lfloor e+bT\rfloor\},\\
       H_0&=2D\log(\mathrm e R/D),\\
       \Phi(w)&=(z_0 M_{wu})|_Z\qquad (|w|\le T).
 \end{aligned}                                                   \tag{177}
$$
Here $\mathrm e$ is the base of natural logarithms. The number
of zero entries of $\Phi(w)$ is at most $D$ by (2), since removing
one input costs at most one occupied position. The excess above
one sums to at most $D$. Thus the number of wrong answers to the
target one is at most $2D$, and the entropy of $\Phi$ under
**any** word law in budget is at most $2H_0$. Indeed for $j$
zeros there are at most $\binom Rj$ choices of their positions,
and the number of ways to allocate the excess, which is at most
$j$, among the other positions with its total fixed is at most
$\binom Rj$. Alternatively encode the zero set by at most
$\sum_{j\le D}\binom Rj\le(\mathrm e R/D)^D$ choices and
the excess by at most $\binom{R+D}D\le(2\mathrm e R/D)^D$
choices. Either count gives the stated entropy bound.

Let $n+L\le T$, $J=\lfloor T/(n+L)\rfloor$.
Fix $0<\eta<1/4$ and put
$$
       \epsilon=\frac{2(\mathrm e-1)D}{\eta R}
                         +\frac{2H_0}{\eta J}.                  \tag{178}
$$
We count error probabilities over the integers.

**Theorem 47.** There is one random word $W$, $|W|\le T-L-n$,
working for every $|v|\le L$ and every finite nonempty list of
words $t_i$, $|t_i|\le n$. There are a common suffix $s$,
a set $I$ of at least a $1-\eta$ fraction of the list indices,
and a set $A\subseteq Z$ of size at least $(1-\eta)R$, such that
$|W|+|v|+n+|s|\le T$ throughout the support and
$$
     \Pr\big((z_0 M_{Wv}) M_{t_i s u} b_{\{a\}}\ne 1\big)
                       \ \le\ \epsilon
                       \qquad(i\in I,\ a\in A).                 \tag{179}
$$
The word $s$ and both index sets may use the list and $v$.
Repetitions are allowed. No linear rank hypothesis on a short
image is required.

**Proof.** For $0\le l\le T$ let
$$
 V(l)=\max_{\mathcal L(U):\, |U|\le l}\,
                  \min_{|s|\le T-l} H(\Phi(Us)).
$$
Entropy is in nats. The maximum exists by compactness and the
function is nondecreasing. Among the first $J$ increments of
length $n+L$, one has size at most $2H_0/J$. Choose $W$ attaining
the maximum at its left endpoint $l$, before specifying the list.

Take an independent uniform index $i$ and use $Wvt_i$ at the right
endpoint of this increment. Let $s$ attain the inner minimum for
this competitor and write $P_i$ for the law of $\Phi(Wvt_i s)$
at each fixed index. Its entropy is at least $V(l)$ because
$v t_i s$ is an eligible suffix at the left endpoint. The entropy
of the average law $P$ of the $P_i$ is at most $V(l+n+L)$.
Consequently
$$
           \mathbb E_i\, D_{\rm KL}(P_i\|P)\le 2H_0/J .
$$
Discard the indices where the divergence exceeds
$2H_0/(\eta J)$. The mean number of wrong positions under $P$
is at most $2D$. Discard the positions where the probability of
error exceeds $2D/(\eta R)$. For each event $E$,
$$
          P_i(E)\le D_{\rm KL}(P_i\|P)
                        +\log(1+(\mathrm e-1)P(E)).
$$
This follows by nonnegativity of divergence from the probability
obtained by weighting $P$ by $\exp(\mathbf1_E)$ and normalizing.
Apply it to the error event at each remaining position and use
$\log(1+t)\le t$. This proves (179). $\square$

### 31.2. A single family whose span contains the total mass

For fixed $v$ let $\mathcal C_v$ consist of **all** columns
$$
     c=M_{h u} b_{\{a\}},\qquad |h|+|v|+\max |W|\le T,\quad a\in Z,
     \qquad \Pr(z_0 M_{Wv} c\ne 1)\le\epsilon .                   \tag{180}
$$
The maximum is over the support of $W$. For a row $x$ over a
field write
$$
       d(x)=\dim\operatorname{span}\{xM_w:w\text{ arbitrary}\}.
$$
Use the same $W$ and $\epsilon$ as in Theorem 47.
Assume strong connectivity, synchronization, $\epsilon<1$ and
$$
                     (1-\eta)R-\eta n>1 .                       \tag{181}
$$
Take any field in which $r$ is nonzero and put
$\mathcal B_v=\{r c-\mathbf1:c\in\mathcal C_v\}$,
with $\mathbf1$ the all-ones column.

**Theorem 48.** Simultaneously over these fields and $|v|\le L$,
$$
 \begin{aligned}
       \mathbf1 &\in\operatorname{span}\mathcal B_v,\\
       x\mathcal B_v=0&\ \Longrightarrow\
                      d(x)\le n-(1-\eta)R+\eta n .
 \end{aligned}                                                   \tag{182}
$$
In particular the equations $x c=1$ for $c\in\mathcal C_v$
on the affine hyperplane $x\mathbf1=r$ are inconsistent.
On **every** affine space $E$ of dimension $d$ in the row space,
$$
                     \Pr(z_0 M_{Wv}\in E)\le(d+1)\epsilon .      \tag{183}
$$
The same conclusion holds if membership of the row in $E$ is
tested following its reduction to the indicated field.

**Proof.** Fix any nonzero row $x$ annihilating $\mathcal B_v$.
Choose $n$ words $t_i$ of length at most $n$ whose rows
$xM_{t_i}$ span the orbit space, repeating words as needed.
Indeed the successive spans start in dimension one and stabilize
permanently at their first equality. This is a list chosen using
$x$. Apply Theorem 47. The map
$$
                 y\longmapsto (y M_{s u})|_A
$$
has rank $|A|$. Indeed every one of the indicated columns is
nonzero by (179) since $\epsilon<1$, and their supports are
disjoint.

For $i\in I$ all these output coordinates on $xM_{t_i}$ equal
$x\mathbf1/r$, by (180) and annihilation. Removing at most
$\eta n$ rows costs at most $\eta n$ dimensions. We get
$$
                 d(x)-\eta n-(n-|A|)\le 1.
$$
If $x\mathbf1\ne0$, its orbit spans all rows by using a reset
followed by routes to all states. This would contradict (181).
Thus $x\mathbf1=0$ and the one on the right of the displayed
inequality can be replaced by zero. This proves the second
assertion of (182), including trivially $x=0$. Since every
annihilator has mass zero, the first assertion follows by
linear duality.

For (183) intersect $E$ first with the mass hyperplane. If
nonempty it has dimension at most $d$. At most $d+1$ equations
from $\mathcal C_v$ already make the intersection empty.
Indeed choose equations reducing the current space until it
is empty. If it is nonempty at any step, inconsistency supplies
an equation not satisfied everywhere on it. A sample in $E$
must violate at least one of the chosen equations. A violation
over the field implies a violation in the integers, so (180)
and a union bound prove (183). $\square$

We give the sizes for the cubic application. Fix small
$\eta<\alpha/8$. With $T=\lceil(1+e)n^2\rceil$ and $L=O(n)$,
(181) holds eventually and
$$
         \epsilon=O\left(
               \frac{1+e+\log(n/(1+e))}{n}\right)=o(1).          \tag{184}
$$
Indeed $D=O(1+e)$ and $J=\Omega((1+e)n)$. All rotations of
the experiment by an additional fixed linear word $v$ have
the same estimate. The original law works simultaneously
for all fields of characteristic zero or not dividing $r$.
For any preassigned field we may choose $r$ from $R,R-1$.
The laws for the two choices need not coincide. On any field,
a fixed positive fraction of the law needs affine dimension
at least of order $n/(1+e+\log(n/(1+e)))$. Even at this
longer budget the counted rows have integer, possibly
nonbinary entries. Alternatively take $T=\lfloor n^2/(2P)\rfloor$
and $L=O(n)$ to work with indicator rows only. Then
$\epsilon=O((1+e)\log(\mathrm e n/(1+e))/n)=o(1)$ by (178),
and (2) gives injectivity up to every cut before $u$.

For comparison, [PR 42, Section 58](pr-42.md#58-simultaneous-integer-readings-at-a-rank-below-twice-the-reference)
uses a family of positions with a positive probability of
having a unique representative. Here a single output need
not have any such property. We used a rectangular collection
of readings whose **two** index sets are large. The input
rows in the rank argument can be arbitrary rows in the
annihilator, without an assumption on their probability.
The cost for this freedom is visible in (184).

## 32. Two centres suffice for a partition

We give a different use of the comparison of roots. This time we
use the conflict graphs of
[PR 42, Sections 25 and 29](pr-42.md#25-a-pair-and-a-set-of-persistent-points-on-different-images),
based on [Su, Sections 3 and 7](https://hexagonmath.org/pdf/2612.08625v1#page=4).
The question is how fast the **minimum** number of neighbours
seen on a word image must fall. In the application to a compulsory
pair we obtain an absolute power, including when the pair is on a
prescribed image.

The change is to take an equivalence relation on **sides of
complete bipartite subgraphs**. Two sides will be equivalent
exactly when they meet. A witness to intersection gives an upper
bound to impose at one centre. Transitivity requires two centres.
There is a qualification in the second operation. After treating
the first centre the second one might be missing. We will select
one of them from a whole intersection *after* making the other
one persistent.

### 32.1. An intersection lemma

Let $Y$ be a nonempty finite set and $G$ a simple graph on $Y$.
Consider a finite family of ordered pairs $(C_i,B_i)$ of disjoint
nonempty subsets of $Y$, completely joined in $G$, with both
orders included. Repetitions are allowed. Write $N(x)$ for the
open neighbourhood in $G$.

**Lemma 49.** Let $d>0$, $a<3d/2$. Call $V\subseteq Y$
admissible if every side has at least $d$ points in $V$. Assume
the following two operations are possible.

1. At any $x\in Y$ we can find an admissible $V$ with
   $|V\cap N(x)|\le a$.
2. At any $x\in Y$ and for any two sides $B_i,B_j$ with
   $|B_i\cap B_j|\ge 2d-a$, we can choose $y\in B_i\cap B_j$
   and **one** admissible $V$ with
   $|V\cap N(x)|,|V\cap N(y)|\le a$.

Then intersection is an equivalence relation on the sides.
There are at least two classes. If the sides cover $Y$,
their unions by class form a partition of $Y$.

**Proof.** If $x\in C_i\cap C_j$, the first operation gives
$$
      |B_i\cap B_j|\ \ge\ 2d-a,
      \qquad\text{since}\quad B_i\cup B_j\subseteq N(x).
                                                                  \tag{185}
$$
The reverse implication with $B,C$ interchanged holds too.
In particular a nonempty intersection on either side gives
at least $2d-a$ points on **each** side.

Suppose $C_1$ meets $C_2$, and $C_2$ meets $C_3$.
Fix $x\in B_1\cap B_2$. Use the second operation to select
$y\in B_2\cap B_3$ and $V$. Inside $V$, the union of
$C_1,C_2$ has at most $a$ points, as does the union of
$C_2,C_3$. Hence
$$
 \begin{aligned}
     |V\cap(C_2\setminus C_1)|&\le a-d,\\
     |V\cap(C_2\setminus C_3)|&\le a-d .
 \end{aligned}
$$
The sum is less than $d\le|V\cap C_2|$, so even the three
sets have a common point. This proves transitivity. Opposite
sides of any pair are disjoint, giving different classes.
The partition assertion follows. $\square$

Here is the reason to include more sides than are needed to
cover $Y$. Let $\mathcal C_0$ be a covering subfamily. Suppose
that for each map $f:Y\to Y$ in a given list and each
$C\in\mathcal C_0$ the preimage in $Y$ is one of the sides.
If $xf$ and $yf$ are in different classes, choose covering
sides $C,C'$ containing them. Their preimages are disjoint
sides containing $x,y$. Thus $x,y$ were in different classes.
**Each $f$ takes every class into a single class.** Every
class in the target is met since the preimages are nonempty.
We obtain a permutation of the classes for each map.

In particular the hypotheses are impossible in a strongly
connected synchronizing automaton if $Y=Qz$ and the maps are
all $wz$ for $|w|\le n$. Take one point from each class to
form $X$. For a single class $C_*$ we would have
$$
             |X\cap w^{-1}(z^{-1}C_*)|=1\qquad (|w|\le n).
                                                                  \tag{186}
$$
The target $z^{-1}C_*$ is nonempty and proper. This contradicts
[L-INCIDENCE](../research/lem-incidence.md). No synchronization
of the restricted list of maps is assumed.

### 32.2. A comparison at two lengths

Here are the precise graph assumptions for the application.
Let $q$ be a word, $k=n+|q|$, and let $b_1,b_2\in Qq$.
We have increasing simple graphs $G_t$ on $Q$ and $G^q_t$
on $Qq$, with neighbourhoods $N_t,N^q_t$, respectively.
All times used below are in their range. We use only the
following rules.

* On $Qq$ the edges of $G_t$ are edges of $G^q_t$.
  The sets $N^q_t(b_1),N^q_t(b_2)$ are disjoint and
  completely joined in $G^q_t$.
* An edge in $G^q_t$ pulls back through $q$ to edges in
  $G_{t+|q|}$. An edge in $G_t$ pulls back through any word
  $r$ to edges in $G_{t+|r|}$. This applies to every choice
  of the two preimages.
* There is one $p_0\in Qq$ with $p_0\in Qr q$ for every
  $|r|\le s+n$, where $s$ will be the smaller length.

Write
$$
     A(s,t)=\min_{|v|\le s,\ p\in Q}|Qv\cap N_t(p)|.
$$
The centre may lie outside the image.

**Theorem 50.** Fix $s\ge k$, a word $z$, $Y=Qz$, and put
$$
       b_z=\max_{|r|\le k}|Y\setminus Qrz|,\qquad
       S=2s+2|z|+6k .
$$
Use the graph rules through time $t+S-s$. Then
$$
       A(S,t)\ \le\
        \max\{2b_z,\ \tfrac23 A(s,t+S-s)\}.                       \tag{187}
$$

**Proof.** Suppose to the contrary that with
$d=A(S,t)$ and $a=A(s,t+S-s)$ we have $d>2b_z$
and $a<3d/2$. Choose $v_0,p$ attaining $a$.
Start with the two sides
$$
                C=q^{-1}N^q_t(b_1),\qquad B=q^{-1}N^q_t(b_2).
$$
They are completely joined in $G_{t+|q|}$. Each meets
**every** $Qw$ with $|w|+|q|\le S$ in at least $d$ points.
Indeed $Qwq$ has at least $d$ neighbours of the appropriate
$b_i$ in $G_t$. Lift them separately to $Qw$.

For each $x\in Y$ take a word $r_x$ of length at most $n$
sending $x$ into $C$. Use in Lemma 49 all the pairs
$$
          \big(Y\cap g^{-1}C,\ Y\cap g^{-1}B\big),\qquad
          g=r_x\ \text{or}\ g=wz r_x,\quad |w|\le n,
                                                                  \tag{188}
$$
and their reversals, with graph $G_{t+|q|+2n+|z|}$ restricted
to $Y$. These are completely joined by the pullback rule.
Every image $V=Qf$ for a word ending in $z$ with
$$
                        |f|\le 2(s+n)+k+|z|                      \tag{189}
$$
is admissible, since $|f|+|g|+|q|\le S$. This verifies
nonemptiness too. The $r_x$ pairs give covering sides, and
the second choice of $g$ provides all their required preimages
for (186).

If $x\in Qf$ and $f$ ends in $z$, we can prepend $v_0 r$,
where $|r|\le n$ takes $p$ to a preimage of $x$ under $f$.
In the resulting image the number of neighbours of $x$
in the graph of (188) is at most $a$ provided
$$
                   |q|+2n+|z|+|r|+|f|\le S-s .
$$
Indeed lift all of them to $Qv_0$ using $rf$ and the centre
$p$. This bound is preserved on every smaller image.
Taking $f=z$ proves the first operation.

For the second, first make the prescribed $x$ persistent.
Take a word $r_0$ of length at most $n$ sending $p_0$ to a
preimage of $x$ under $z$. Set $f_0=q r_0 z$.
We still have $x\in Qh f_0$ for **every** $|h|\le s+n$.
The passage from $Y$ to $Q f_0$ removed at most $b_z$
points. Thus any specified intersection of size at least
$2d-a>d/2>b_z$ still has a member $y$. Apply the previous
operation at $y$ to $f_0$, obtaining $f_1=v_0 r_1 f_0$.
Since $x\in Q f_1$ we may apply it again at $x$ to $f_1$.
The last suffix used has length at most $s+n+k+|z|$,
so the displayed time condition holds even there. The final
word satisfies (189) and the upper bound at $y$ is retained.
This verifies both operations of Lemma 49. Now (186) is a
contradiction. $\square$

### 32.3. The power in the length comparison

Put $\theta=\log_2(3/2)$. Suppose the graph assumptions hold
through a time $J$ and the point $p_0$ is present after $rq$
for every $|r|\le U+n$, where $k\le U\le J$ are integers.
Then
$$
                 A(U,J-U)\le C n(k/U)^\theta                     \tag{190}
$$
with an absolute constant $C$.

Indeed start with $s_0=k$ and at step $i$ take
$m_i=\lceil (3/2)^i\rceil$. There is a word $z_i$ of length
at most $m_i k$ with $b_{z_i}\le n/m_i$. Take a minimum
rank word through $jk$ at a step $0\le j<m_i$ where the
minimum rank drops by at most $n/m_i$ on going to
$(j+1)k$. This uses the minimum over words of length *at
most* the bound. Set
$$
           s_{i+1}=2s_i+2m_i k+6k .
$$
Whenever $s_{i+1}\le U$, apply (187) at $s=s_i$ with
$t=J-s_{i+1}$. If $S<s_{i+1}$, monotonicity in the two
arguments permits $s_{i+1}$ on the left and $J-s_i$ in
the second argument on the right. Consequently
$$
 \begin{aligned}
 A(s_{i+1},J-s_{i+1})
   &\le \max\{2n(2/3)^i,\tfrac23 A(s_i,J-s_i)\}\\
   &\le 3n(2/3)^{i+1}.
 \end{aligned}
$$
The last line follows by induction. The series
$\sum_i(2m_i+6)/2^{i+1}$ converges, so $s_i=O(2^i k)$.
Use the last $s_i\le U$ to prove (190). In particular it
is important to choose the initial image anew at each scale.

### 32.4. A power saving for a compulsory pair

Return to the cubic sequence. Write
$$
 I_\kappa=n+\min\{|v'|:\text{some member of }Qv'
        \text{ is isolated there through }\lfloor\kappa n^2\rfloor\}
$$
using actual pair mergers. Fix $\gamma>0$.

**Corollary 51.** For a fixed sufficiently small $\kappa>0$
depending on the cubic sequence and $\gamma$, suppose
$b_1,b_2\in Qq$ satisfy
$$
          Qr q\cap\{b_1,b_2\}\ne\varnothing
                                 \qquad (|r|\le\gamma n^2).
$$
Then, uniformly in $q$ and the pair,
$$
            I_\kappa=O\big((n+|q|)\, n^{\log_3 2}\big).
                                                                  \tag{191}
$$
The two points need not be mergeable by a short word.
Compare the factor $n\exp(-c\sqrt{\log n})$ in
[PR 42, Section 30](pr-42.md#30-a-compulsory-pair-gives-a-shorter-isolation-time).
We give the details of the graph and the lower bound so the
length dependence in this improvement is unambiguous.

**Proof.** Use (2) and a protected point $p_*$ on $Qv_*$
as in (174), with $|v_*|=o(n^2)$ and $B=\lfloor\sigma n^2\rfloor$
for fixed $\sigma>0$. Choose $h,L$ positive fixed multiples
of $n^2$ rounded down, $h+L\le\min(B,\gamma n^2)$, so that
no strict enlargement of a set meeting every image through
$h$ can coalesce in $L$ letters.

For this last fact take $h$ small enough for (2) to give
injectivity on $Z$ through $h$. Apply
[L-UNAVOIDABLE-MASS](../research/lem-unavoidable-mass.md)
with the row $(n/R)\mathbf1_Z$, obtaining a bound $G=O(1)$
on the number of disjoint inverses of such required sets
in one fibre, where both inverse words and coalescence cost
are at most $h/2$. If a set $E$ as above coalesces with
$y\notin E$, follow the coalescence by a route to $y$.
The resulting word $f$ takes $E\cup\{y\}$ into $\{y\}$.
The $G+1$ sets $f^{-i}E$, $0\le i\le G$, are disjoint and
coalesce under $f^{G+1}$. Choose $L$ so that
$(G+1)(L+n)\le h/2$. This is the strict enlargement
argument of [Su, Section 2](https://hexagonmath.org/pdf/2612.08625v1#page=3).

Take $\kappa$ so that $0<\kappa<\sigma$ and
$\lfloor\kappa n^2\rfloor\le L/16$. Write $I=I_\kappa$.
We have $I=o(n^2)$ by $v_*$. We may assume $I/k\to\infty$
by passing to a subsequence violating (191), so $|q|=o(n^2)$.
Both $b_i$ occur after every $rq$ with $|r|\le I/2$.
Otherwise the other one occurs after **every** prepend to
$rq$ through $h$ by nesting of images and the hypothesis.
Its fibre under $rq$ is thus required through $h$. Any
merger with a different member of $Qrq$ in
$\lfloor\kappa n^2\rfloor$ letters would strictly enlarge
it at cost at most $|rq|+\lfloor\kappa n^2\rfloor\le L$.
Hence we have an isolated output at cost below $I-n$,
a contradiction. The same reasoning with $q$ suffices
if $b_1=b_2$.

Use the conflict graphs from
[PR 42, Section 25](pr-42.md#25-a-pair-and-a-set-of-persistent-points-on-different-images).
For $c$ empty or $q$ let the histories at time $t\le L/2$
be the words $f$ ending in $c$ with $|f|+t\le L$.
Such a history holds $x$ if $x\in Qrf$ for all $|r|\le h$.
Join $x,y\in Qc$ if every history holding one misses the
other, in both orders. These graphs are increasing and
loopless. To hold $x$ one may use $v_*$ followed by a route
from $p_*$ to a preimage of $x$ under $c$, then $c$.
Distinct points merging by $t$ are joined, by strict
enlargement of the fibre of the held point. The restriction
and pullback rules follow by restricting histories or
appending the indicated word to a history. For the two
neighbourhoods in $G^q_t$, holding a neighbour of $b_1$
excludes $b_1$, hence holds $b_2$, excluding every neighbour
of $b_2$. Interchanging the indices gives complete joining.
Looplessness gives disjointness.

Set $J=\lfloor L/2\rfloor$, $U=\lfloor I/16\rfloor$.
We can apply (190) with $p_0=b_1$. On the other hand
$$
                       A(U,J-U)=\Omega(I/k).                     \tag{192}
$$
Indeed $b_1$ has a partner on $Qq$ through
$\lfloor\kappa n^2\rfloor$ by the definition of $I$.
For any $|a|\le U$ use
[PR 42, equation (20)](pr-42.md#9-counting-neighbours-by-deleting-candidates)
with initial image $Qa$, terminal word $q$, this pair
and $\lfloor I/(16k)\rfloor$ candidates. The assumed
presence holds since the tested prepends to $q$ have length
at most $U+2k\lfloor I/(16k)\rfloor+n\le I/2$.
The resulting neighbours of **every** centre lie in $Qa$
and merge with that centre by
$\lfloor\kappa n^2\rfloor+2k\lfloor I/(16k)\rfloor\le J-U$.
For clarity, the lower bound uses the same deletion argument
as (27). Keep as candidates all neighbours still within the
decreasing horizon. In a step of cost $2n+|q|$ either
merge two participants or use two prefixes ending in $q$
with the same centre and opposite answers for hitting $b_1$
on the list. Presence on the full current image forces
$b_1$ beyond the new horizon on the negative branch, hence
also on the positive branch, which loses a candidate.
With an empty list route the centre to the partner, contradicting
presence. The centre need not be in the current image.

Combining (190) and (192) gives
$(I/k)^{1+\theta}=O(n)$. Since $1+\theta=\log_2 3$,
this proves (191). $\square$

### 32.5. A cover by two different fibres

The same conclusion holds for a union on $Qq$ of two sets
$E_1,E_2$ such that
$$
      Qrq\cap (E_1\cup E_2)\ne\varnothing\quad(|r|\le\gamma n^2),
      \qquad |E_i h_i|\le1.
$$
Now put $k=n+|q|+\max_i |h_i|$. With this $k$ the right
side of (191) is $O(k n^{\log_3 2})$.

Here are the changes, following
[PR 42, Section 33](pr-42.md#33-two-different-coalescing-words-on-the-longer-interval).
If one set is empty take two copies of the other. Write
$E_i h_i=\{b_i\}$. As before suppose $k=o(I)$.
A word $rq$ with $|r|\le I/2$ missing $E_i$ would make
$b_{3-i}$ required on $Qrq h_{3-i}$, giving early isolation.
Thus $b_i\in Qrq h_i$ for both $i$ throughout this interval.
We can use $qh_1,b_1$ both for the first marking in the
second operation of Lemma 49 and for the lower bound (192).

For the starting sides in (188) use
$$
                C_i=(qh_i)^{-1} N_t(b_i).
$$
These have at least $d$ points in each image of cost at
most $S-k$, by lifting from that image followed by $qh_i$.
They are completely joined in $G_{t+k-n}$. Indeed a history
holding $x\in C_1$ at this time, followed by $qh_1$, holds
$xqh_1$ at time $t$, so the history followed by $q$ misses
$E_1$. It must therefore meet $E_2$ even after all prepends
through $h$. Appending $h_2$ now holds $b_2$, excluding the
entire second side from the initial history. Interchange the
indices. All the lengths in (188)–(190) fit with the stated
$k$, proving the claim.

## 33. Two transfer times for a point

There is a second conclusion in the regime
$k\log n\ll I_\kappa$. We compare the *first* available
merger of a point with the *first* time that point can
be omitted by prepending. For a short suffix carrying a
compulsory pair the two times, at either member of the pair,
are both determined up to the cost of that suffix and a
linear word.

Return to an ordinary compulsory pair on $Qq$, with
$k=n+|q|$, and the constants of Corollary 51. Let
$$
 \begin{aligned}
  a_d(x)&=\min\{|r|:x\notin Qrd\},\\
  c_d(x)&=\min\{\mu(x,y):y\in Qd,\ y\ne x\}\qquad (x\in Qd).
 \end{aligned}
$$
Use infinite minima if necessary. In what follows $I=I_\kappa$,
and $|d|<I-n$. Then
$$
                        a_d(x),c_d(x)\le I .                       \tag{193}
$$
In fact take an image $Qv$ attaining $I$ with its isolated
point $p$. By (24) this point is present after all prepends
through $B/2$ for large $n$. By the strict enlargement
property in Section 32, $p$ is isolated through $L-|v|$
on $Qv$. Route $p$ to a preimage under $d$ of a partner
of $x$ at distance at most $\lfloor\kappa n^2\rfloor$,
which exists by $|d|<I-n$. Prepending $v$ and the route
removes $x$. Conversely, route $x$ to a preimage of
$p$ under $v$ and append $v$. The image after this word
from $Qrd$, where $r$ is the removing prepend, still
contains $p$. This supplies a partner of $x$ at distance
at most $I$. This proof uses both directions of
[PR 42, (35)](pr-42.md#14-which-vertices-have-a-partner).

**Theorem 52.** For some absolute $C$, whenever
$$
       C (k+|d|)\log(2n)\ \le\ I,\qquad
       a_d(x)>C(k+|d|)\log(2n),
$$
we have
$$
                     c_d(x)\ge I-n-|d|-k .                       \tag{194}
$$
In particular if $k\log n=o(I)$ then, at both members
$b$ of the compulsory pair,
$$
      I-2k\ \le\ \min(a_q(b),c_q(b))\ \le\
                      \max(a_q(b),c_q(b))\ \le I .                \tag{195}
$$
The stronger lower bound $I-k$ for $a_q(b)$ holds even without
the logarithmic comparison, provided $k<I$. Indeed
removing $b$ at smaller cost would isolate the other
member before $I-n$, as in Corollary 51.

**Proof.** We give the argument with all the histories ending
in the entire current word, using the doubling step of
[PR 43, Theorem 20](https://github.com/dongxuelian2/cerny-direct-attack/blob/daa57fbc47fcd298e484ed195c115c6defb89084/drafts/pr-43.md#16-doubling-the-minimum-degree-by-fixing-the-whole-suffix).
The point of (194) is to produce the required triangle by
lifting one merger backwards. This avoids needing three
representatives of a test after the two placements.

Suppose $x,y_0$ are distinct members of $Qd$ merged
by $f$, with $|df|+k<I-n$. First prepend $q$ and a
route of length at most $n$ from $b_1$ to a preimage
of $y_0$ under $d$. Call the resulting word $d_1$.
The point $x$ survives by the hypothesis on $a_d(x)$.
The other member $b_2$ of the placed pair gives a point
$y'_0$ at the end, possibly equal to some point already
named. All prepends to $d_1$ through $h+L-|d_1|$ meet
$\{y_0,y'_0\}$. The point $y_0$ itself persists through
all prepends of length at most $I/2-k$ since $a_q(b_1) \ge I-k$.

**Now** $|d_1 f|<I-n$, so $xf$ has a partner on
$Qd_1 f$ through $\lfloor\kappa n^2\rfloor$. Lift this
partner to $z_0\in Qd_1$. Then $x,y_0,z_0$ are three
distinct points merging under one word of length at
most $|f|+\lfloor\kappa n^2\rfloor<L/4-1$ for large $n$.
The order matters. A lift taken on $Qd$ before placing
$y_0$ could disappear in the first prepend. The merging
word $f$ enters only the distance estimate.

Prepend $q$ and a route to mark $z_0$ in this same way,
then $q$ and a route to mark $x$, giving its mate $x'$.
Let $d_2$ be the final word, $D=|d|+4k$ and
$m=\lceil\log_2(n+1)\rceil$. We have $n+|d_2|\le D$.
Take $C$ large enough that
$(m+3)D\le I/2$ and $(m+3)D<a_d(x)$, for example $C=100$.
Then $x,y_0,z_0$ all persist in $Qrd_2$ for $|rd_2|\le (m+2)D$.

For every suffix $u$ of length at most $(m+2)D$ use the
graph $G^u_t$ of Section 32 with histories ending in $u$.
Take $t_0=\lfloor L/4\rfloor$, $t_0\le t\le t_0+mD$.
A graph of this kind has no loops and contains the
merger graph through $t$ on $Qu$. An edge in $G^{ug}_t$
pulls back to edges in $G^u_{t+|g|}$, since we can append
$g$ to a history. All these budgets fit for large $n$.

When $u=rd_2$ as above, the two placed pairs at $x,y_0$
meet all history images and all their prepends through
$h$. Both mates occur in $Qu$ and each differs from
its own partner. Otherwise $u$ itself holds the partner
and also contains another vertex of the triangle, which
is impossible. In $G^u_t$ write $N$ for the neighbourhood
operator. The two complete joins of Section 32 give
$$
             N(x')\ \dot\cup\ N(y'_0)\ \subseteq N(z_0).
                                                                  \tag{196}
$$
Indeed $z_0$ is adjacent to $x,y_0$, and $N(x')\subseteq N(y_0)$ whereas $N(y'_0)$ is disjoint from $N(y_0)$.

Minimize the degree in $G^u_t$ over all $|u|\le s$
and all vertices there, obtaining $m(s,t)$. For
$s\le mD$, take any such vertex and append a route
to a preimage of $z_0$ under $d_2$, then $d_2$. This
costs at most $D$. Lifting $x$ gives a distinct
neighbour through $t_0$, by the common merger of
the triangle. Hence $m(s,t_0)\ge1$. Using (196) at
the end of the same extension and lifting back gives
$$
                m(s,t+D)\ge 2m(s+D,t)
$$
for $s+D\le mD$ and $t_0\le t\le t_0+(m-1)D$.
Iteration gives $n-1\ge2^m$, a contradiction.
This proves (194) and hence (195). $\square$

### 33.1. A gap on every image

For $k\log n=o(I)$, put $B_1=I-2k-1$. Then for **every**
$d$ of length at most $B_1-k-n$ and every $x\in Qd$,
$$
 \begin{split}
              a_d(x)\le k&\quad\Longleftrightarrow\quad c_d(x)\le k,\\
         a_d(x),c_d(x)&\notin(k,B_1-|d|-n] .
 \end{split}                                                     \tag{197}
$$
Indeed (195) gives (174) with $q,b_1,B_1$ for the word,
point and budget. Repeat the two routes of (193) with this
selector. A merger in the displayed interval gives a removal
within $k$, and a removal in it gives a merger within $k$.
Either operation within $k$ gives the other within $k$.
In particular even on images unrelated to $q$, moving the
threshold across this gap cannot change which points have
partners. The graph of partners can still change.

## 34. An integral partition into sets of small merging diameter

Here we change the object being minimized. For a time $a$ let
$H_a$ join distinct states mergeable through $a$. Write
$$
 \begin{aligned}
   B(a)&=\max\{x(Q):x\ge0,\ x(C)\le1
                         \text{ for every clique of }H_a\},\\
   K(a)&=\min\{|\Pi|:\Pi\text{ partitions }Q
                              \text{ into cliques of }H_a\}.
 \end{aligned}
$$
The second quantity is the chromatic number of the complement.
The first is its fractional chromatic number, by linear programming
duality. In particular $B(a)\le K(a)$. We allow a different
merging word for each pair in a part. We make no assertion that
an entire part is one fibre of a word.

**Theorem 53.** On any strongly connected cubic sequence, after
extraction there are constants $d>0$, $\rho\ge\alpha$, an integer
$k\ge1$ and images $Y$ of size $(\rho+o(1))n$ reached in $o(n^3)$
letters such that for every fixed $0<t<d$,
$$
         K(\lfloor tn^2\rfloor)
             =B(\lfloor tn^2\rfloor)+o(n)
             =(\rho/k+o(1))n,\qquad \rho/\alpha\in\mathbb N .
                                                                  \tag{198}
$$
On $Y$, one can remove $o(n)$ vertices so that the clique number
at this time is $k$ and the remaining vertices admit a partition
into $k$-cliques. One can obtain any fixed number of such packings
on $Y$, each missing $o(n)$ vertices, with **no pair repeated**
between packings.

The value of the fractional program, the integer $k$ and a
linear packing on a suitable image come from
[PR 41, Part 12](pr-41.md#transporting-clique-weights-through-quadratic-time).
We prove the almost complete packing and the integral assertion
on $Q$. There are two issues. We must spread fractional weights
over different pairs while staying inside the family of words
used to define $\rho$. And an exceptional output in the lift to
$Q$ may have many inputs. We address the first by an information
argument with inserted returns and the second by using the
fractional program again on the exceptional inputs alone.

### 34.1. Choosing the common images

Write $G(t)=H_{\lfloor tn^2\rfloor}$. We recall exactly the
setup from Part 12. Use $v$ of length $o(n^2)$, $A=Qv$ and
$d_0>0$ there, so that $G(4d_0)[A]$ has $o(n^2)$ edges.
Let
$$
       \mathcal W_j=\{v f_1 v\cdots f_j v:
                                    |f_i|\le d_0 n^2\}.
$$
The minimum rank densities for fixed $j$ have limits $\rho_j$
decreasing to $\rho$. Part 12 gives $\rho/\alpha\in\mathbb N$
and $B(\lfloor tn^2\rfloor)/n\to\rho/k$ for $0<t<d$
with some $0<d<d_0$.

Choose $j=j_n\to\infty$ sufficiently slowly and take $z$
of minimum rank in $\mathcal W_j$, $Y=Qz$. Then
$$
 |Y|=(\rho+o(1))n,\qquad
 |Qw|\ge |Y|-o(n)\quad
                 (w\in\mathcal W_i,\ j\le i\le 6j+10).
                                                                  \tag{199}
$$
We take $j=o(n)$, so these words have length $o(n^3)$.
We use the following properties for every fixed $0<s<t<d$.
They hold simultaneously by a slow diagonal choice on rational
thresholds and monotonicity, using intermediate rational
thresholds when necessary.

* On deleting $o(n)$ points, $Y$ has no $(k+1)$-clique in
  $G(t)$. Indeed (7) of Part 12, with the larger threshold
  still in the constant interval, gives a feasible row on
  $Y$ within $o(n)$ in $\ell^1$ of $\mathbf1_Y/k$. Delete
  the entries at most $1/(k+1)$. The tolerance can be taken
  to zero by first sending the two fixed parameters there
  to infinity and then letting them grow slowly with $n$.
* Let $w\in\mathcal W_i$ with $i\le6j+10$. Except on $o(n)$
  **outputs** of $Qw$, every $G(s)$-clique pulls back to a
  $G(t)$-clique on $Q$. More precisely, there is one such
  exceptional set $D$ for which the assertion holds for all
  cliques disjoint from $D$. Use
  [PR 42, (106)](pr-42.md#37-lifting-whole-sets-through-a-long-word)
  on $A$ after the initial $v$, with upper threshold strictly
  between $s,t$. For fixed $i$ the remaining word has length
  $O(n^2)$, and at every cut the image is contained in $Ap$
  with $|p|\le d_0 n^2+|v|$. Each edge there at time $d_0 n^2$
  lifts to a distinct edge of $G(4d_0)[A]$ by taking a section.
  Finally lift through $v$ by (1).
* For every row feasible at $t$ on $Q$, one can discard
  $o(n)$ mass so that its transport by the same $w$ is
  feasible at $s$. This is the weighted comparison in
  [Part 12, Sections 1–2](pr-41.md#1-a-weighted-comparison-at-the-cuts-of-a-word).
  It is uniform in both word and row. In particular
  $o(n)$ outputs have preimage of total feasible mass $o(n)$,
  by the singleton inequalities after the transport.

In the last two items the estimates for all the indicated indices
follow by first using the result at bounded $i$. We only need the
diagonal growth of $j$, with no specified rate.

### 34.2. Dispersion with a schedule of returns

We need the following consequence of the method in
[PR 43, Theorem 46](https://github.com/dongxuelian2/cerny-direct-attack/blob/daa57fbc47fcd298e484ed195c115c6defb89084/drafts/pr-43.md#28-moving-almost-every-pair-off-a-sparse-graph).
For every two graphs $D_1,D_2$ on $Y$ of bounded maximum degree
there exists a word $f$ starting in $v$, ending in $z$, with
$zf$ in one of the families of (199), such that
$$
        \#\{xy\in E(D_1):(xf)(yf)\in E(D_2)\}=o(n).
                                                                  \tag{200}
$$
Here and below expressions such as $(xf)(yf)$ denote unordered
pairs. We include the adaptation because (199) only bounds the
loss along a prescribed type of product.

Take $D=\lfloor n\sqrt j\rfloor$ and $m=\lfloor d_0n^2/D\rfloor$.
After an initial $v$ use $J=jm$ slots, each allowing an arbitrary
word of length at most $D$. Immediately after each group of $m$
slots apply $v$. Thus $J/n\to\infty$, $D/n\to\infty$. Every
completed schedule followed by $z$ gives a word $f$ as above.
Every partial schedule loses $o(n)$ points of $Y$ by completing
it, using that consecutive copies of $v$ in the concatenation
can have an empty intervening word.

First let $D_1$ be a matching. For any placement of the slots
use the four symbols of PR 43, Section 28.3 on the image of $Y$.
An edge is damaged if either endpoint has another preimage in
$Y$ at its output. Mark both images by a star. Give each
undamaged edge an independent fair sign at both its outputs,
and use zero elsewhere. The resulting observation $\Phi$ costs
at most $2n$ bits. There are $o(n)$ stars, uniformly. Reading
stars as zero, the expected product at two distinct positions,
conditional on the word, is the indicator of an undamaged
image edge there.

At cut $i$ maximize over laws on the first $i$ slots the
minimum entropy of the final observation over deterministic
completions of the schedule, without $z$. These values are
nondecreasing, since the next slot can use any fixed word.
For some step the increase is at most $2n/J=o(1)$. Let $W$
be a maximizing random prefix just before this slot, with
the initial $v$ and any scheduled copies of $v$ included.
For any finite list of possible words $t_i$ in the next
slot, use a uniform index as competitor. There is a common
completion $s$, including the scheduled $v$ after this slot
if applicable, for which
$$
       \mathbb E_i\,\big\|\mathcal L(\Phi(Wt_i s))-
                      \mathcal L(\Phi(Wt_{\rm random} s))
                                    \big\|_{\rm TV}=o(1).
$$
In fact take the minimizing completion for the competitor.
The entropy increase bounds the mutual information with the
index since the conditional entropies are at least the earlier
value. Use Pinsker's inequality. The bound is independent
of the chosen list.

We claim that for each distinct $a,b$ the probability that
$D_1W$ contains $ab$ is $o(1)$ uniformly, including images of
damaged edges. Suppose it is at least $\theta>0$. In the
mixture after the completion, the set $E$ of positions with
star probability at least $\theta/4$ has size $o(n)$. The
graph $D'$ of correlations at least $\theta/4$ has degree
at most $4/\theta$, since the correlations sum to at most
one at each vertex. For all but $o(1)$ of the indices we
must have
$$
                   at_i s\in E
               \quad\text{or}\quad
                     (at_i s)(bt_i s)\in E(D').
$$
Indeed under the conditional law a witnessing edge gives
either a star at the first position or an intact edge at
the indicated two positions. When the positions coincide
only the first event is possible.

Choose an integer $K$ with $4/(K\theta)<\alpha/4$, then a
fixed integer $l>4K/\theta$. By
[PR 43, Theorem 25](https://github.com/dongxuelian2/cerny-direct-attack/blob/daa57fbc47fcd298e484ed195c115c6defb89084/drafts/pr-43.md#20-any-fixed-number-of-alternatives-by-moving-either-of-two-tokens)
and the independent set $Z$, either $a,b$ merge in $O_l(n)$
letters, or for every $p\in Q$ there are $l$ words of length
$O_l(n)$ taking $a$ to $p$ and taking $b$ to distinct states.
In the first case use the list merging them and then routing
to each $p$. This puts all but $o(n)$ of $Qs$ in $E$, impossible
by (2). In the second use the entire list of $nl$ words.
For all but $o(n)$ points $p$ all their indices work.
At most $n/K$ positions have more than $K$ preimages
under $s$. Outside their $D'$-neighbourhood, $E$ and
the images of the exceptional $p$, there is still some
$ps$, since $|Qs|\ge(\alpha-o(1))n$. Its neighbours have
at most $4K/\theta$ preimages in total, contradicting $l$.
The lists fit by $D/n\to\infty$. This proves the claim.

Take $f=Wz$, which uses at most $j$ complete groups before
the terminal word, allowing a final incomplete group ending at
the initial $v$ of $z$. The expected number of matching edges
going to $D_2$ is $o(n)$. Indeed first exclude edges incident
at the output to a point with more than $K'$ preimages under
$z$. This costs at most $n/K'+o(n)$ edges since $Wz$ loses
only $o(n)$ positions of $Y$. The remaining target graph
lifts to at most $(K')^2 |E(D_2)|$ pairs before $z$. Apply
the claim for fixed $K'$ and let $K'$ tend to infinity.
For bounded degree $D_1$ partition its edges greedily into
a bounded number of matchings. Use the tuple of four-symbol
observations, still of entropy $O(n)$, in the same proof.
The resulting law works for all the matchings. Choose a
realization to obtain (200).

### 34.3. Spreading the weights of cliques

Fix $0<s<t<d$. Use the case $k\ge2$ first. On $Y$ at
time $s$ delete $o(n)$ vertices so that every clique
has size at most $k$. The fractional covering cost of the
remainder is at most $B(\lfloor sn^2\rfloor)$ by restriction.
A fractional cover can be made into a fractional partition
by replacing pieces of each clique with subsets to remove
any excess at each vertex in turn, discarding empty sets.
If the weights are $\lambda_C$, then
$$
           \sum_C(k-|C|)\lambda_C
                       \le kB(\lfloor sn^2\rfloor)-|Y|+o(n)
                        =o(n).
$$
Discard the smaller cliques. We have a fractional matching
on $k$-cliques covering all but $o(n)$ weight of $Y$.
Write $p_{xy}$ for its load on each pair. The total of
these loads at a vertex is at most $k-1$.

Consider any prescribed graph $D_1$ of bounded degree on $Y$.
For fixed $\epsilon>0$ use for $D_2$ in (200) the graph of
$p_{xy}\ge\epsilon$. This has degree at most $(k-1)/\epsilon$.
Using $f$ of (200), lift the fractional matching through
$f$ onto $Y$, as follows. Its target is $Y$ since $f$ ends
in $z$ and the image from $Y$ misses $o(n)$ points by (199).
Discard all cliques incident to one of these missing points
or to an exceptional output in the second item of Section 34.1.
This costs $o(n)$ load because each vertex has load at most
one. Take a fixed preimage in $Y$ for each remaining point.
The lift gives a fractional matching of $k$-cliques in $G(t)[Y]$,
by that same item. Distinct positions have distinct chosen
preimages. Discard every lifted clique using a pair in $D_1$
of lifted load at least $\epsilon$. There are $o(n)$ such pairs
by (200), since their image pairs have load at least $\epsilon$
in the original matching. Again this costs $o(n)$ weight.

For any fixed integer $l$ repeat the construction $l$ times
with $\epsilon=1/l$. At each stage use the graph of pairs
of load at least $1/l$ in **any** earlier lifted matching.
Its maximum degree is bounded in terms of $l,k$. Average
the $l$ matchings. A pair can have load at least $1/l$ in
at most one of the matchings, so the maximum pair load in
the average is at most $2/l$. Let $l$ grow slowly. The result
has degrees at most one, total degree $|Y|-o(n)$ and maximum
pair load $o(1)$.

### 34.4. Passing to an ordinary matching

We give the short probabilistic argument in the form needed
here. This is the thinning method for almost perfect
hypergraph matchings. Compare
[Pippenger's theorem as stated by Alon and Yuster](https://web.math.princeton.edu/~nalon/PDFS/ayhyper2.pdf#page=2).
We use real weights and allow an exceptional set in the
degree estimate.

Suppose a $k$-uniform hypergraph on at most $n$ vertices
has weights $\lambda_F\ge0$, degrees $d_i=\sum_{F\ni i}\lambda_F$
bounded by a constant, maximum pair load $o(1)$ and
$\sum_i|d_i-1|=o(n)$. In particular every weight is $o(1)$
since $k\ge2$. Fix $0<p<1/2$. Select edges independently
with probabilities $p\lambda_F$. Keep the selected edges
meeting no other selected edge and remove from further
consideration **all** vertices of selected edges. Multiply
the weights on the surviving edges by $\exp((k-1)p)$.

For a bounded set $S$ of vertices the probability they all
survive is
$$
      \prod_{F\cap S\ne\varnothing}(1-p\lambda_F)
             =\exp\left(-p\sum_{i\in S}d_i+o(1)\right).
                                                                  \tag{201}
$$
Indeed the total overcount is bounded by the sum of pair
loads in $S$, and the sum of squared weights here is $o(1)$.
Call all but $o(n)$ vertices typical, with degree
$1+o(1)$ uniformly. We can restrict the moment calculation
at all but $o(n)$ typical vertices $i$ to incident edges
entirely typical, losing $o(1)$ weight there. The sum of
the omitted incident weights is $o(n)$ by bounded degrees.

Let $U_i$ be the survival indicator and $D_i$ the rescaled
degree on surviving edges, zero when $i$ is removed.
At the indicated vertices (201) gives
$$
   \mathbb E U_i=e^{-p}+o(1),\qquad
   \mathbb E D_i=e^{(k-1)p} e^{-kp}+o(1)=e^{-p}+o(1).
$$
In the second moment of $D_i$, pairs of incident edges
sharing another vertex have total product weight $o(1)$.
For each first edge sum the pair loads at $i$ and each
of its other vertices. The remaining typical pairs have
union size $2k-1$, so
$$
              \mathbb E D_i^2=e^{2(k-1)p} e^{-(2k-1)p}+o(1)
                                   =e^{-p}+o(1).
$$
Since $U_iD_i=D_i$, this gives
$\mathbb E\sum_i|D_i-U_i|=o(n)$. Also the surviving
population is $e^{-p}$ times its former size up to $o(n)$
with probability tending to one, by (201) for pairs.
The expected number of vertices removed without being
covered by the kept matching is at most
$$
          2kp^2\sum_i d_i^2\le 2kp^2(n+o(n)).
$$
Charge them to intersecting selected edges. Thus there is
a choice with at most $5kp^2 n$ such losses for which
the new degree error is $o(n)$ and the population estimate
holds. Boundedness of degrees and the pair load condition
persist for any fixed number of rounds.

After $r$ rounds the uncovered population is at most
$(e^{-rp}+5krp^2)n+o(n)$. For each tolerance first take
$p$ small and $r=\lceil p^{-3/2}\rceil$, then take $n$
large. Thus there is a matching missing $o(n)$ vertices.
For a further matching discard all edges using earlier
matched pairs in the fractional system before the first
round. This costs $o(n)$ weight by the maximum pair load
bound, for any fixed number of earlier matchings. Finally
one may first delete all the exceptional vertices for the
clique number at $t$, again losing $o(n)$ weight.
This proves the packing assertions. For $k=1$ they follow
directly by the first item of Section 34.1.

### 34.5. The price of exceptional inputs

Use the almost perfect packing on $Y$ at $s$, filling the
remaining places with singleton parts. Pull this partition
back through $z$ to $Q$. With $D$ the exception in the
second item of Section 34.1, first remove $D$ from the
terminal parts. Their preimages give a partition of
$Q\setminus z^{-1}D$ into at most $(\rho/k+o(1))n$
cliques of $G(t)$.

Put $U=z^{-1}D$. By the last item of Section 34.1 the
fractional cover cost $b_U$ on $G(t)[U]$ is $o(n)$.
Indeed any feasible row there extends by zero on $Q$,
and all its surviving mass after $z$ is supported on $D$.
For $U\ne\varnothing$ greedily remove a clique of size
at least $m/b_U$ when $m$ vertices remain, by restricting
a fractional cover. After at most
$\lceil b_U\log(n/b_U)\rceil$ steps at most $b_U$
vertices remain, which can use singletons. Hence the
number of additional cliques is $o(n)$ even when the
number of exceptional inputs is linear. This proves the
upper bound in (198). The reverse inequality is fractional
duality. $\square$

## 35. Exact transport at integer optima

For an integer $r\ge1$ put
$$
 A_r(a)=\max\{x(Q):x\in\mathbb Z_{\ge0}^Q,\
                       x(C)\le r\ \text{for each clique of }H_a\}.
$$
So $A_1$ is the independence number. We will compare $A_r$ at
two different times and at two different capacities. Strengthening
a bound on $A_r$ by one unit at a time can be expensive. Instead
we will change the capacity and insert a whole independent set in
one operation.

**Theorem 54.** In a strongly connected synchronizing automaton put
$h=n-1$. For $A_r(a+h)>r$ we have
$$
 \begin{aligned}
      A_{nr}(a)&\ge n A_r(a+h)+A_1(a),\\
      (nr-1) B(a)&\ge n A_r(a+h).
 \end{aligned}                                                   \tag{202}
$$
The same $n$ words give both inequalities and work against all
the clique constraints at once. More precisely, for any integer
row $x$ feasible at $a+h$ of mass greater than $r$ there exist
$w_1,\dots,w_n$ of lengths at most $h$ such that
$$
 C\ \longmapsto\ (r-xM_{w_i}\mathbf1_C)_{i=1}^n
                 \ \in\mathbb Z_{\ge0}^n\setminus\{0\}            \tag{203}
$$
is injective on the cliques at $a$.

**Proof.** The rows $xM_w$ through length $h$ span the entire
row space. Starting with dimension one the spans grow until
invariant, when they contain the translates by a reset and
routes to all states. Choose a basis from these rows. The
preimage of any clique at $a$ under $w_i$ is a clique at $a+h$
or empty. Thus the entries in (203) are nonnegative. Its
injectivity follows from the basis. If the entries were all
zero, the column $\mathbf1_C-(r/x(Q))\mathbf1$ would be zero,
impossible since its constant term is strictly between zero
and one.

Consequently $y=\sum_i xM_{w_i}$ has mass $n x(Q)$ and
$y(C)\le nr-1$ for **every** clique at $a$. Take a maximizing
$x$. Add an independent set of size $A_1(a)$ to $y$ at
capacity $nr$, or use $y/(nr-1)$ at unit capacity. This
proves (202). $\square$

Here is the effect at the times in Section 34. Fix any compact
interval $[s,t]\subset(0,d)$ with $s<t$. We count integer
times $a$ in $[sn^2,tn^2]$.

**Corollary 55.** On the extraction of Theorem 53 there are
integers $l=l_n\to\infty$ such that at all but $o(n^2)$ of
these times, simultaneously for $1\le j\le l$ and $r=jk$,
the following hold.

* $K$ and $A_r$ are constant on $[a,a+ln]$.
* With $m=K(a)$, the deficit $D_r=rm-A_r(a)$ satisfies
  $1\le D_r=o(n)$. Every optimal partition $\Pi$ at $a$ pulls
  back under every $|w|\le ln$ to an optimal partition at
  $a+ln$. In particular **every part is hit**. Any two
  partitions so obtained have a perfect matching of parts
  by nonempty intersection.
* If $x$ attains $A_r(a+ln)$, then for every $|w|\le ln$ the
  row $xM_w$ attains $A_r(a)$. On the same fixed $\Pi$,
  $$
        0\le r-xM_w\mathbf1_C\in\mathbb Z\quad(C\in\Pi),
        \qquad \sum_{C\in\Pi}(r-xM_w\mathbf1_C)=D_r.              \tag{204}
  $$
  Thus through this whole interval each word has only
  $o(n)$ nonsaturated parts, but no part is saturated under
  all of the first $n$ basis words of Theorem 54.

There is also a conclusion for **all** integer capacities
$1\le r\le l$ without the divisibility restriction, at the
same times after possibly decreasing $l$:
$$
             r B(a)-A_r(a)\ \ge\ \rho/k-o(1).                    \tag{205}
$$
Thus the approximation in (198) does not in general permit
rounding an optimizer at any bounded denominator with
arbitrarily small *absolute* loss under the cubic hypothesis.

**Proof.** For fixed $r=jk$ put weight $j$ on each of the
remaining vertices of $Y$ in Theorem 53 and zero elsewhere.
This gives
$$
             (\rho j-o(1))n\le A_r(a)\le rB(a)\le rK(a)
                                    =(\rho j+o(1))n .
$$
The estimates are uniform even on a slightly larger compact
interval by monotonicity. Thus each of the integer functions
$K,A_k,A_{2k},\ldots$ has total variation $o(n)$ there for
fixed index. A drop affects at most $Ln$ starting times of
intervals of length $Ln$ for fixed $L$. Take a slow diagonal
choice for all the indicated bounds, including $D_r=o(n)$.

The pullback inequalities are exact before passing to any
limit. Empty parts could be discarded, contrary to optimality
at $a+ln$. For the matching assertion, a subfamily of one
partition meeting fewer parts of the other could be replaced
by the restrictions of those parts to its union. This would
reduce the number of cliques. Apply Hall's theorem. The
forward statement follows from feasibility, preservation of
mass and the plateau of $A_r$. Summing gives (204). Apply
(203) to just one part to see that $D_r\ge1$.

For (205), the total variation of $B$ on the larger interval
is also $o(n)$. Therefore
$$
       \sum_{sn^2\le a\le tn^2} (B(a-h)-B(a))=o(n^2).
$$
Outside $o(n^2)$ times we may require
$l(B(a-h)-B(a))=o(1)$ with a slow diagonal choice. By (202)
at $a-h$,
$$
         rB(a)-A_r(a)
              \ge B(a-h)/n-r(B(a-h)-B(a)).
$$
Here $A_r(a)>r$ holds by placing mass $r$ at each point of
$Z$, taking $d$ within the separation interval of $Z$.
This proves (205). $\square$

In (204) the positions of the integer errors can depend on
the word. Also the matching on parts for one pair of partitions
need not agree with a matching chosen for another pair. We
have not inferred a common transversal from pairwise matchings.

## 36. Separating the times in the two coordinates

There is a change in the pair argument which is useful for
arbitrary, possibly very close pairs. We want to send the first
input to a specified state. We want the **alternatives for the
second input** to remain separate for a long time. It is harmless
if a particular alternative merges with the first input during
that time. This choice removes a dependence on the remaining
length in the cost of one step.

Let $v,p,B$ satisfy
$$
     p\in Qv,\qquad pw\notin(Qv\setminus\{p\})w
                                     \quad(|w|\le B).             \tag{206}
$$
Write $l=2n+|v|$. We only need the separation half of
[R-QUADRATIC-PROTECTION](../research/cor-quadratic-protection.md).
All the claims up to the asymptotic application are finite.
We use strong connectivity and synchronization.

**Lemma 56.** For $j\ge1$ with $jl\le B$ and any inputs $a,b$
and destination $q$, one of the following holds.

1. A word of length at most $jl$ sends both inputs to $q$.
2. There are $j$ words $u_i$ of lengths at most $jl$ with
   $au_i=q$, and the $j$ positions $bu_i$ are distinct and
   independent through $B-jl$.

There is no requirement that $\mu(a,b)$ exceed $B$ in
the second alternative. In fact only the shorter assumption
$\mu(a,b)>(j-1)l$ is needed to produce that alternative.

**Proof.** Modify the proof of
[T-PAIR-FANS](../research/thm-pair-fans.md).
If the shorter assumption fails, merge and route to $q$.
Otherwise use the directed relations
$E_i=\{(aw,bw):|w|\le il\}$ for $0\le i<j$. All are loopless.
Let $d_i$ be the largest size of an independent set through
$B-il$ among the outneighbours of one point in $E_i$.
Omit the root from the independence test. Now $d_0=1$
even for $B\ge\mu(a,b)$.

If $d_{i+1}=d_i$, take a maximizing root $x$ and set $S$
at $i$, and put $P=\{y:(y,p)\in E_{i+1}\}$. For $|w|\le2n$,
$$
            \mathbf1_S^{\mathsf T}M_{wv}\mathbf1_{\{p\}}
                         =e_x M_{wv}\mathbf1_P.                   \tag{207}
$$
Here $\mathbf1_S$ is a column. The left side is at most one
by independence and a hit implies the right side is one.
If only the right side were one, add $p$ to $Swv$ among
the outneighbours of $xwv$. The old positions remain
independent and (206) separates the new one from all of them.
This contradicts the assumed equality of sizes.

The rows $(\mathbf1_S^{\mathsf T} M_w,e_xM_w)$ through
$2n$ letters span the rows through all lengths by the
invariant span argument. Thus (207) holds for a reset to a
preimage of $p$ under $v$. This gives $|S|=0$ since $p\notin P$,
a contradiction. Monotonicity now gives $d_{j-1}\ge j$.
Route its root to $q$ using a common additional word of
length at most $n-1$. This proves the lemma. $\square$

### 36.1. One law with a quadratic cost in the inverse tolerance

Compare the marking argument of
[PR 43, Lemma 49](https://github.com/dongxuelian2/cerny-direct-attack/blob/daa57fbc47fcd298e484ed195c115c6defb89084/drafts/pr-43.md#301-dispersing-one-row-away-from-a-prescribed-point)
and the distance gaps in
[PR 41, Part 17](pr-41.md#dispersing-visits-and-reducing-the-distance-to-integer-rows).
No choice of a gap between distances to the destination
is needed here.

**Theorem 57.** Take $j\ge2$ with $T=(1+j^2)l\le B$.
For any probability row $r$ and $a,q\in Q$ there is a law
of $W$ through $T$ with $aW=q$ such that, for every further
word $s$ through $B-T$,
$$
     \mathbb E(rM_{Ws})(y)\le \frac1j+
       \frac1j\big|s^{-1}\{y\}\big| \qquad(y\ne qs).             \tag{208}
$$
In particular for the empty continuation the bound is $2/j$
at every other point.

**Proof.** First route $a$ to $q$. Keep an unused row, initially
the transport of $r$ on this route. While the unused mass at
some $x\ne q$ exceeds $1/j$, remove it there. Use Lemma 56
at $(q,x)$ with destination $q$. Merge in the first case,
and use a uniform choice of the $j$ words in the second.
Transport the remaining unused row by the **average** matrix
of this operation. All choices of the successive laws can
therefore be made before sampling, and we sample independently.

There are at most $j$ operations. Of each removed parcel at
most a $1/j$ fraction can reach any one $y\ne qs$ in
expectation. Indeed fix the entire later continuation,
including $s$. It has length at most $B-jl$ after that
operation, so in the second case all alternatives stay
distinct from one another. In the first case none contributes.
The final unused row before $s$ has each entry off $q$ at
most $1/j$. Adding the two contributions proves (208).
$\square$

In particular for any fixed $G\subseteq Q\setminus\{q\}$
there is a law with $aW=q$ and
$$
              \sup_{x\in Q}\Pr(xW\in G)\le 2|G|/j .              \tag{209}
$$
Use minimax against the law $r$ of $x$, with $s$ empty.
The order of quantifiers differs from (208). For a deterministic
application take any list of $m$ other inputs and give them
individual forbidden sets $G_i$ disjoint from $\{q\}$. Using
the union in (209) works if $2m|\bigcup_i G_i|<j$.
When the forbidden set is common of size $g$, one can thus
handle $\lfloor(j-1)/(2g)\rfloor$ other inputs simultaneously.
They need not be independent.

### 36.2. Making a deviation permanent before dispersing the rest

An auxiliary word $t$ can reduce the size of the target. Write $g=|t|$.
First, (208) has the following variant. For $j\ge2$ put
$$
               T_j=(1+j^2)l+jg .
$$
If $T_j+g\le B$, there is a law through $T_j$ with $aW=q$ and
$$
            \mathbb E(rM_{Wt})(y)\le 2/j\qquad (y\ne qt).         \tag{209a}
$$
Indeed, check the unused row **after** applying $t$ at the end
of a trial. If some entry off $qt$ exceeds $1/j$, append $t$,
remove the mass at that point and use Lemma 56 with first input
$qt$ and destination $q$. This operation, including $t$, costs
at most $g+jl$. The next check uses the new unused row, averaged
over the operation. At most $j$ operations are possible. At
termination count the last $t$ only for the observation.
The separated positions from each operation remain distinct
even through this last word, giving (209a) by the proof of (208).

Let $D(y)=\sum_i\operatorname{dist}(y_i,\mathbb Z)$ for any
real row, with no sign restriction. Take $\varnothing\ne F\subsetneq Q$,
$k=|Ft|$, $K=128k$, and $|m|\ge1/2$. Suppose
$$
         |y M_w\mathbf1_F-m|\le K^{-2}\qquad(|w|\le H).
                                                                    \tag{210}
$$

**Corollary 58.** Under (206) there is a constant $C_k$ depending
only on $k$ such that
$$
       \min(H,B)\le C_k\left(l(1+D(y))^2+g(1+D(y))\right).        \tag{211}
$$
If $k=1$, independently of (206) one has
$$
                  H\le C_k(n+g)(1+D(y)).                        \tag{212}
$$
For (212) a coalesced subset need not be an entire fibre.

**Proof.** Choose $1\le i\le K$ with $|im-b|\le1/K$
for an integer $b\ne0$, by the pigeonhole principle on
fractional parts. Start with $z=iy$. Throughout the construction
$D(z)\le D_0=K D(y)$, since at each output the distance
to integers is at most the sum of the distances at its inputs.
The decreases at different outputs add.

As in Part 17 of PR 41, round the current row to a nearest
integer row $z_0$. Some word $w$ of length at most $n$ has
$z_0 M_w\mathbf1_F\ne b$, by
[L-INCIDENCE](../research/lem-incidence.md). In budget, (210)
gives
$$
       \sum_{x\in w^{-1}F}\operatorname{dist}(z_x,\mathbb Z)
           \ge |(z-z_0) M_w\mathbf1_F|\ge1-2/K.                   \tag{213}
$$
For (212) append $w$ and then $t$.
All the inputs of (213) go to a single output. The sum of
their actual values is within $2/K$ of an integer. At that
output even the contribution of additional inputs can leave
a decrease of no less than $1-4/K$, by subadditivity. This
proves (212) by iteration until another step would exceed $H$.

For (211) put
$$
      j=\lceil32k^2(1+D_0)\rceil,\qquad N=\lfloor4kD_0\rfloor+1 .
$$
We will get a contradiction from
$$
                   H\ge N(l+g)+T_j,\qquad B\ge T_j+g.           \tag{213a}
$$
At a trial append $wt$. If the decrease of $D$ is at least
$1/4$, begin a new trial with the resulting row. Otherwise
at least $1-2/K-1/4$ of the sum of distances remains on
$Ft$. Route a point there of distance at least $1/(2k)$
to a preimage of $p$ under $v$ and append $v$. If this
operation alone decreases $D$ by at least $1/(4k)$, also
begin a new trial. Each trial costs at most $l+g$.
Within $N$ trials some resulting row $z'$ must therefore
be supported on $Qv$ with
$$
                 \operatorname{dist}(z'_p,\mathbb Z)\ge1/(4k).
$$
Indeed the decrease at $p$ includes any cancellation in the
last routing. If all trials spent at least $1/(4k)$ the
total decrease would exceed $D_0$.

Now use (209a) **once**, with $a=p$, any $q\in F$, and the
row of distances for $z'$ normalized to mass one. Choose a
realization $u$ for which the original unnormalized row
sends at most $2kD_0/j$ mass to $Ft\setminus\{qt\}$ under $ut$.
By (206) no other point of $Qv$ goes to $qt$ under $ut$.
Hence under $u$ the contribution at $q$ is exactly $z'_p$,
and the sum on $F\setminus\{q\}$ is within $2kD_0/j$ of an
integer. This contradicts (210), since
$$
                  2/K+2kD_0/j<1/(4k).
$$
The budgets in (213a) give (211). $\square$

For bounded $|F|$ use the empty $t$. A reading through $B$
with $B/l\to\infty$ forces $D(y)=\Omega_k(\sqrt{B/l})$.
The extra word in (209a) allows the same estimate if
$|Ft|$ stays bounded and $g=O(\sqrt{Bl})$. The trial stage
does not use any of the protection budget. The permanent
separation in the last stage permits all the earlier
cancellations, and removes a factor $1+D(y)$ that would
arise from dispersing at every trial.

## 37. A quadratic interval with two exact scalar tests

The comparisons in Section 27 use averages over two lengths.
Here we obtain exact integer comparisons. The main change is
to look at the **inputs of the nonsingleton classes** of
the remaining word. There are few of these on a suitable
trajectory. Counting arrivals in just this small set gives
an exact first attainment time. This is useful because a
partition of all $n$ states no longer needs to be specified
in the statement about first attainment.

In this section $xM_w(C)$ means the sum of the entries of
$xM_w$ on $C$, and $\chi_X$ is the indicator **row** of $X$.
Use Theorem 35 on the cubic sequence.

**Theorem 59.** There is a constant $c>0$ and, for each
sufficiently large member of the sequence, a word of length
$L=\lfloor cn^2\rfloor$ with sets $C_i\subset X_i\subseteq Q$
and $U_i\subseteq Q\setminus X_i$ at its cuts $0\le i\le L$.
Write $v_{ij}$ for the intervening word when $i\le j$. We have
$$
 \begin{gathered}
   |X_i|=(\alpha+o(1))n,\qquad
   |C_i|=s=o(n),\qquad s\to\infty,\\
   X_i v_{ij}=X_j,\qquad C_i v_{ij}=C_j,\qquad
   U_i=v_{ij}^{-1}U_j .                                        \tag{214}
 \end{gathered}
$$
Both forward maps in (214) are bijections. Each $X_i$ is a
subcubic word image. For all $0\le i,j\le L$ in **either**
order and all $|w|\le 2L$, put $g=\mathbf1_{\{|w|<j-i\}}$.
Then
$$
 \begin{aligned}
   \chi_{X_i}M_w(C_j)&\le s-g,\\
   \chi_{X_i}M_w(U_j)&\ge g,\\
   |C_j\setminus X_i w|&\ge g+|X_i|-|X_i w|.
 \end{aligned}                                                   \tag{215}
$$
In particular for $i\le j$ the first time at which **any
one** of the following conditions is possible is exactly
$j-i$, and $v_{ij}$ realizes all three:
$$
     \chi_{X_i}M_w(C_j)=s,\qquad
     C_j\subseteq X_i w,\qquad X_i w\cap U_j=\varnothing.         \tag{216}
$$
The first test allows repeated inputs at an output. Even
counting those inputs in full cannot accelerate attainment.
The upper bound $s$ holds for a further quadratic length.

### 37.1. Making replacements on both sides of the attained length

Choose a sharp word in Theorem 35, of length $Dn^2$ with
$1+e=o(D)$ and $D=o(n)$. For each $z$ write $t_z=|z|/n^2$.
Uniformly through $t_z\le K D$ for each fixed $K$,
$$
                     R-|Zzu|\le\lambda t_z+o(D).                 \tag{217}
$$
Indeed on a subsequence with $t_z/D\to0$ use (2), giving
$Pt_z+e$ as upper bound. On a subsequence with positive
limiting ratio use (137).

Choose $f$ minimizing
$$
              |Zfu|+G(t_f),\qquad
              G(t)=\lambda t+\frac{\lambda}{4D}(t-D)^2
                        \quad(t\ge0).                            \tag{218}
$$
The sharp word gives value at most $R+o(D)$. The bound
$Pt_f+e$ on the defect and the quadratic term give
$t_f=O(D)$. Now (217) implies
$$
           t_f=(1+o(1))D,\qquad r=|Zfu|=R-(\lambda+o(1))D.
                                                                    \tag{219}
$$
For any factor of $f$ of length $m$, replace it by a word of
length $b$ and let $r'$ denote the new rank with the two
outside copies of $u$ retained. The exact comparison is
$$
        r'-r\ \ge\
           G'(t_f)\frac{m-b}{n^2}
                 -\frac{\lambda}{4D}\left(\frac{m-b}{n^2}\right)^2,
        \qquad G'(t_f)=\lambda+o(1).                             \tag{220}
$$
Thus **every** shortening strictly increases the rank, since
$G$ is strictly increasing. Even a lengthening by at most
$3cn^2$ cannot decrease the rank if $c$ is sufficiently small.
Here we use integrality and $3c\lambda<1/2$. The curvature in
(218) lets us choose the length using (217) without imposing
an upper cutoff on competitors.

### 37.2. Freezing both ranks

For a cut $a$ of $f$ let $X_a$ be the image of $Z$ under its
prefix, and let $t_a^*$ be the remaining suffix **followed by**
$u$. Thus $X_a t_a^*=J=Zfu$ at every cut. As the cut moves
forward, $|X_a|$ is nonincreasing and $Qt_a^*$ is nondecreasing
by inclusion. Both ranks lie in $[r,R]$. At most
$2(R-r)$ letters change either rank.

In the middle half of $f$ both excesses $|X_a|-r$ and
$|Qt_a^*|-r$ are $\Theta(D)$. For the lower bounds use
(217) on the prefix, allowing a further $u$, and on the
remaining word before the final $u$, allowing a restriction
of its inputs to $Z$. Their lengths before the last $u$
are at most $(3/4+o(1))Dn^2$. Apply (219).

There are $\Omega(D)$ disjoint intervals of length $L$ in
this middle half on which neither rank changes, on decreasing
$c$ further. Indeed tile the middle half by these intervals,
discarding an incomplete interval and each one containing
a rank-changing letter. Fix any of the retained intervals.
Renumber its cuts from zero. Keep the notation $X_i,t_i^*$
at its cuts. Write
$$
       |X_i|=r+d,\qquad Qt_i^*=J\sqcup H,\qquad |H|=h .
$$
Then $d,h=\Theta(D)$. The word $v_{ij}$ maps $X_i$
bijectively onto $X_j$ for $i\le j$, and $t_i^*=v_{ij}t_j^*$.
Hence
$$
                   y=\chi_{X_i}M_{t_i^*}
$$
is the **same integer row** at every cut. It is positive on
$J$ and zero elsewhere. Put
$$
 \begin{gathered}
   P_*=\{p:y(p)\ge2\},\qquad
   V_i=(t_i^*)^{-1}P_*,\qquad C_i=X_i\cap V_i,\qquad
   U_i=(t_i^*)^{-1}H,\\
   s=|C_i|=d+|P_*|,\qquad d+1\le s\le2d .
 \end{gathered}
$$
This proves (214), and in addition $V_i=v_{ij}^{-1}V_j$
for $i\le j$.

### 37.3. Reading the comparison on sets

Take any $i,j,w$ of (215). Follow the prefix up to $i$,
use $w$, and then $t_j^*$. For $i>j$ this repeats the
intervening interval, with $w$ inserted. The lengthening
is at most $3L$, so (220), also for an empty factor, gives
$$
           |\operatorname{supp} y'|\ge r+g,\qquad
           y'=\chi_{X_i} M_{w t_j^*}.
$$
This row has mass $r+d$ on $J\sqcup H$. Its total excess
above one is at most $d-g$, and it has at most $h-g$ zero
entries there. In particular
$$
                y'(P_*)\le |P_*|+d-g=s-g,\qquad y'(H)\ge g .
$$
This proves the first two estimates of (215), even with
$V_j$ in place of $C_j$ in the first. Repeat the excess
calculation using the indicator of $X_i w$ in place of
the row with multiplicities. The support after $t_j^*$
is unchanged and the mass is now smaller by
$|X_i|-|X_i w|$. This gives the third estimate. Equations
(214) and (215) imply (216). $\square$

### 37.4. Interpolating the two tests and tracing the witnesses

In fact a single path works for every intermediate target size.
For $P_*\subseteq A\subseteq J$ put
$$
     V_i(A)=(t_i^*)^{-1}A,\qquad C_i(A)=X_i\cap V_i(A).
$$
For $i\le j$ independently choose **any** $S,T$ in
$$
        C_i(A)\subseteq S\subseteq X_i,\qquad
        C_j(A)\subseteq T\subseteq V_j(A).                       \tag{221}
$$
Then the first time $\chi_S M_w(T)\ge d+|A|$ is exactly
$j-i$, attained by $v_{ij}$. This follows since $y'(A)\le |A|+d-g$, while $C_i(A)$ of size $|A|+d$ goes bijectively
to $C_j(A)$. In particular
$$
       \min\{|w|:C_i w\subseteq V_j\}
       =\min\{|w|:C_i w\subseteq C_j\}=j-i .
$$
These two tests use only $s$ inputs. They allow arbitrary
mergers, even of all $s$ inputs. At the opposite extreme
$V_j(J)=Q\setminus U_j$.

For real rewards $b$ on $J\sqcup H$, give reward one on $P_*$,
zero on $H$ and choose values in $[0,1]$ everywhere else.
Then
$$
                         (y-y')b\ge |\operatorname{supp} y'|-r . \tag{222}
$$
Indeed $yb=\sum b+d$ and $y'b$ is at most the same sum plus
the excess above one of $y'$. Thus every such reward attains
its maximum on the actual trajectory.

There is also a simultaneous description of how a shorter word
violates the tests. For any $i,j,w$ in (215) put
$k=|\operatorname{supp} y'|-r$. On $J\sqcup H$ draw one arc
for each $x\in X_i$:
$$
                x t_i^*\ \longrightarrow\ x w t_j^* .           \tag{223}
$$
There are at least $k$ paths from $P_*$ to **distinct** points
of $H$, with internal vertices in $J\setminus P_*$. No arcs
or internal vertices are shared. Their starting points in
$P_*$ may repeat. Each path witnesses an exit from every
set $A$ of (221), at a possibly different arc of that path.

To prove this, retain one incoming arc per reached vertex.
From each reached vertex of $H$ trace backwards, stopping
on reaching $P_*$ or a vertex without incoming arc.
Interior vertices have original outdegree one, so the traces
cannot cycle or share such a vertex or an arc. At most
$|J\setminus\operatorname{supp} y'|$ traces stop at a missing
vertex. The difference between the number started and this
bound is exactly $k$.

For $i\le j$ and $w=v_{ij}$ all arcs of (223) are loops.
For a shorter $w$ there is always a path, even when no input
from $C_i$ goes directly to $U_j$. Thus assuming a direct
transfer between the two small groups of terminal labels
would impose an additional restriction.

### 37.5. Keeping the same labels for the entire optimizing word

The set of labels given reward one can even be chosen before
choosing the interval. Return to the original indexing of
the cuts of $f$ in (218). Put
$$
    P_0=\{p:|Z\cap(fu)^{-1}\{p\}|\ge2\},\quad
    C=Z\cap(fu)^{-1}P_0,\qquad D_0=R-r .
$$
Then $D_0<|C|=D_0+|P_0|\le 2D_0$, where
$D_0=(\lambda+o(1))D$. For any cut $a$ let
$B_a=C f(0,a]$ and $W_a=(t_a^*)^{-1}P_0$.
The inputs of $Z\setminus C$ remain distinct, separate
from $C$, and go to $J\setminus P_0$. Consequently
$$
        B_a=X_a\cap W_a,\qquad
        |B_a|=|X_a|-r+|P_0|.
$$
For any $a\le b$, any word $w$, and any intermediate
choices $B_a\subseteq S\subseteq X_a$ and
$B_b\subseteq T\subseteq W_b$, we have
$$
     |B_a|-\chi_S M_w(T)
          \ \ge\ G(t_f)-
           G\left(t_f+\frac{|w|-(b-a)}{n^2}\right).             \tag{224}
$$
Indeed the new terminal row, counting $X_a$ with multiplicities
after $w t_b^*$, has at most $|X_a|-r'$ total excess. Its
count on $P_0$ is therefore at most $|P_0|+|X_a|-r'$.
Use (220), retaining the exact difference of $G$.
On the actual segment equality holds, **including across
rank drops**.

In particular the same word $f$ is shortest for each of the
following three tasks on the sparse input $C$:
$$
       Cw\subseteq B_{|f|},\qquad
       Cwu\subseteq P_0,\qquad |Cwu|\le |P_0| .                   \tag{225}
$$
For the last task, adding back the $R-|C|$ other inputs
would give $|Zwu|\le r$. For the other two use (224).
Thus the first two equalities of shortest times do not
depend on the terminal assignment of the individual inputs,
and the last one does not even prescribe the target states.

A quantitative feature of (224) is that every saving of
$m$ letters, $0\le m\le b-a$, leaves at least
$\lambda m/(2n^2)$ of the inputs of $B_a$ outside $W_b$,
by $G'\ge\lambda/2$. At a saving equal to a positive
fraction of the entire length this is a positive fraction
of the original $|C|$. This comparison uses a cost on the
full state space to produce a statement on a set of density
tending to zero.

## 38. Attaching a vector to each state

The scalar count in Section 37 is additive over inputs, while
the cost is a function of the set of occupied outputs. We can
keep additivity and ask to reproduce **all inner products**
on the outputs. Give state $i$ a vector $a_i$. A map $s$
presents the vectors
$$
                    \left(\sum_{is=j}a_i:j\in Qs\right).
$$
The goal for this list is an orthonormal system. We allow
different rotations at different measurements. The vectors
$a_i$ themselves must be the same at every measurement.

There are two reasons for the choice of target. The squared
distance to it can be charged directly to rank loss by
starting with a basis indexed by $Z$. Also, the comparison
after a change of word gives a **positive semidefinite matrix
on the original state space**. Its kernel contains all the
initial coordinate rows, and (229) below charges escape from
that kernel along every word. The dimension of the observation
is allowed to be linear in $n$ with no dimension factor on the
right of (229).

### 38.1. An exact finite identity

Use (2) at any positive price $b$ and write $N_s$ for $M_s$
with its zero columns removed, in a fixed order on $Qs$.
For a real matrix $A$ with $n$ columns, write $A_s=A N_s$
and $C=A^{\mathsf T}A$. We take at least $n$ rows, appending
zero rows if necessary. Write $\|\cdot\|_{\rm F}$ for the
Frobenius norm. Set
$$
 \begin{split}
    \Gamma_s&=N_s^{\mathsf T} C N_s,\qquad
    \phi(\Gamma)=\operatorname{tr}(I+\Gamma-2\sqrt\Gamma),\\
    F(C,s)&=4r_s+8h_s-\phi(\Gamma_s),\qquad
    V=\max_{C\succeq0}\min_s F(C,s).                             \tag{226}
 \end{split}
$$
Here $\phi(\Gamma_s)=\min_{U^{\mathsf T}U=I}\|A_s-U\|_{\rm F}^2$.
Indeed the largest $\operatorname{tr}(U^{\mathsf T}A_s)$ is
the sum of the singular values of $A_s$, by a singular value
decomposition. This holds even for dependent or zero columns.

**Theorem 60.** There are an optimal $C=A^{\mathsf T}A$
and a probability law $\mu$ on words with the following
properties. All expectations use the same law. Throughout
its support $F(C,s)=V$ and $\Gamma_s$ is positive definite.
We have
$$
 \begin{aligned}
    4R+3e&\le V\le4R+8e,\\
    \mathbb E\big[h_s+|r_s-R|+\phi(\Gamma_s)\big]&=O(e),
                                                                    \tag{227}\\
    L&=\mathbb E\,N_s(I-\Gamma_s^{-1/2})N_s^{\mathsf T}
                        \succeq0,\qquad A L=0.                    \tag{228}
 \end{aligned}
$$
For **every** word $w$, including words chosen using $A,\mu$,
$$
 \begin{split}
  8h_w={}&3\,\mathbb E(r_s-r_{ws})+\|A M_w L^{1/2}\|_{\rm F}^2
                          +\mathbb E(F(C,ws)-V)\\
          &+\mathbb E\min_{U^{\mathsf T}U=I}
               \big\|(A M_w N_s-U\Gamma_s^{1/2})
                                      \Gamma_s^{-1/4}\big\|_{\rm F}^2 .
                                                                    \tag{229}
 \end{split}
$$
All four terms are nonnegative. In the last term a single $U$
works on all linear combinations for the indicated $s,w$.
The old matrix $\Gamma_s$ supplies the scale, including on
its small eigenspaces. There is no inverse of the new matrix.

**Proof.** For a positive semidefinite $D$,
$$
      2\operatorname{tr}\sqrt D
         =\inf_{H\succ0}\operatorname{tr}(H+D H^{-1}).           \tag{230}
$$
The difference from the left side is
$\|H^{1/2}-D^{1/2}H^{-1/2}\|_{\rm F}^2$. For the equality
take $H=D^{1/2}+\varepsilon I$ and let $\varepsilon$ decrease
to zero. Hence $F$ is continuous and concave in $C$.
At positive definite $D$ the gradient of the left side is
$D^{-1/2}$, also by squeezing the two differences in (230)
with the optimizers before and after a perturbation.

Only shortest representatives need be considered in taking
the minimum. The empty word bounds every upper level of
the minimum by a bounded trace condition on $C$, since
$\phi(C)\ge(\sqrt{\operatorname{tr} C}-\sqrt n)^2$. Thus
an optimum exists. Take a compact trace cutoff strictly
above that required by the value at $C=0$, and take a
saddle with a law $\mu$ on the finitely many words.
For example apply finite matrix minimax on increasingly
fine nets of the compact matrix set, taking the barycentre
on the maximizing side by concavity, and pass to a limit.
The maximizing matrix is interior to the trace cutoff.
In the maximizing comparison against $\mu$ one may therefore
use the direction to **any** positive semidefinite matrix.
Each supported word is active.

Test with $C_0=\operatorname{diag}(\chi_Z)$. Its output
Gram matrix is diagonal with integer entries counting the
inputs of $Z$. Since $(\sqrt j-1)^2\le |j-1|$ for $j\ge0$,
$$
 \begin{split}
    \phi(N_s^{\mathsf T}C_0N_s)&\le R+r_s-2|Zs|
                                    \le r_s-R+2h_s,\\
    F(C_0,s)&\ge4R+3(r_s-R)+6h_s
                                    \ge4R+3e+3h_s.
 \end{split}
$$
The upper bound uses $s=u$. Taking expectations in both
versions of the lower bound and using $(R-r_s)_+\le h_s$
gives the estimates of $h_s$ and $|r_s-R|$. The active
identity gives the remaining estimate of (227).

If a supported $\Gamma_s$ had a zero eigenvalue, perturbing
$C$ by $\varepsilon I$ would increase its trace of the square
root by at least $\sqrt\varepsilon$, since
$N_s^{\mathsf T}N_s\succeq I$. These traces never decrease
at any other word, and the linear cost is $O(n\varepsilon)$.
This contradicts optimality for sufficiently small
$\varepsilon>0$. The matrix gradient of $\mathbb E F$ is
therefore $-L$. Increasing in every positive semidefinite
direction and testing both scalar variations of $C$ gives
$L\succeq0$ and $\operatorname{tr}(CL)=0$, hence $A L=0$.

Put $C'=M_w^{\mathsf T} C M_w$ and $D=N_s^{\mathsf T}C'N_s$.
The difference of $\phi(D)$ from its tangent at $\Gamma_s$ is
$$
 \begin{aligned}
     \operatorname{tr}(D\Gamma_s^{-1/2})
            +\operatorname{tr}\sqrt{\Gamma_s}-2\operatorname{tr}\sqrt D
       &=\min_{U^{\mathsf T}U=I}
          \big\|(A M_w N_s-U\Gamma_s^{1/2})
                                \Gamma_s^{-1/4}\big\|_{\rm F}^2 .
 \end{aligned}
$$
Expand the square and use the singular value comparison
after (226). The linear term in the expansion of
$\mathbb E\phi$ is $\operatorname{tr}(L(C'-C)) =\|A M_w L^{1/2}\|_{\rm F}^2$. Finally the columns of
$M_w N_s$ missing from $N_{ws}$ contribute exactly
$r_s-r_{ws}$ to $\phi(D)$. It follows that
$$
          F(C',s)=F(C,ws)+3(r_s-r_{ws})-8h_w.
$$
Subtract expectations from $V$ and use the expansion just
proved. This gives (229). $\square$

### 38.2. A subspace allowing a subcubic total length of insertions

On the cubic extraction take the fixed price $P/n^2$.
Fix any list $\mathcal L$ of words with repetitions allowed and
put $T=\sum_{w\in\mathcal L}h_w$. The list may be chosen **after**
$A,\mu,L$ are known. There is an active word $s$, of cost
$h_s=O(e)$ and rank $R+O(e)$, with the following property.
For each $0<\delta<1/2$ there is a linear space
$E\subseteq\mathbb R^{Qs}$ of codimension at most
$$
                         O(\delta^{-2}(e+T))                     \tag{231}
$$
such that for every $z\in E$,
$$
 \begin{split}
        \big|\|A N_s z\|-\|z\|\big|&\le\delta\|z\|,\\
        \sum_{w\in\mathcal L}
               \big|\|A M_w N_s z\|-\|A N_s z\|\big|^2
                       &\le\delta^2\|z\|^2.                     \tag{232}
 \end{split}
$$
Thus a list of total length $o(n^3)$ admits $\delta=o(1)$
with $\dim E=(\alpha+o(1))n$. All norms of vectors in this
section are Euclidean. One terminal word and one space work
for every member of the list. The loss of dimension in (231)
pays for the initial error $e$ only once.

Indeed write $U_w$ for a minimizing isometry in (229) at $s$
and $W_w=(A M_w N_s-U_w\Gamma_s^{1/2})\Gamma_s^{-1/4}$.
By (227) and (229) choose $s$ with
$$
 \begin{split}
     h_s+|r_s-R|+\phi(\Gamma_s)&=O(e),\\
                 \sum_{w\in\mathcal L}\|W_w\|_{\rm F}^2&=O(T).
 \end{split}
$$
Use Markov's inequality on the two sums, with zero expectations
giving zero automatically. Restrict first to eigenvectors of
$\Gamma_s^{1/2}$ with eigenvalues in $[1-\delta,1+\delta]$.
This costs at most $\delta^{-2}\phi(\Gamma_s)$ dimensions.
On this space the sum of squared Frobenius norms of the
restrictions of $W_w\Gamma_s^{1/4}$ is at most
$(1+\delta)\sum_w\|W_w\|_{\rm F}^2$. Intersect with the
spectral space where the sum of their squared norm forms is at
most $\delta^2 I$. This costs at most $O(T/\delta^2)$ dimensions.
On the resulting space use
$\|U_w\Gamma_s^{1/2}z\|=\|A N_s z\|$ and the reverse triangle
inequality. This proves (231)–(232).

For a coordinate version let $e_j$ now denote the coordinate
column at $j\in Qs$. For the same $s$,
$$
 \sum_{j\in Qs}\left[
       \|(\Gamma_s^{1/2}-I)e_j\|^2+
       \sum_{w\in\mathcal L}\|(A M_w N_s-U_w\Gamma_s^{1/2})e_j\|^2
              \right]\le O\big(e+(1+\sqrt e)T\big).              \tag{233}
$$
Indeed $\|\Gamma_s^{1/4}\|_{\rm op}^2\le1+\sqrt{\phi(\Gamma_s)}$.
In particular for a list of total length $O(n^2)$, all but
$o(n)$ of these **individual** fibres have the following
property. Their vector sums after each insertion differ from
corresponding members of an orthonormal system by $o(1)$,
uniformly over the list and those fibres. Use (233) and add
the initial error to the supremum over $w$ by the triangle
inequality. A list of $n$ words of length at most $n$ may
be chosen, for instance, to give a basis for a specified row
of nonzero mass as in (203).

### 38.3. A fixed space in the original $n$ coordinates

For any fixed $\eta>0$ there is also a space $D\subseteq\ker L$
of dimension at least $(\alpha-\eta)n$ for all sufficiently
large $n$, **before** choosing a word or list. With $\Pi_D$
its orthogonal projection, one has
$$
             \|\Pi_D M_w L^{1/2}\|_{\rm F}^2\le C_\eta h_w
                                      \qquad\text{for every }w.  \tag{234}
$$
To see this, choose $s$ by (227), with $r_s=R+O(e)$
and $\phi(\Gamma_s)=O(e)$. Remove the eigenspaces of
$\Gamma_s$ below $1/4$, losing $O(e)$ dimensions. Set to
zero the coordinates of fibres larger than $K$, losing at
most $n/K$ more. On the remaining space
$$
                  \|A N_s z\|\ge \|z\|/2
                        \ge \|N_s z\|/(2\sqrt K).
$$
Since $N_s$ is injective, $C$ has at least $r_s-O(e)-n/K$
eigenvalues at least $1/(4K)$. Use their spectral space
for $D$, taking $K>2/\eta$. Apply (228) and
$\Pi_D\preceq4K C$ to (229).

There is an exact limitation on this comparison. If $L=0$
it says nothing about the motion of $D$. In general the
positive eigenvalues of $L$ need not have a known uniform
lower bound. And (232) compares lengths of vectors, allowing
the isometries for two different insertions to be different.
A claim of small **vector displacement** would require a
further argument.


## 39. Two representations in fixed coordinates

There is a different way to decide which directions should be
compared. Give the two ends of a word different vector spaces.
For a pair which is forced to stay apart, use orthogonality at
one end or a nonpositive inner product at the other. The
resulting comparison is a **displacement** in a fixed tensor
space. We will make explicit both the cost of this choice and
the case in which that cost is zero.

Use $H_a$ from Section 34. Write $J_0=\mathbf1\mathbf1^{\mathsf T}$
and $\langle A,D\rangle=\operatorname{tr}(A^{\mathsf T}D)$.
Consider the following form of
[Schrijver's $\vartheta'$](https://ir.cwi.nl/pub/9904/9904D.pdf)
on $H_a$:
$$
 t(a)=\max\left\{\langle J_0,D\rangle:
      D\succeq0,\quad \operatorname{tr}D=1,\quad D_{ij}\ge0,\quad
      D_{ij}=0\ \ (0<\mu(i,j)\le a)\right\}.                     \tag{235}
$$
The semidefinite order and the entrywise conditions here are
separate. The parameter lies between $A_1(a)$ and $B(a)$.
For the lower bound take the outer product of the indicator
of an independent set, divided by its size. We give the
short verification of the other bound below.

**Theorem 61.** Take integer times $0\le a\le d$. Put
$T=t(a),\,m=t(d)$ and $E=m(1-m/T)$. There are vectors $v_i$
and $u_i$ indexed by the original states and fixed unit
vectors $e_1,e_2$ in their respective spaces with
$$
 \begin{gathered}
    \sum_i v_i=m e_1,\qquad x_i=\|v_i\|^2=v_i\cdot e_1,\qquad
    X_{ij}=v_i\cdot v_j\ge0,\qquad
                      X_{ij}=0\quad(0<\mu(i,j)\le d),\\
    \|u_i\|=1,\qquad u_i\cdot e_2=T^{-1/2},\qquad
    U_{ij}=u_i\cdot u_j\le0\quad(\mu(i,j)>a).
 \end{gathered}                                                  \tag{236}
$$
Set $z_i=u_i-e_2/\sqrt T$ and $K=U-J_0/T$.
For every $|w|\le d-a$,
$$
 \boxed{\quad
  \left\|\sum_i v_i\otimes z_{iw}\right\|^2+
       \sum_{i\ne j}X_{ij}(-U_{iw,jw})=E .
       \quad}                                                     \tag{237}
$$
Both terms are nonnegative, with nonnegative summands in
the second. Thus for **any** two words in this budget,
$$
 \|X^{1/2}(M_w-M_{w'})K^{1/2}\|_{\rm F}^2\le4E
                       \le4(t(a)-t(d)).                          \tag{238}
$$
There is no change of basis depending on either word.

### 39.1. The two optimizers

Let $D$ be an optimizer at $d$, which exists by compactness.
Take $X=mD$ and a Gram representation by the $v_i$. The sum
has norm $m$, so it defines $e_1$. Vary one $v_i$ by positive
scalar multiplication. The ratio of the squared norm of the
sum to the sum of squared norms is maximized at the original
vectors, since division by the trace gives a feasible matrix
in (235). Differentiating gives $v_i\cdot e_1=\|v_i\|^2$.
This includes zero vectors. Now $\sum x_i=m$ and on each
clique at $d$ the nonzero $v_i$ are mutually orthogonal.
Projection of $e_1$ onto their span gives $x(C)\le1$,
proving $t(d)\le B(d)$.

For clarity we derive the dual matrix at $a$. In the space
of real symmetric matrices let $\mathcal C$ consist of sums
$P+N$ with $P\succeq0$, $N_{ii}=0$, $N_{ij}\ge0$ on
$\mu(i,j)>a$ and unrestricted entries on the other off-diagonal
positions. This cone is closed. Indeed, for a convergent
sequence of such sums, the diagonals of the positive
semidefinite summands are bounded, hence their entries are
bounded. Pass to a convergent subsequence. We have
$T I-J_0\in\mathcal C$. Otherwise separation gives a
matrix $D'$ nonnegative against the cone but negative
against $T I-J_0$. Testing the two summands separately
shows $D'\succeq0$ with the zero and sign constraints in
(235) at $a$. Its trace is positive and normalizing contradicts
the definition of $T$. Use $T I-J_0=P+N$ and set
$U=(J_0+P)/T$. Its diagonal is one and its entries on
$\mu(i,j)>a$ are nonpositive. Take $z_i$ with Gram matrix
$P/T$ and adjoin the orthogonal coordinate $e_2/\sqrt T$.

### 39.2. Tensor product and conditioning on a state

If $i\ne j$ and $X_{ij}>0$, (1) gives
$\mu(iw,jw)>a$. Expanding the first square in (237) gives
$$
      \sum_{i,j}X_{ij}U_{iw,jw}-m^2/T .
$$
The diagonal contribution is $m$. This proves (237).
The first sum inside the norm represents the matrix
$V M_w Z_1^{\mathsf T}$, where $V,Z_1$ have columns
$v_i,z_i$. Thus the squared distance of two such tensors
is the left side of (238), by their Gram matrices. Apply
the triangle inequality. In particular the directions
which survive on both sides can be used for the whole
family of insertions, without a union bound.

There is a version in each row of $X$. For $x_i>0$ let
$y^{(i)}_j=X_{ij}/x_i$. It is nonnegative, has total
mass $m$, has entry one at $i$, and vanishes at every
other state mergeable with $i$ through $d$. At the end of
any allowed word its entry at $iw$ is still one and it
vanishes at every other state mergeable with $iw$ through $a$.
For all allowed words it satisfies
$$
 \begin{split}
      \left\|\sum_j y^{(i)}_j u_{jw}-
                         \frac{m}{\sqrt T}e_2\right\|^2
                    &\le E/x_i,\\
      \sum_{j\ne i}y^{(i)}_j |U_{iw,jw}|&\le E/x_i .             \tag{239}
 \end{split}
$$
For the first bound contract the tensor in (237) against
$v_i/x_i$. For the second keep the ordered pairs starting at
$i$. In particular a row with $x_i\ge m/n$ can be chosen
**before** prescribing the destination. When $d-a\ge n-1$,
strong connectivity makes every state available as that
destination. The row with total mass $m$ and its distinguished
unit are then transported together.


### 39.3. How many directions are tested?

Write $\Pi_X(\gamma)$ and $\Pi_K(\beta)$ for the projections
on eigenvalues at least $\gamma$ of $X$ and at least $\beta$
of $K$, respectively. For $\gamma,\beta>0$, (237) implies
$$
       \|\Pi_X(\gamma)M_w\Pi_K(\beta)\|_{\rm F}^2
                         \le E/(\gamma\beta).                     \tag{240}
$$
Indeed use eigenbases on the two sides of the matrix separately.
On the right we have an unconditional dimension estimate. For
any independent set $S$ in $H_a$, $r=|S|$, and $0<\beta<1$,
$$
 \dim\operatorname{ran}\Pi_K(\beta)
 \ \ge\,
 r-1-\min\left\{\frac{r}{2-\beta},
                        \frac{r(1-r/T)}{(1-\beta)^2}\right\}.    \tag{241}
$$
In fact write $U[S]=I-D_0$ for the principal submatrix.
Here $D_0$ is symmetric, nonnegative entrywise, with zero
diagonal. The largest eigenvalue of $D_0$ is at most one.
Its norm is also at most one, since taking entrywise absolute
values in any quadratic form bounds its absolute value from
above. Thus $0\preceq U[S]\preceq2I$. By its trace, at most
$r/(2-\beta)$ eigenvalues can be below $\beta$. Also
$$
   \operatorname{tr} D_0^2\le\mathbf1^{\mathsf T}D_0\mathbf1
                       \le r-r^2/T
$$
using $U[S]\succeq J_0[S]/T$. Each eigenvalue of $U[S]$
below $\beta$ costs at least $(1-\beta)^2$ here. Subtracting
a rank-one matrix loses at most one more dimension. Extend
the resulting space by zeros outside $S$ and apply the
variational principle. This proves (241).

On the left a universally available direction is $x$ itself,
since $X\succeq xx^{\mathsf T}$ by projection on $e_1$.
For $d-a\ge n-1$, equality $t(a)=t(d)>1$ is impossible in a
strongly connected synchronizing action. In fact (237) would
give $x^{\mathsf T}M_w K^{1/2}=0$ for all $|w|\le n-1$,
taking $x$ as a column. These rows before $K^{1/2}$ span the
whole row space by the argument for (203), while $K$ has
strictly positive diagonal. Quantitatively, for a list of
words $w_j$ through $d-a$,
$$
     \sum_j\|\Pi_K(\beta)M_{w_j}^{\mathsf T}x\|^2
                              \le (\#\text{list})\, E/\beta .    \tag{242}
$$
The comparison is with a fixed space even when the list is
chosen using both optimizers.

### 39.4. Time scales and a local consequence

Take any fixed $0<c_1<c_2$ inside the independence interval
of $Z$ in (2). For each integer $1\le L=o(n^2)$ one can
choose $c_1 n^2\le a\le c_2 n^2$ with $d=a+L$ and
$$
                        E\le t(a)-t(d)=O(L/n).                   \tag{243}
$$
Sum the differences over these $a$. They telescope to at
most $Ln$. If the two normalized endpoint values of $t$
have the same limit on a slightly larger interval, then
the sum is $o(Ln)$ and $O(L/n)$ improves to $o(L/n)$.
For example this holds throughout the interval of Theorem 53
if $\rho=k\alpha$, by $R\le t(a)\le B(a)$. In (241) one
can always take $S=Z$ here. Thus at fixed $\beta<1$ the
dimension on the right is linear, and in the example it
is at least $R-o(n)$.

There is also a consequence for individual neighbourhoods,
without estimating the spectrum of $X$. Let
$N_a[q]=\{r:\mu(q,r)\le a\}$. Whenever $p=iw$, $x_i>0$,
$|w|\le d-a$, and
$$
            w^{-1}N_a[q]\subseteq N_d[i],
$$
we have
$$
        \frac12\|u_p-u_q\|^2
           \le 1-m/T+\sqrt{E/x_i}.                               \tag{244}
$$
Indeed in the scalar product of the first sum of (239) with
$u_q$, every nonzero term other than the $i$-term is
nonpositive. The sum is at least $m/T-\sqrt{E/x_i}$.
In particular $N_a[q]\subseteq N_a[p]$ suffices by (1).
A chain of such comparisons controls the actual distances
between the test vectors, since they all use the same
coordinates. If $d-a\ge n-1$ we may use $x_i\ge m/n$
for every inclusion of the latter kind.

The bounds in (243) distinguish a limitation of this approach
from the one in Section 38. The time variation of $t$ enters
even though different insertions no longer have separate
orthogonal transformations. A linear lower bound for the
dimension in (241) does not supply a corresponding lower
bound on the number of large eigenvalues of $X$. For example
a maximum independent set attaining (235) supplies a
rank-one optimizer. The estimates do not rule out very small
projections of a spanning family in (242).


## 40. Giving the other states values at the same time

The last part of
[PR 43](https://github.com/dongxuelian2/cerny-direct-attack/blob/daa57fbc47fcd298e484ed195c115c6defb89084/drafts/pr-43.md#34-the-cost-of-resetting-a-random-subset)
uses the additional cost of synchronizing a random set when
another input is included. For the inputs from which the sample
is drawn, the changes in both directions are controlled. For
the other inputs a common bound on **decreases** is available.
A merger with an expensive input can instead cause an increase.
Here we prepare the starting image to pay for those increases.
We can prescribe which original labels should carry the charge,
even when several have the same position in that image.

Write $f(D)$ for the shortest length sending $D$ to at most
one state, divided by $n^2$, and $\ell(w)=|w|/n^2$. Use
$f(\varnothing)=0$. For any $D,I$ and word $w$,
$$
       0\le f(D\cup I)-f(D)\le |I|/2,\qquad
                    f(D)\le\ell(w)+f(Dw).                        \tag{245}
$$
For the upper bound in the first inequality reset $D$ and
merge pairs, using at most $\binom n2$ letters for each.
Assume $f(Q)\ge\tau n$ for fixed $\tau>0$.

### 40.1. The initial experiment

Use
[PR 43, Theorem 57](https://github.com/dongxuelian2/cerny-direct-attack/blob/daa57fbc47fcd298e484ed195c115c6defb89084/drafts/pr-43.md#341-a-choice-of-inclusion-probabilities).
We record the precise inputs needed. There is a random
$A\subseteq S\subseteq Q$ with independent inclusion probabilities
$p_i\in[c,1-c]$ on $S$, $|S|\ge cn$. For $i\in S$ and words $u$
put
$$
       m_I^u(A)= f((A\cup I)u)-f(Au),\qquad
       m_i^u=m_{\{i\}}^u,\qquad m_i=m_i^\varepsilon .
$$
For constants $\kappa,\theta>0$, with all constants in this
paragraph depending only on $\tau$, we have
$$
 \begin{split}
       \mathbb E f(Au)&\le\mathbb E f(A)-\kappa(|S|-|Su|),\\
       \mathbb E\, m_i\mathbf1_{\{j\in A\}}&\ge c^2\theta
                                     \quad(i,j\in S,\ i\ne j).  \tag{246}
 \end{split}
$$
The first inequality is part of (146) there. For the second,
write $g_i=\mathbb E m_i$, $K_{ij}=g_i+g_j-\mathbb E m_{\{i,j\}}^\varepsilon$.
Conditioning on $j\in A$ is equivalent to adjoining $j$,
so the left side is $p_j(g_i-K_{ij})$. By (147) there,
$g_i=\lambda+\theta(1-p_i)$ and $K_{ij}\le\lambda$
for distinct indices.

The estimates can also be obtained directly by maximizing
$\mathbb E f(A)-\lambda\sum_i x_i-\theta\sum_i p_i-\kappa|S|$
over $x\ge0$, with $p_i=1-\exp(-x_i)$ and $S$ its support.
Use small positive constants so that a fixed large constant
row has value at least $\tau n/2$ by (245). Upper
semicontinuity and the linear cost give a maximum.
Then $|S|\ge\tau n$ by (245), and $p_i\ge2\kappa$ on $S$
by comparison with deleting that coordinate. The image law
uses the parameters $x M_u$ since absence probabilities
multiply. This proves the first line of (246).
At positive coordinates differentiation of the expectation
once gives $g_i$, and twice gives $-K_{ij}$ with $K_{ii}=g_i$,
since increasing $x_i$ by $s$ independently adjoins $i$ with
probability $1-e^{-s}$. Stationarity gives the stated $g_i$
and $1-p_i\ge2\lambda$ by (245). The negative Hessian on
$S$ is $K-\theta\operatorname{diag}(1-p_i)\succeq0$ with
diagonal $\lambda$, giving the required bound on $K_{ij}$.

### 40.2. One choice of prefix for a law of extra requests

Let $(A,I)$ have **any** joint law with the indicated first
marginal and $I\subseteq Q$. Set $M=\mathbb E|I|$. For a word
$d$, a path $w=w_1\cdots w_b$ and its prefixes $v_j$ through
the indicated pieces, write $v_0=\varepsilon$ and
$$
           \Delta_j m_D=m_D^{dv_j}(A)-m_D^{dv_{j-1}}(A).
$$

We can include a second, independent specification. Let $\omega$
be any probability law on pairs in $Q^2$ and $\xi\ge0$. For
an original pair write $b_{pq}^u=\mu(pu,qu)/n^2$ and take
$\Delta_j b_{pq}=b_{pq}^{dv_j}-b_{pq}^{dv_{j-1}}$.

**Theorem 62.** For any $C>0$ there is a single $d$ with
$\ell(d)\le (M+\xi)/(4C)$ such that for **all** paths and all their
subdivisions, including into letters,
$$
 \begin{split}
    \mathbb E\sum_{j=1}^b
       \left(\max_{D\subseteq Q}[-\Delta_j m_D]_+
                          +[\Delta_j m_I]_+\right)
                                  &\le (2C+2+\xi)\ell(w),\\
    \mathbb E\sum_{j=1}^b|\Delta_j m_i|
                                  &\le (1+1/c)(2C+2+\xi)\ell(w)
                                               \quad(i\in S),\\
    \xi\,\mathbb E_\omega\sum_{j=1}^b|\Delta_j b_{pq}|
                                  &\le (2C+2+2\xi)\ell(w).
 \end{split}                                                     \tag{247}
$$
In particular the first bound controls the expected total
variation for the random extra set itself. The maximum there
permits all choices of the set at each cut in the decreasing
direction. The increasing direction retains the original
law of requests, which can depend on the sample.

**Proof.** Choose $d$ maximizing
$$
   \frac12\mathbb E\,[ f(A d)+ f((A\cup I)d)]
                +\frac{\xi}2\mathbb E_\omega b_{pq}^d-C\ell(d).
$$
At the empty word the value is at least $\mathbb E f(A)$.
By (245) and (246) the uncharged term is at most
$\mathbb E f(A)+(M+\xi)/4$. This gives existence and the length bound.

For an initial set $B$ let
$$
   D_j(B)=\ell(w_j)+f(Bd v_j)-f(Bd v_{j-1})\ge0 .
$$
Using $dw$ in the maximizing comparison gives
$$
      \mathbb E\sum_j[D_j(A)+D_j(A\cup I)]
         +\xi\,\mathbb E_\omega\sum_j D_j(\{p,q\})
                                    \le (2C+2+\xi)\ell(w).        \tag{248}
$$
Since $\Delta_j m_D=D_j(A\cup D)-D_j(A)$, the left side
of the first inequality in (247) is at most the left side
of (248). For $i\in S$, the law of $A\cup\{i\}$ is the law
of $A$ conditioned on an event of probability at least $c$.
Apply this to the nonnegative sum of the $D_j(A)$ to get
the second inequality. Use $f(\{p,q\}u)=b_{pq}^u$ and
$|\Delta_j b_{pq}|\le D_j(\{p,q\})+\ell(w_j)$ for the last.
$\square$


### 40.3. Comparing positions throughout a path

Here is a consequence involving only states and word actions.
Fix **any** probability rows $r,\rho$ on $Q$ and any fixed
$\epsilon>0$. There are $d$ of length at most $\epsilon n^2$,
a set $T=S d$ with $|T|=|S|\ge cn$, and a partial map
$$
                            \sigma:Qd\rightharpoonup T
$$
equal to the identity on $T$. There are constants $\eta>0$
and $C_1<\infty$, depending only on $\tau,\epsilon$, with
these properties.

* If $\sigma(y)$ is defined, the only member of $T$ with which
  $y$ can merge through $\eta n^2$ is $\sigma(y)$, if any.
* For **every** path $w$ of length at most $\eta n^2$, except
  for original labels $q$ of total $r$-mass at most
  $C_1 |w|/n^2$, the following hold simultaneously. If
  $qdv\in Tv$ at any prefix $v$ of $w$, then $\sigma(qd)$
  is defined and $qdv=\sigma(qd)v$. In particular a label
  originally capable of a short merger with two different
  members of $T$ cannot enter $Tv$ anywhere on this path
  outside the exception.
* We may also require, for these same labels and every such
  prefix,
  $$
   \sum_{p\in Q}\rho_p
       \big|\mu(qdv,pdv)-\mu(qd,pd)\big|
                           \le \gamma n^2,                       \tag{249}
  $$
  for any prescribed fixed $\gamma>0$ on allowing $C_1$ to
  depend on $\gamma$ as well. This compares the same original
  labels at the two cuts. In particular it allows many labels
  to represent one physical state.

For uniform $r$, a path of length $O(n)$ thus encounters
only $O(1)$ original labels violating the assignment. The
assignment precedes the path. The exception is charged
once for the entire path, even if the first contacts occur
at distinct cuts. The word $d$ is allowed to depend on the
two probability rows.

**Proof.** Take $I$ a single point with distribution $r$,
independently of $A$, and $\omega=r\otimes\rho$, $\xi=1$.
Use $C$ a sufficiently large constant. Put
$g=c^2\theta/8$ and $L=2C+3$. Choose $C$ so
$$
       1/(2C)<\min\{\epsilon,\kappa,g/(1+1/c)\}.
$$
By (245)–(246), $d$ is injective on $S$. Moreover
$\mathbb E|m_i^d-m_i|\le (1+1/c)\ell(d)<g$ for each $i\in S$.
Indeed the two nonnegative errors on $A$ and $A\cup\{i\}$
starting at the empty word have these bounds in sum by
(246) and conditioning. For $y\in Qd$ define the function
of the original sample
$$
     F_y^v=f((A d\cup\{y\})v)-f(A d v),\qquad F_y=F_y^\varepsilon.
$$
We have $F_{id}=m_i^d$ and, for distinct $i,j\in S$,
$$
       \mathbb E F_{id}\mathbf1_{\{j\in A\}}\ge7g,\qquad
                    F_{jd}\mathbf1_{\{j\in A\}}=0.               \tag{250}
$$
Consequently at most one $id\in T$ has
$\mathbb E|F_y-F_{id}|<2g$. Set $\sigma(y)=id$ in this
case and leave it undefined otherwise.

Choose $\eta>0$ so small that $(1+1/c)L\eta<g/2$ and
$\ell(d)+\eta<\kappa$, using the upper bound for $\ell(d)$.
Suppose $\sigma(y)=id$ and $yv=jdv$ for a word through
$\eta n^2$ with $j\ne i$ in $S$. On $j\in A$ the new
function $F_y^v$ is zero. By (250) this costs an expected
decrease of at least $5g$ on that event. The first bound
of (247), using a preimage of $y$ under $d$, bounds the
expected positive part of the decrease by $L\eta$.
This is impossible.

For a given path use letter cuts and discard all $q$ with
$$
     \mathbb E\sum_j |F_{qd}^{v_j}-F_{qd}^{v_{j-1}}|\ge g .
$$
By (247) their $r$-mass is at most $L\ell(w)/g$.
For a surviving $q$ and any prefix with $qdv=idv$, we have
$F_{qd}^v=F_{id}^v$. Apply the second bound of (247) at
$i$ to obtain $\mathbb E|F_{qd}-F_{id}|<g+g/2$. This gives
the asserted assignment. Finally apply the last bound of
(247) and discard original first coordinates for which
the $\rho$-average total variation of $b_{qp}$ exceeds
$\gamma$. Their mass is at most $(L+1)\ell(w)/\gamma$.
This proves all the claims. $\square$

In this argument the state functions can be used in place
of the partial map. For example, form the vectors
$$
      \left(F_{qd}^v,\ (b_{qp}^{dv})_{p\in Q}\right)
          \in L^1(\mathcal L(A))\oplus_1 L^1(\rho).
$$
The $r$-mean sum of the norms of **successive differences**
along an arbitrary path is at most $(2L+1)\ell(w)$.
When two trajectories meet, their vectors agree from then on.
This also controls meetings between trajectories neither of
which came from $S$. No lower separation of the initial
vectors for all such pairs is asserted.


### 40.4. A whole family of requests for the cost of one

The price in (247) can be independent of the number of
coordinates used even in the increasing direction, when
we specify how the coordinates will be read. This lets
the point that gives the value change at every cut.

For each possible sample $A$ prescribe a nondecreasing
function $\phi_A:2^Q\to\{0,1\}$ with $\phi_A(\varnothing)=0$,
$\phi_A(Q)=1$. No bound on the number of minimal true sets
is needed. Its extension to real vectors is
$$
 \mathcal L_A(z)=\max_{D:\,\phi_A(D)=1}\ \min_{q\in D} z_q .
$$
For example the test that at least $k$ coordinates pass
a threshold reads the $k$-th largest entry. For $v$ put
$L^v(A)=\mathcal L_A((m_q^v(A))_{q\in Q})$.

**Proposition 63.** For every fixed $\epsilon>0$ there is
$d$ with $\ell(d)\le\epsilon$ and $|S d|=|S|$, and a constant
$C_2$ depending only on $\epsilon,\tau$, such that
$$
     \mathbb E\sum_j|L^{dv_j}(A)-L^{dv_{j-1}}(A)|
                              \le C_2\ell(w)                     \tag{251}
$$
for every path as in (247). Furthermore write
$$
     H_D(z)=\{q\in Q:qz\in Dz\},\qquad
     P_\delta(A)=\{i\in S:m_i^d(A)\ge\delta\}.
$$
For every two paths $w,u$ and every $\delta>0$,
$$
 \Pr\left\{\begin{array}{l}
     \phi_A(H_{P_\delta(A)}(dw))=1,\\
     \phi_A(Q\setminus H_A(du))=0
     \end{array}\right\}
       \le C_2\,\frac{\ell(w)+\ell(u)}{\delta}.                   \tag{252}
$$
Thus the first test can accept using many different members
of the expensive set at once. In the second test every way
of making the predicate true has to use some label meeting
the sample. There is no requirement that the meetings in
the two tests use the same path.

**Proof.** In the comparison for (248) replace
$f((A\cup I)d)$ by
$$
         G^d(A)=\mathcal L_A\big((f((A\cup\{q\})d))_{q\in Q}\big).
$$
The same proof works with $\xi=0$ and $M=1$.
Indeed $\mathcal L_A$ is monotone and adding a constant to
all entries adds it to the result. Thus $G^d-f(A d)=L^d$
lies in $[0,1/2]$ and
$\ell(w_j)+G^{dv_j}-G^{dv_{j-1}}\ge0$. Use $C$ large enough
that $1/(4C)<\min\{\epsilon,\kappa\}$. We obtain (251) with
constant $2C+2$ and the same bound for the expected sum of
the $D_j(A)$.

On the event in (252), $L^{du}=0$. In fact every true
set contains a point with zero extra cost there. At the
other end,
$$
    L^{dw}\ge \delta-\big(\ell(w)+f(A d w)-f(A d)\big).
$$
Indeed a point meeting a member of $P_\delta(A)$ has the
same final extra cost, and the parenthesis bounds all
decreases simultaneously. Use
$L^{dw}-L^{du}\le |L^{dw}-L^d|+|L^{du}-L^d|$ and take
expectations, using (251) separately on the two paths.
Increasing $C_2$ proves (252). $\square$

The proof also works for a different monotone real function
at every sample, provided it fixes the zero vector and
commutes with adding constants. In particular one may compose
maxima, minima and weighted means. The function has to be
specified before the prefix is chosen. Pointwise selection
of a coordinate after both the prefix and the future path
are known does not follow from (251).

## 41. Counting representatives before and after a common prepend

Here is a way to use the integer in Section 5 on another
image. The two lower bounds on a trace need not be applied
separately. If many different disjoint traces are available,
we can spend the avoidance budget on a *different* one at
each step. The losses accumulate in the terminal partition.

Work on the extraction of Theorem 8. Fix a sequence of words
$q$ of length $o(n^2)$, pass to $|Qq|/n\to\rho$, and write
$X=Qq$. For $D\subseteq X$ put
$$
    a_q(D)=\min\{|v|:Qvq\cap D=\varnothing\},
$$
with infinite minimum allowed. Call $D$ required at $H$ on
this image if $a_q(D)>H$. Take limits of the maximum numbers
of disjoint $i$-sets required at $\lfloor\gamma n^2\rfloor$
on $X$, divided by $n$, for all fixed $i\ge1$ and positive
rational $\gamma$. Define $d$ as the first $i$ for which
one of these limits is positive. This definition discounts
even a large family if all its members meet the same small
set of exceptional points.

The integer exists. The traces of the $R$ fibres of $u$ on
$X$ are disjoint and required at $\lfloor n^2/(2P)\rfloor$
by (2), with $P=bn^2$. At least half have size at most
$2n/R$. Taking a smaller positive rational coefficient
if necessary gives the assertion by a finite pigeonhole
argument.

**Theorem 64.** Every such extraction satisfies
$$
                  \rho\ \ge\ (m+d-1)\alpha.                     \tag{253}
$$
In particular, through any fixed linear length,
$$
                  |Qq|\ \ge\ (m+2)R-o(n).                       \tag{254}
$$
If $n+|q|=o(I)$ for $I$ in (22), one has $d\ge2$.
If $d=1$, the image has a linear number of vertices
isolated through a common positive quadratic time.

More precisely, fix $K=\lfloor\rho/\alpha\rfloor$.
For **every** $y$ with $\xi_y=o(1)$ we can successively
choose different fibres $F_i$ of $y$ and words
$t_0=\varepsilon,\ t_i=v_i q t_{i-1}$, with a number of
steps tending to infinity, total length $o(n^2)$ and
$$
      |Q t_j\cap F_i|\le K-d+1\qquad(i\le j).                   \tag{255}
$$
At step $i$, for a linear supply of choices of $F_i$, we
can prescribe **any** $d-1$ members of
$X\cap t_{i-1}^{-1}F_i$ to be omitted from $Qv_iq$.

**Proof.** There are $H_n=o(n^2)$ and $B_n\subseteq X$
of size $o(n)$ such that every nonempty set of at most
$d-1$ points outside $B_n$ can be missed on $X$ with
cost at most $H_n$. For each fixed rational coefficient
use the union of a maximal disjoint family of required
sets of sizes from 1 to $d-1$. It has size $o(n)$ by
the definition of $d$. Let the coefficient decrease to
zero sufficiently slowly. Use the empty set and zero
cost if $d=1$.

Choose $l_n\to\infty$ with $l_n=o(n)$ and
$l_n(H_n+|q|)=o(n^2)$. At every step, writing $t=t_{i-1}$,
the sets
$$
                   D_F=X\cap t^{-1}F
$$
over the fibres of $y$ partition $X$ into $r_y$ nonempty
parts. Indeed $r_y-r_{qty}\le\xi_y+h_{qt}<1$. Moreover
$r_y/n\to\alpha$ by the price comparison used in Section 6.
At least $r_y-|X|/(K+1)=\Omega(n)$ parts have size at most
$K$. Discard the parts meeting $B_n$ and the previously
used indices, still leaving a linear supply. Each remaining
part has size at least $d$, since missing it would eliminate
an output at total excess less than one. Miss the prescribed
$d-1$ elements by a word $v_i$ of length at most $H_n$.
Its image under $q t$ has at most $K-d+1$ points in $F_i$.
All later images are contained in this image. This proves
(255), and (18) applied at the final step gives
$$
          m l_n-D_0\le (K-d+1)l_n .
$$
Thus $m+d-1\le K$, proving (253).

A required singleton gives a required fibre of $q$.
By the separation implication in the proof of Theorem 9,
all such points at one fixed coefficient are isolated at
a common positive quadratic time. For the particular
threshold in (22) one can also argue directly. If
$|q|+|v|+n=o(n^2)$, where $v$ is the protected word used
in (24), any merge through $\kappa n^2$ with a different
point of $X$ permits deletion of the singleton by a
prepend of length at most $|v|+n$. Route the protected
output to a preimage under $q$ of the other point and
use (9). This excludes even one required singleton at
a fixed positive coefficient when $n+|q|=o(I)$.

Finally suppose $|q|=O(n)$. Then $n=o(I)$ and no
singleton is required at any fixed positive coefficient
eventually. If $d=2$, choose a linear number of disjoint
required pairs at one coefficient. Every member of all
these pairs belongs to $Qrq$ for every $|r|\le T$, where
$n\ll T\ll I$. Otherwise the other member is a required
singleton on $Qrq$ at half the coefficient, already
excluded. Apply
[PR 42, Section 25](pr-42.md#25-a-pair-and-a-set-of-persistent-points-on-different-images)
with all three words there equal to $q$. Condition (67)
holds, and (68) contradicts the requiredness of a pair.
Hence $d\ge3$. Taking a subsequence witnessing any failure
of uniformity proves (254). $\square$

### 41.1. What happens at the integer boundary

Suppose $K=m+d-1$. In the construction we may begin with
the witnesses $s,y$ of Theorem 9, putting $t_0=s$, and
exclude their $o(n)$ marked indices from the choices.
Then every available $D_F$ of size at most $K$ outside
$B_n$ has **exactly** $K$ points and $t$ is injective on
each of its $m$-subsets. Moreover each such $m$-subset
can be made the exact set of survivors in $D_F$ under
a single prepend to $q$. Its $m$ different images in
$F$ persist under all subsequent prepends through a
fixed positive quadratic length, including the later
steps of the construction.

Indeed every unmarked trace has size at least $m$ even
after prepending to $s$ through $\zeta/(2b)$ by Theorem 9.
Deleting any $d-1$ points leaves at most $m$ origins, so
all inequalities must be equalities. After this choice
the trace can only shrink and has the same lower bound.
Allow, for instance, another $\zeta/(4b)$ letters after
all the steps. The number of different prescriptions is
unrestricted at each step, but the available fibres at
the next step can depend on the preceding choices.

Consequently if the minimum limiting density at linear
length is strictly below $4\alpha$, then $m=1$, $d_*=1$
and on a linear image attaining a density below $4\alpha$
we have $d=3$. At this boundary the three choices of an
origin can give the same point of the terminal trace.
No injectivity on a two-element set follows when $m=1$.

## 42. How long does it take to concentrate a unit of mass?

There is a way to use the cost of a **single** terminal word
in the mass argument. In particular a late test of a set
need not be charged to the word concentrating its mass.

Use a cubic extraction as in (2), $b=P/n^2$ with $P$ sufficiently
large and fixed, $R/n\to\alpha>0$, $e=o(n)$. Fix
$0<\eta<\alpha$. Put $\rho=(1+e)/n$ for this section.
There are a row $x\ge0$ of mass $R$, a word $y$ and a family
$\mathcal D$ of at least $(\alpha-\eta)n$ fibres of **this
same word** such that
$$
 \begin{split}
       |r_y-R|+h_y&\le C(1+e),\qquad |F|\le C,\\
       |xM_w\mathbf1_F-1|&\le C(\rho+h_w)
                   \qquad(F\in\mathcal D,\ \text{all }w).
 \end{split}                                                     \tag{256}
$$
Constants may depend on the extraction, $P$ and $\eta$.

Indeed stop the proof of
[PR 43, Section 3.3](https://github.com/dongxuelian2/cerny-direct-attack/blob/daa57fbc47fcd298e484ed195c115c6defb89084/drafts/pr-43.md#33-keeping-the-same-coordinates-at-all-lengths)
before combining different partitions. Equations (6) and (12)
there give an active law with
$\mathbb E(|r_y-R|+h_y)=O(1+e)$ and expected number of discarded
fibres at most $\eta n/8$, on taking its three cutoffs sufficiently
large. The estimate following (12) there gives the last inequality
in (256) for each retained occurrence. By Markov's inequality
choose a realization with the cost bounded by four times its
mean and at most $\eta n/2$ discards. This proves (256). Only
the individual bounds are asserted for this one partition.

**Theorem 65.** Put $\epsilon=\alpha/8$. There is $c>0$ such that
if $v$ is a word and $p\in Qv$ satisfies
$$
               (xM_{rv})_p\ge1-\epsilon\qquad(|r|\le n),
$$
then
$$
                    n+|v|\ \ge\ c\,\frac{n^2}{1+e}.             \tag{257}
$$
This holds uniformly in $v,p$. In particular let $F\in\mathcal D$
and $|q|+|t|\le c_0n^2$ for a sufficiently small fixed $c_0>0$.
Every word $f$ collapsing $U=Qq\cap t^{-1}F$ satisfies
$$
                    n+|q|+|f|\ \ge\ c\,\frac{n^2}{1+e}.         \tag{258}
$$
Here $|t|$ is absent on the left.

**Proof.** Choose $B=\lfloor\gamma n^2\rfloor$ for a fixed
$\gamma>0$ so small that $bB<1$ and all the readings in
(256) through $4B$ are within $\epsilon$ of one. All atoms
after at most $3B$ letters have mass at most $1+\epsilon$,
by appending a route into any member of $\mathcal D$.
Put $l=n+|v|$. We may take $l\le B/8$, the other case following
by decreasing $c$.

For every $j\in Qv\setminus\{p\}$ and $|a|\le B$ we have
$$
          pa\ne ja,\qquad \{pa,ja\}\not\subseteq F
                                  \quad(F\in\mathcal D).         \tag{259}
$$
Route a largest atom of $x$, of mass at least $\alpha/2$,
to a preimage of $j$ under $v$ in at most $n$ letters.
After $v$ the mass at $p$ is still at least $1-\epsilon$.
Either violation would contradict one of the upper bounds
since $\alpha/2>2\epsilon$.

Take $h=\lfloor B/(4l)\rfloor$. Starting at $S=Z$, perform
$h$ insertions. At each stage the current set is independent
through the unspent part of $B$. There is $|r|\le n$ with
$p\notin Srv$. In fact each of the tests $r^{-1}v^{-1}\{p\}$
has at most one hit on $S$ by independence, and they cannot
all have one by the [incidence lemma](../research/lem-incidence.md).
The set $v^{-1}\{p\}$ is proper by (2). Replace $S$ by
$Srv\cup\{p\}$. The first assertion of (259) maintains
independence. The second maintains the following stronger
property for the added points only. After any continuation
within the remaining budget, no fibre of $\mathcal D$ hit
by an added point is hit by any other point of the current
set. This follows for a pair by looking at the later insertion.
At the end we have
$$
                   S=Za\ \dot\cup\ W,\quad |a|\le B/4,\quad
                   |W|=h .
$$

Take $T=\lfloor B/(4n)\rfloor$, $d_T=1-(1-1/n)^T$.
By [suffix domination](../research/lem-suffix-domination.md)
there are random words $g,s$ of lengths at most $B/4$ with
$$
     \mathbb E\,\mathbf1_W^{\mathsf T}M_g
        \ \ge\ \frac{h d_T}{R}\,
                  \mathbb E\,\mathbf1_Z^{\mathsf T}M_s .
$$
Test the union of $\mathcal D$. For every such $s$, $Zs$
misses at most $r_y-|Zsy|\le r_y-R+h_y+1=O(1+e)$ fibres
of $y$, by (2). Thus some $g$ places $\Omega(h)$ members
of $W$ in the union. They occupy different fibres, all
missed by $Zag$. Applying the same bound to $ag$ gives
$h=O(1+e)$. This is (257). For (258) take $c_0=\gamma$.
The trace is nonempty and for every $|r|\le n$ all the
mass read by $F$ after $rqt$ comes from $U$ at the cut
after $rq$. Thus $v=qf$ and the common image $p$ satisfy
the hypothesis of (257). $\square$

The counting step is the enlargement of
[PR 41, Part 1](pr-41.md#1-a-finite-bound-on-occupied-fibres).
The change is that (259) holds across an entire partition
apart from the discarded fibres. There is no requirement
that any two points in one of the retained fibres merge
quickly.

### 42.1. Realizing the unit in the case of triples

Suppose a linear word $d$ satisfies $|Qd|\le(4\alpha-\delta)n$
for some fixed $\delta>0$. This includes $d$ empty when
$\alpha>1/4$. Use $\eta<\delta/8$ in (256). After a further
extraction there is $\xi>0$ such that
$$
                 e=O(n^{1-\xi}),\qquad
                 n^{1+\xi}=O(n^2/(1+e)).                         \tag{260}
$$
Indeed [PR 42, Section 31](pr-42.md#31-changing-the-price-on-the-last-power-interval)
gives $2A_*\le4\alpha-\delta$ by using any fixed power
strictly between one and two. As $A_*/\alpha$ is a positive
integer, $A_*=\alpha$, and (88) there applies.

**Corollary 66.** There are $\Omega(n)$ disjoint triples
$U=Qd\cap F$ with $F\in\mathcal D$, such that for **each**
triple and **each** $p\in U$ there is a word $r$ with
$$
      Qrd\cap U=\{p\},\qquad
      c'\,\frac{n^2}{1+e}\le |r|\le o(n^2).                      \tag{261}
$$
The upper bound can be taken common to the family, and the
lower bound holds for every such $r$. Every one of these
$rd,p$ satisfies
$$
             (xM_{srd})_p\ge1-\epsilon\qquad(|s|\le c_1 n^2)
                                                                  \tag{262}
$$
with a common $c_1>0$. Consequently **any** destination can
be given mass at least $1-\epsilon$ under all these prepends,
by one word of subquadratic length. Moreover any $f$ mapping
one of the triples to a singleton has length
$\Omega(n^2/(1+e))$.

**Proof.** By (256) the hypothesis of
[PR 43, Theorem 21](https://github.com/dongxuelian2/cerny-direct-attack/blob/daa57fbc47fcd298e484ed195c115c6defb89084/drafts/pr-43.md#17-excluding-two-covering-sets-by-a-mass-bound)
holds for any sequence of choices of $F$. Thus all traces
have size at least three. At least $4|\mathcal D|-|Qd|$
have size three, by disjointness. Apply the argument for
(254) to $Qd$. It gives an exceptional set of $o(n)$
points outside which **every** two points can be missed
by a prepend of length at most a common $o(n^2)$.
Drop triples meeting the exceptional set. Omit the two
points different from $p$. By (256) the third must remain
and the entire reading after $srd$ comes from this point.
This gives (262) for sufficiently small $c_1$. Apply (257)
and (260) for the lower bound, absorbing $n+|d|=O(n)$.
For the last claim apply (258) with $t$ empty. $\square$

In particular this case entails $e\to\infty$. The cost in
(257) cannot simply be replaced by a fixed positive multiple
of $n^2$ without excluding the case itself. Notice the use
of *disjoint* triples for obtaining (262). No point of
large mass was assumed in choosing the common partition.

## 43. Two representatives and the transport of their readings

Suppose we are in the case of Corollary 66. A short word
may put a large mass on two points together. We show that
while this happens far below the time in (257), both points
have **unique origins** through a long interval of future
words. In particular a relation between their readings is
transported in both directions, even though the forward maps
can be very far from permutations.

Decrease a constant $\lambda>0$ so that
$$
             J=\lfloor\lambda n^2/(1+e)\rfloor
$$
satisfies $10J<c n^2/(1+e)$ in (257). Thus $n\ll J\ll n^2$.
Fix a small constant $\beta>0$, put $L=\lfloor\beta n^2\rfloor$,
and take it so small that (262) holds through $4L$ and (256)
has error at most $\epsilon=\alpha/8$ through $8L$. An
observation will mean any $t^{-1}F$, $F\in\mathcal D$,
$|t|\le L$. Repetitions cause no problem.

**Theorem 67.** Suppose $a,b\in Qq$ satisfy
$$
       xM_{rq}\mathbf1_{\{a,b\}}\ge1-\epsilon\qquad(|r|\le3L),
       \qquad k=n+|q|,\qquad k\log n=o(J).                      \tag{263}
$$
For example the two points can be the trace of an observation.
Then $a\ne b$, and both are present in $Qrq$ for every
$|r|\le 2J$. Furthermore for $p=a,b$,
$$
      pf\notin (Qq\setminus\{p\})f\qquad (|f|\le 2J).            \tag{264}
$$
For every $r$ of **arbitrary** length and every such $f$,
$$
                 (xM_{rqf})_{pf}=(xM_{rq})_p .                   \tag{265}
$$
The equality is exact. In particular, from (263), the sum on
the transported pair still has the indicated lower bound.
If the initial pair is an observation trace it also retains
its upper bound of $1+\epsilon$ for $|r|\le3L$.

Here is a further conclusion. Let $z$ be any word with
$(k+|z|)\log n=o(J)$ and write
$$
        W_z=\bigcap_{|r|\le J} Qrz .
$$
There is no observation containing two distinct members of
$W_z$ and a third point of $Qz$. Also every member of $W_z$
has property (264) with $z$ in place of $q$.

**Proof.** The first assertions about distinctness and
presence follow from (257). If one member were absent after
$r q$, the other would have mass at least $1-\epsilon$
after $s r q$ for all $|s|\le n$, by (263) and nesting.
The same applies to a repeated member with $r$ empty.
Conversely, on every $Qu$ with $|u|\le4J$, every point
has a different point with which it belongs to an observation
of the form $t^{-1}F$ with $|t|\le n$. Just route the point
to a member of $\mathcal D$ and use (258) with empty
collapsing word.

We give the details of the conflict argument because using
ordinary compulsory points in place of (263) would not
justify its edges. For a suffix $u$ and integer
$L/4-1\le j\le L/2$ use a graph on $Qu$. A history $s$ ends
in $u$ and satisfies $|s|+j\le L$. It holds $i$ if
$(xM_{rs})_i\ge1-\epsilon$ for every $|r|\le L$.
Two points are joined if every history holding either one
misses the other in its full image, in both orders.
Only suffixes of length $o(n^2)$ will be needed.
There are no loops by (262) and a route to a preimage
under $u$. Edges pull back along appending $g$ from suffix
$ug$ at time $j$ to suffix $u$ at time $j+|g|$:
the image of a held point is held and the image of a point
present is present.

Any two distinct vertices lying in a common $t^{-1}F$,
$F\in\mathcal D$, $|t|\le 2L$, are joined. To see this,
if a history holds one and contains the other, prepend
a route of at most $n$ letters taking a largest atom of
$x$ to a preimage of the other. The reading on $F$ after
also appending $t$ is at least $1-\epsilon+\alpha/2$,
impossible by (256). The same argument works for a common
image followed by a route into $F$.

When $u$ contains an occurrence of $q$, the final positions
$i,i'$ of the pair at that occurrence have disjoint,
completely joined open neighbourhoods, provided both are
vertices. Indeed (263) gives the lower bound on their
union for every history and all its prepends through $L$.
Holding a neighbour of $i$ excludes $i$, also after all
these prepends by nesting. Hence the same history holds
$i'$ and misses every neighbour of $i'$. Interchange the
roles. If the two final positions coincide, the common
vertex is held by $u$ itself, so has no neighbours.

### 43.1. A forbidden configuration

We claim there is no word $d$ with $(|d|+k)\log n=o(J)$
and three distinct points $X,Y,Z'$ of $Qd$ such that

* all three lie in some $t^{-1}F$ with $|t|\le2L$,
* all survive every prepend to $d$ through $J/2$,
* $X,Y$ are final positions of members of placed pairs
  from two occurrences of $q$ in $d$.

Indeed put $D=n+|d|$, $m=\lceil\log_2(n+1)\rceil$.
On every $Qrd$ with $|rd|\le(m+2)D$ the triangle persists,
and both mates are vertices by the presence through $2J$
at the original occurrences. Neither can coincide with
its own partner by the triangle. Write them as $X',Y'$.
In this graph, at every time in range,
$$
               N(X')\ \dot\cup\ N(Y')\ \subseteq N(Z').          \tag{266}
$$
This follows from the two complete joins, since
$N(X')\subseteq N(Y)$ and $N(Y')\cap N(Y)=\varnothing$.

As in Theorem 52 let $m(s,j)$ be the minimum degree over
the graphs with suffix length at most $s$, and take
$j_0=\lfloor L/4\rfloor$. For $s\le mD$ it is at least one
at $j_0$ by the observation at the start of this proof.
From any vertex on any $Qu$ with $|u|\le s$, append a route
to a preimage of $Z'$ under $d$, then $d$, in at most $D$
letters. By (266) and pullback of distinct neighbours,
$$
                m(s,j+D)\ge 2m(s+D,j)
$$
for $s+D\le mD$, $j_0\le j\le j_0+(m-1)D$. All suffixes
and times are in range. Iteration gives minimum degree at
least $2^m>n$ on the empty suffix at $j_0+mD$, impossible.

### 43.2. Why an ordinary merger would make three points

To mark any point of a current image prepend $q$ and
a route from $a$ to a preimage of the point. This costs
at most $k$ and preserves the mark under further prepends
of total length at most $J$, by presence through $2J$.
If two members of $W_z$ and a third point of $Qz$ lie in
one observation, mark the third first, then each of the
two. This gives the forbidden configuration.

Suppose $X\in W_z$ merges with some $Y\in Qz\setminus\{X\}$
under $|f|\le2J$. Mark $Y$, obtaining suffix $z_1$ still
containing $X$. Now $Xf$ has an observation partner on
$Qz_1 f$ by $|z_1 f|\le4J$. Lift it to $Z'\in Qz_1$.
The three points $X,Y,Z'$ are distinct and lie together
in $(ft)^{-1}F$ for $|t|\le n$. Mark $Z'$ and then $X$.
Again the configuration is forbidden. The long word $f$
appears only in the test, not in the suffix being built.
This proves (264) on $W_z$, hence on $a,b$ by taking
$z=q$. Equation (265) follows by summing over preimages
in $Qq$. $\square$

### 43.3. Returning to ordinary isolation

In the same case the power lower bound actually holds for
**ordinary** isolation. Fix any $\kappa>0$. Then
$$
                I_\kappa=\Omega(n^2/(1+e))
                         =\Omega(n^{1+\xi}) .                    \tag{267}
$$
Furthermore, if $|v|=o(n^2)$ and $p$ is isolated on $Qv$
through $\kappa n^2$, for every observation $E=t^{-1}F$ we have
$$
                p\in E\quad\Longrightarrow\quad
                              Qv\cap E=\{p\}.                     \tag{268}
$$

Indeed (24) makes $p$ present after every prepend of length
$o(n^2)$. Suppose $j\ne p$ in $Qv$ belongs to the same
observation. Prepend a word as in (262) and a route to give
$j$ mass at least $1-\epsilon$ under all further prepends of
length at most $n$. The point $p$ is still present. Hence
one more prepend of at most $n$ letters delivers mass at
least $\alpha/2$ to $p$ by routing a largest atom to a
preimage in the entire word. This contradicts (256) after
appending $t$. This proves (268). Route $p$ into a member
of $\mathcal D$ in at most $n$ letters and apply (258)
with $q=v$ and $f$ empty. This proves (267) by taking a
shortest witness, or immediately if its length is bounded
below by a fixed positive multiple of $n^2$.

This argument uses the existence of (262), even though its
length may be much larger than $I_\kappa$. The bound in
(267) is independent of the length of that particular
word. In particular the interval $k\log n=o(I_\kappa)$
of Theorem 52 contains a fixed power above the linear
scale in this case.

## 44. One row for two different prices

We remove the assumption about triples. There is a way to
keep a linear supply of the original quadratic-time tests
when changing to an earlier rank scale. In addition to
the original row, construct a **single second row** that
reads one on its own tests and the ratio of the two ranks
on the original tests. The two sets of tests can have
very different lengths. It is important to charge separately
for moving the original tests.

Use the cubic extraction with (2) and $b=P/n^2$ as before.
Let $b'\ge b$ with $nb'\to0$, and take a minimizer $u'$ of
$r_s+b'|s|$. Write
$$
       Z'=Qu',\qquad R'=|Z'|,\qquad e'=b'|u'|.
$$
Suppose $e'=o(n)$ and $R'/n\to\sigma$. Then $\sigma\ge\alpha$
since $|u'|=o(n^3)$. Put $k_n=R'/R$, $k=\sigma/\alpha$.

**Theorem 68.** For every fixed $0<\eta<\alpha$ there are
nonnegative rows $x,x'$ of masses $R,R'$, a family $\mathcal H$
of at least $(\sigma-\eta)n$ fibres of one word, and a family
$\mathcal F$ of at least $(\alpha-\eta)n$ fibres of one word.
All their members have bounded size. With errors uniform
for words of the indicated orders,
$$
 \begin{array}{lll}
 xM_w\mathbf1_F=1+o(1)  & (F\in\mathcal F),& |w|=o(n^2),\\
 x'M_w\mathbf1_F=k_n+o(1)& (F\in\mathcal F),& |w|=O(n),\\
 x'M_w\mathbf1_H=1+o(1) & (H\in\mathcal H),& |w|=O(n).
 \end{array}                                                     \tag{269}
$$
The last two lines also hold through a common length
$\omega(n)$. No transversality between the two partitions
is prescribed.

### 44.1. What the earlier image reads on the later partitions

Use $x$ and the active law $\mu$ in
[PR 43, Section 3](https://github.com/dongxuelian2/cerny-direct-attack/blob/daa57fbc47fcd298e484ed195c115c6defb89084/drafts/pr-43.md#3-from-rank-to-a-quadratic-form)
at price $b$. With $\mathcal P_y$ denoting the nonempty
fibres of $y$, we have
$$
 \begin{split}
 \mathbb E_\mu |r_y-R|&=O(1+e),\\
 \mathbb E_\mu\sum_{F\in\mathcal P_y}
          |xM_w\mathbf1_F-1|&\le C(1+e)+8b|w|.                   \tag{270}
 \end{split}
$$
For the second line use the comparison just before (7)
there, dropping the nonpositive rank term and using
$|v|\le\sqrt{\rho^2+v^2}$ with $\rho=(1+e)/n$.
Also, except for at most $\eta n/16$ fibres in expectation,
simultaneously over $w$ each fibre satisfies
$$
 |F|\le C_\eta,\qquad
 |xM_w\mathbf1_F-1|\le C_\eta((1+e)/n+b|w|).                      \tag{271}
$$
This follows by the cutoffs leading to (256), before choosing
a realization of the word.

Let $z'$ be the indicator row of $Z'$. We claim
$$
       \mathbb E_\mu\sum_{F\in\mathcal P_y}
            |z'M_w\mathbf1_F-k_n|\le A_n+C_0 b|w|,
           \qquad A_n=o(n),                                    \tag{272}
$$
for a common $A_n$ and fixed $C_0$. Choose $T/n\to\infty$
so slowly that $b'Tn=o(n)$. By
[stable coupling](../research/lem-stable-coupling.md)
applied to the row $k_n x$ rescaled to mass $n$ and the
image $Z'$, a convex combination of $k_n xM_{g u'}$,
$|g|\le Tn$, differs from $z'$ by $o(n)$ in $\ell^1$.
Indeed the return loss on $Z'$ is at most $b'Tn+e'$ by
(2) at the new price. Applying $M_w$ and then summing
on a partition cannot increase the distance. Use (270)
with $g u' w$, noting $b(|g|+|u'|)=o(n)$.
This proves (272). We may take $C_0=8\sup_n k_n$ after
discarding finitely many indices.

### 44.2. Two independent word choices

Increase $A_n$ if necessary so that $1+e+e'\le A_n=o(n)$.
Take $\delta=A_n/n$, $\phi(t)=\sqrt{\delta^2+t^2}$, and
a price $\ell$ such that
$$
       b'\le\ell,\qquad C_0 b\le\ell/2,\qquad
       A_n/n^2=o(\ell),\qquad n\ell=o(1).
$$
All conditions fit by the assumptions. For a nonnegative
row $a$ of mass $R'$ maximize the minimum, over words $s,v$,
of the following concave function:
$$
 \begin{split}
 V(s,v,a)={}&4r_s+8b'|s|+\ell|v|
       -\sum_{H\in\mathcal P_s}\phi(a\mathbf1_H-1)\\
       &-\mathbb E_{y\sim\mu}\sum_{F\in\mathcal P_y}
                     \phi(aM_v\mathbf1_F-k_n).
 \end{split}                                                     \tag{273}
$$
Take an optimizer $x'$ and a law $\nu$ on the active pairs
with $\mathbb E_\nu D_a V(s,v,x')[a-x']\le0$ for all feasible
$a$. This uses the same finite minimax argument as for (5)
in PR 43: use shortest representatives, and if no such law
exists take a common improving direction.

By (2) at the new price,
$$
 \sum_{H\in\mathcal P_s}|z'\mathbf1_H-1|
                  =r_s-R'+2(R'-|Z's|)\le r_s-R'+2b'|s|.
$$
Since $\phi(t)\le |t|+\delta$, (272) gives
$$
 V(s,v,z')\ge4R'+3(r_s-R')+6b'|s|+
                    \tfrac12\ell|v|-3A_n .                       \tag{274}
$$
Use $r_s-R'\ge e'-b'|s|$ for a uniform lower bound.
Testing $(u',\varepsilon)$ gives the upper bound
$4R'+8e'$ for the value. Concavity gives
$\mathbb E_\nu V(s,v,z')\le V_*$. Applying both forms of
(274) and then the active identity in (273) gives
$$
 \begin{split}
 \mathbb E_\nu\big(|r_s-R'|+b'|s|+\ell|v|\big)&=O(A_n),\\
 \mathbb E_\nu\left[
      \sum_{H\in\mathcal P_s}\phi(x'\mathbf1_H-1)+
      \mathbb E_\mu\sum_{F\in\mathcal P_y}
                     \phi(x'M_v\mathbf1_F-k_n)\right]&=O(A_n).
 \end{split}                                                     \tag{275}
$$

### 44.3. Extracting tests without losing the first row

Compare $(ws,wv)$ with $(s,v)$ at an active pair.
In the first sum the omission of a fibre can be accounted
for by retaining its zero reading, since $4-\phi(-1)>0$.
The second sum always retains every label, even at zero
reading. For
$$
      D(t,z)=\phi(t+z)-\phi(t)-\phi'(t)z
$$
the first-order inequality applied to $x'M_w$ thus gives
$$
       \mathbb E\sum_{(B,c)} D(x'\mathbf1_B-c,
               (x'M_w-x')\mathbf1_B)\le 9\ell|w| .              \tag{276}
$$
The random list consists of $(H,1)$ for $H\in\mathcal P_s$
and $(v^{-1}F,k_n)$ for $F\in\mathcal P_y$, with
$(s,v)\sim\nu$ and $y\sim\mu$ independently.

Here are details for the uniform-in-$w$ conclusion. Put
$r_w=(x'M_w-x')/(\delta+\ell|w|)$ and
$D_B=\sup_w |r_w\mathbf1_B|$. A maximum-determinant design
on the span of the $r_w$ gives a single law $\pi$ with
$D_B^2\le n\mathbb E_\pi |r_w\mathbf1_B|^2$ for all $B$.
This is (11) in PR 43, also valid when the span is zero.
Restrict to $|x'\mathbf1_B-c|\le K\delta$.
The bound $D(t,z)\ge c_K z^2/(\delta+|z|)$ for
$|t|\le K\delta$ follows by integrating $\phi''$ up to
distance $\delta$ and then using convexity along the ray.
Divide (276) by $\delta+\ell|w|$ and average over $\pi$.
Since $\delta+|(x'M_w-x')\mathbf1_B|\le (\delta+\ell|w|)(1+D_B)$, this gives
$$
              \mathbb E\sum_{\rm restricted}
                    D_B^2/(1+D_B)\le 9n/c_K .
$$
Consequently the expected numbers lost by the restriction
and by then imposing $D_B\le M$ are $O(n/K)$ by (275)
and $O_K(n/M)$ for $M\ge1$. Discarding also sets of size
greater than $N$ costs at most $2n/N$ by the two separate
disjointness statements. Empty sets cannot pass the first
restriction for large $n$. Choose $K,M,N$ in turn to lose
at most $\eta n/16$ occurrences in expectation. Each retained
test has
$$
              |x'M_w\mathbf1_B-c|\le C_\eta(\delta+\ell|w|)
                                 \qquad(\text{all }w).
$$
Discard also failures of (271) in the second list, testing
the original $F$. By (270), (275) and Markov's inequality,
one realization has at most $\eta n/2$ total discards,
$r_s=R'+o(n)$, $r_y=R+o(n)$ and $\ell|v|=O(A_n)$,
increasing the fixed constants in the last three estimates
if necessary. In particular $|v|=o(n^2)$ by the choice of
$\ell$. The second list consists of actual fibres of $vy$.
For each such fibre (271) applied to $wv$ gives the first
line of (269). The other two lines follow from the preceding
display. This proves Theorem 68. $\square$

If the two words in (273) had been identified, the estimates
would have allowed the displacement $v$ to be as long as
$O(A_n/b')$. The bound $o(n^2)$ for that displacement is
what retains the original test on its full scale.

### 44.4. A missing rank ratio

Write $b_*$ for the infimum of the limiting minimum rank
densities at fixed linear multiples, as in
[D-RESET-SCALES](../research/def-reset-scales.md).

**Theorem 69.** Under the assumptions of Theorem 68,
$$
              b_*<2\sigma\quad\Longrightarrow\quad
                  \sigma/\alpha\in\{3,4,5,\ldots\}.              \tag{277}
$$
In particular, if $b_*<4\alpha$, the value $2\alpha$ is
excluded for **all** such prices. This includes every
constant open power interval above exponent two. For
$b_*<4\alpha$ the only possible values on these intervals
are $\alpha$ and $3\alpha$.

**Proof.** Take $|d|=O(n)$ with $|Qd|\le(2\sigma-\zeta)n$
for a fixed $\zeta>0$. Take $\eta<\zeta/4$ in Theorem 68.
Every member of $\mathcal H$ meets $Qd$, so there are
at least $\zeta n/2$ singleton intersections. Choose one
at $p$. The last line of (269) implies
$$
              (x'M_{rd})_p=1+o(1)\qquad(|r|=O(n)).
$$
For **every** $|z|=O(n)$ and $j\in Qz$ prepend $d$ and a
route of length at most $n$ from $p$ to a preimage of $j$
under $z$. This gives mass at least $1-o(1)$ at $j$ under
all further linear prepends. All individual masses after
linear words are at most $1+o(1)$ by a route into a member
of $\mathcal H$. Thus this operation fixes the reading at
$j$ to within $o(1)$, and all previously fixed points
remain fixed. The total length stays linear for any fixed
number of operations.

Take $F\in\mathcal F$ and start with any linear suffix
$z$. While some member of $Qz\cap F$ is not yet fixed,
choose any such point, perform the operation, and replace
$z$ by the longer suffix. The trace can only shrink, and
the fixed points survive. In at most $|F|=O(1)$ steps
every remaining point has mass $1+o(1)$. The second line
of (269) proves that their number is $k_n+o(1)$. Therefore
$k$ is an integer and the final count is exactly $k$ for
large $n$. By the first line of (269) and
[PR 43, Theorem 21](https://github.com/dongxuelian2/cerny-direct-attack/blob/daa57fbc47fcd298e484ed195c115c6defb89084/drafts/pr-43.md#17-excluding-two-covering-sets-by-a-mass-bound)
that final trace has at least three points. This proves (277).

For a power $p$ in an open interval of constancy of
$R(p)$, $2<p<3$, take $b'=2n^{1-p}$. Then $|u'|\le n^p/2$.
Comparison with the minimum through a strictly smaller
power in the same interval gives $e'=o(n)$ and
$\sigma=R(p)$. Positive integral ratios to $\alpha$ on
these intervals follow also from
[the integer comparison](../research/thm-integer-ratios.md).
Now $\sigma\le b_*$ and (277) rules out $2\alpha$ when
$b_*<4\alpha$, proving the last assertions. $\square$

The operation actually gives a little more. For each
$F\in\mathcal F$, the minimum of $|Qz\cap F|$ at linear
length is $k$ and the minimum can be reached starting
with **any** linear suffix. If $k$ points have been fixed
in the same trace then there is no other point in that
trace: one more operation would exceed the reading.
Any linear trace already of size $k$ has mass $1+o(1)$
at every one of its points under every linear prepend,
by the atom bound and nesting. These assertions hold
also with $t^{-1}F$ in place of $F$ for $|t|=O(n)$.
For this last statement the trace at the start need
not have bounded size. At most $k$ operations are needed,
since there cannot be a further point after the $k$th.

## 45. A three-point relation on the same image

Assume $b_*<4\alpha$ and $\sigma=3\alpha$ in Theorem 68.
Take $\eta$ small enough to obtain the operation of Theorem 69
and a linear supply of triples $Qd\cap F$ at some linear
$d$, $F\in\mathcal F$. Indeed choose $|Qd|\le(4\alpha-\zeta)n$
and $\eta<\zeta/8$. Every trace has at least three points
and at least $4|\mathcal F|-|Qd|$ have size three.

For a linear suffix $z$ call a point $p\in Qz$ fixed here if
$$
                     (x'M_{rz})_p=1+o(1)\qquad(|r|=O(n)).
                                                                  \tag{278}
$$
This is a condition on sequences, as are the following
definitions. A set $T\subseteq Qz$ is a test on $Qz$ if
$$
 \begin{aligned}
     xM_{rz}\mathbf1_T&=1+o(1) &&(|r|=o(n^2)),\\
     x'M_{rz}\mathbf1_T&=3+o(1) &&(|r|=O(n)).
 \end{aligned}                                                    \tag{279}
$$
For example every $Qz\cap t^{-1}F$ for $F\in\mathcal F$
and linear $t$ is a test. No size bound is part of (279).
A linear prepend retains the test on restriction to the
smaller image. All fixed points survive and remain fixed.
Whenever the conclusions below claim eventual exact equality
one can argue on any subsequence of failures.

**Theorem 70.** The following assertions hold for linear
words, uniformly for arbitrary fixed constants in their
length bounds.

1. A test contains at least three points. If it has exactly
   three, all of them are fixed. For any linear continuation
   $w$ a fixed point $p$ satisfies
   $$
           Qz\cap w^{-1}\{pw\}=\{p\}.
                                                                  \tag{280}
   $$
   Its image is fixed on $Qzw$. Any three-point test goes
   to another three-point test on $Qzw$.
2. Two tests on the same image that share two different
   fixed points are equal. In particular distinct three-point
   tests have at most one common point.
3. If $T$ is a three-point test on $Qz$ and $E$ is a test
   on $Qzw$, precisely one of the following applies:
   $$
     |Tw\cap E|\le1,\qquad
     Tw=E,\quad Qz\cap w^{-1}E=T .                                \tag{281}
   $$
   This allows unrelated choices of the tests at the two cuts.

**Proof.** We have the uniform upper bound $1+o(1)$ for
individual $x'$-masses after linear words by routing to a
member of $\mathcal H$. This proves the initial claims
about size and fixed points. A violation of (280) permits a
prepend of length at most $n$ sending a largest atom of $x'$
to a preimage under $z$ of a second point reaching $pw$.
It has mass at least $\sigma/2$, contradicting that upper
bound after applying $w$. Thus (280) holds. It gives the
exact equalities of the old and new readings for **either**
row under arbitrary prepends. This proves the transport
in part 1.

First consider two different three-point tests on $Qz$
sharing two points. If $a,b$ are their respective remaining
points, subtract the first readings in (279). This gives
$$
           xM_r\mathbf1_{z^{-1}\{a\}}-
           xM_r\mathbf1_{z^{-1}\{b\}}=o(1)
                                  \qquad(|r|=o(n^2)).
$$
Both sets are nonempty and collapse under the same linear
word $z$. By
[PR 43, Theorem 6](https://github.com/dongxuelian2/cerny-direct-attack/blob/daa57fbc47fcd298e484ed195c115c6defb89084/drafts/pr-43.md#7-separating-two-sets-by-a-word-image)
a subquadratic word hits just one of them from $Q$.
Prepend a route of length at most $n$ delivering at least
$\alpha/2$ mass to the hit side. The missed side stays
empty. This contradicts the display.

For two general tests sharing two fixed points, suppose
there is a point in their difference, interchanging the
tests if necessary. Fix this point by the prepend of
Theorem 69. All three fixed points in the first test
survive. No fourth point can remain in it, since it too
could be fixed by one more prepend, contradicting (279).
Fix one further point of the second test outside the two
common points, which exists by part 1. The two restricted
tests are now different three-point tests sharing two
points, just excluded. Finally $Tw$ is a three-point
test by part 1. If it meets $E$ in two or more points,
part 2 and (280) give the second alternative in (281).
$\square$

There is an exact formulation even for a sequence of cuts.
Whenever a linear segment $z_i$ occurs one may introduce
any three-point tests on $Qz_i$ at its end. On the image
of the full word up to that cut these tests are unchanged:
earlier letters are a linear prepend. Move all the previously
introduced tests forward. At every cut their distinct
triples form a linear hypergraph, meaning that a pair
determines at most one triple. No earlier pair of distinct
fixed points can be identified later. This follows by (280)
applied to the whole remaining segment and part 2, so there
is no summation of errors proportional to the number of
cuts. Here the triples may for instance all be taken from
the examples immediately after (279), with uniform bounds.

In particular, let $T=\{p,a,b\}$ be a three-point test on
$Qz$ and $f$ a linear word ending in $z$ with $pf=p$.
Then $f$ either permutes $\{a,b\}$ or sends it entirely
outside $T$. In the former case no other point of $Qz$
can enter $T$. Indeed $T$ is still a test on $Qzf$
by the prepend property, so (281) applies with $E=T$.
This restriction on the action of a point stabilizer
uses only one short word at a time.

## 46. The comparison needs only returns to one image

There is a stronger version of Theorems 68–70. It lets
us use the density of Section 34 even if no second global
rank price attains it. This distinction matters when an
unrestricted word is allowed to omit the prescribed returns.

**Theorem 71.** Let $a$ be any word of length $o(n^3)$,
$Y=Qa$, $R'=|Y|$, $R'/n\to\sigma$. Suppose for one fixed
$\beta>0$,
$$
             \max_{|w|\le\beta n^2}
                    \big(R'-|Ywa|\big)=o(n).                    \tag{282}
$$
Then all of (269) holds with $k_n=R'/R$, and so do (277)
and, under their respective assumptions, the conclusions
of Section 45. The high tests in $\mathcal H$ can be
taken to be fibres of $sa$ with $|s|=o(n^2)$.

**Proof.** We check both changes in the proof of Theorem 68.
First obtain (272) for $z'$ the indicator row of $Y$.
Write $D$ for the maximum in (282). A product of $j$
maps $w_i a$ as in (282) misses at most $jD$ points on
$Y$. Indeed each map sends $Y$ into itself and deleting
one input can lose at most one output.

For clarity, apply the insertion construction in
[PR 41, Part 12](pr-41.md#3-coupling-with-the-copies-of-the-short-word-in-place)
with $a$ itself at the intermediate returns. Use
$T=\lceil Kn\rceil$ routing steps on the probability row
$x/R$. At step $i$ remove a parcel of size
$(1-1/n)^{i-1}/n$ from a largest entry of the unused
average row. Route that entry to a uniform member of $Y$
in at most $n-1$ letters and move the rest by the average
transition of this choice. Append $a$ deterministically
at the end of each group of $\lfloor\beta n/2\rfloor$
steps, including the last possibly shorter group. All
choices of laws can be made before sampling, independently
at successive steps. Each removed parcel is uniform on
$Y$ immediately before the remaining steps, which end
in $a$. Its terminal law is within $2jD/R'$ in $\ell^1$
of uniform on $Y$, where $j=O_\beta(K+1)$ is the number
of groups. This follows by conditioning on the actual
remaining word and counting misses and excesses on $Y$.
The unused probability is at most $e^{-K}$. Let $K\to\infty$
slowly enough that $jD=o(n)$ and $Tn+j|a|=o(n^3)$.
We have obtained a convex combination of $k_n xM_g$,
$|g|=o(n^3)$ uniformly, at distance $o(n)$ from $z'$.
This suffices in (270) to give (272).

Second, take $A_n$ in (272) large enough to include $1+e+D$,
put $\delta=A_n/n$, $\phi(t)=\sqrt{\delta^2+t^2}$ and use
$$
       \theta=\frac{2\log(n/A_n)}{\beta n^2},\qquad
       c(m)=A_n(\exp(\theta m)-1),\qquad \ell=A_n\theta .
$$
Here $n\ell=o(1)$ and $b=o(\ell)$. Minimize over words
$s,v$ and maximize the resulting minimum over nonnegative
rows $r$ of mass $R'$:
$$
 c(|s|)+c(|v|)
  -\sum_{H\in\mathcal P_a}\phi(r M_s\mathbf1_H-1)
  -\mathbb E_{y\sim\mu}\sum_{F\in\mathcal P_y}
                         \phi(r M_v\mathbf1_F-k_n).              \tag{283}
$$
Both sums together are $O(n)$ for every such row since the
sets in each list are disjoint and the masses and numbers
of labels are $O(n)$. The empty choices give payoff at
most zero. Since $c(\beta n^2)/n\to\infty$, every active
pair has both lengths less than $\beta n^2$. The game can
use shortest representatives as before.

At $z'$ the first sum for these lengths is at most
$2D+n\delta$, even counting all missing labels. By (272)
and $c(m)\ge\ell m$, the payoff there is at least
$(c(|s|)+c(|v|))/2-O(A_n)$. This also gives the value
lower bound, since the length cutoff works at $z'$.
The first-order argument of Section 44.2 gives
$$
   \mathbb E_\nu\big[c(|s|)+c(|v|)+\text{both sums at the optimizer}\big]
                                          =O(A_n).               \tag{284}
$$
For $|w|\le1/\theta$ the price increment at either prefix
of length $m$ is
$$
       c(m+|w|)-c(m)
          \le 2\theta |w|\big(A_n+c(m)\big).
$$
Its expectation is $O(\ell|w|)$ by (284). This is why the
cost increases exponentially. The two prepended words
are legal competitors even if they cross the cutoff for
active pairs. Thus (276) holds with right side $O(\ell|w|)$
and the two lists based on $s^{-1}H,v^{-1}F$. Use the
design only over $|w|\le1/\theta$. This range includes
all linear words and $n\ell=o(1)$. The same cutoffs as
in Section 44.3 give the two families, with
$c(|s|)+c(|v|)=O(A_n)$ at the chosen realization. Thus
$|s|+|v|=O(1/\theta)=o(n^2)$, which preserves (271) on
the second family. This proves (269) and the assertion
about the first family. The proofs of (277) and Theorem 70
use only (269) and the cubic hypotheses. $\square$

### 46.1. The intermediate density

In particular use the word $z$ of (199) for $a$. It satisfies
(282) since $zwz$ belongs to $\mathcal W_{2j+1}$ for
$|w|\le d_0n^2$. Hence if $b_*<4\alpha$ the intermediate
density $\rho$ of Section 34 is either $\alpha$ or $3\alpha$.
Indeed $\rho/\alpha$ is a positive integer by (198),
$\rho\le b_*$ when the initial word is taken at the stable
subquadratic density as in
[PR 42, Section 39](pr-42.md#39-the-intermediate-integer-when-a-short-rank-is-below-three),
and (277) excludes $2\alpha$. This also rules out the
simultaneous occurrence of $b_*<4\alpha$ and (91) of
that draft: under (91), its Section 39 gives exactly
$\rho=2\alpha$ for this choice of initial word and a
sufficiently small fixed block coefficient.

## Scope and proposed integration

The unrestricted $o(n^3)$ bound remains open. Even in the
case $b_*<4\alpha$, the two remaining densities allow
different obstructions. At $\rho=\alpha$ the operation in
Theorem 69 has no guaranteed singleton on a linear image.
At $\rho=3\alpha$ the transport in (281) constrains triples,
but does not exclude an entire family of them. The argument
also leaves $b_*\ge4\alpha$ possible.

This is an analytic research draft. No enumeration or
numerical estimate is used as proof. For integration, review
the two-price comparison in Sections 44–46 together with
the simultaneous observations of PR 43 and the return
construction of PR 41. The finite transport inequalities
in Sections 1–3 and the sharp-rate argument in Sections
23–25 can be reviewed independently. All new claims remain
in this draft pending review.
