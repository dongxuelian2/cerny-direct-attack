# Cubic delay and the directions in which a state distribution moves

This draft studies the [uniform subcubic problem](../research/main-subcubic.md).
All results below are for review. The unrestricted upper bound
$R_n=o(n^3)$ remains open.

Use [D-ACTIONS](../research/def-actions.md). Words act on the right.
Every length counts original letters. Work with complete strongly
connected synchronizing automata and arbitrary finite alphabets.
The [sink reduction](../research/def-reset-profile.md) suffices for
the unrestricted question.

## 1. A test using only the ordinary state space

Start with any probability row $p$ on the $n$ states. For a nonempty
word $w$ form the row
$$
 d_p(w)=\frac{n(pM_w-p)}{\sqrt{t_w+t_w^2}},\qquad
 t_w=\frac{|w|}{n^2}.
$$
For a probability law $\nu$ of finite support on nonempty words put
$$
 K_p(\nu)=\mathbb E_\nu d_p(w)^{\mathsf T}d_p(w).
$$
This is a second moment about the starting row. Subtracting the
mean of the displacements would change the test. Write
$\lambda_1\le\cdots\le\lambda_n$ for eigenvalues in increasing order.
In particular $\lambda_1=0$ since mass is conserved.

**Theorem 1.** On any sequence with $n\to\infty$, the following
statements are equivalent.

1. The reset thresholds are $o(n^3)$.
2. For every fixed $0<\delta<1$,
   $$
     \inf_p\ \sup_\nu\ \sum_{i=1}^{\lfloor\delta n\rfloor}
                  \lambda_i(K_p(\nu))\ \longrightarrow\ \infty.  \tag{1}
   $$
3. For every fixed $0<\delta<1$,
   $$
    \inf_{p,L}\ \sup_{w\ne\varepsilon}
               \|d_p(w)\Pi_L\|_2^2\ \longrightarrow\ \infty,    \tag{2}
   $$
   where $L$ ranges over subspaces of dimension $\lfloor\delta n\rfloor$
   and $\Pi_L$ is orthogonal projection.

The law in (1) can depend on $p$. It has to excite all subspaces
of the prescribed dimension at once. In (2) just one word is
needed after seeing the subspace. Neither test uses a reference
word, a merger graph or a prescribed target. For an individual
automaton it suffices in each supremum to use shortest nonempty
representatives of the transformations. A longer representative
only scales down a positive semidefinite summand.

**The easy direction.** If the reset threshold is $r$, take a
shortest reset and follow it by a path to a uniformly random
state $q$. The cost is at most $r+n-1$. Put $T=(r+n-1)/n^2$.
For any orthogonal projection $\Pi$ of rank $m$, with $\bar p$
uniform on the states,
$$
 \mathbb E_q\|(e_q-p)\Pi\|_2^2
 =m/n-\|\bar p\Pi\|_2^2+\|(\bar p-p)\Pi\|_2^2
 \ge (m-1)/n.
$$
Consequently the sum in (1) for this law is at least
$n(m-1)/(T+T^2)$. Indeed the sum of the $m$ smallest eigenvalues
is the minimum of $\operatorname{tr}(K\Pi)$ over these projections,
by diagonalizing $K$. For $m=\lfloor\delta n\rfloor$ this lower
bound diverges when $r=o(n^3)$. The minimum of a supremum is at
least the supremum of the minima, so (1) implies (2).

The converse will follow from a stronger statement. Under cubic
delay we construct a single subspace that works for **every**
word. It can be spanned by indicators of disjoint small sets.
In particular the supremum over words will be taken only after
all the test coordinates have been chosen.

## 2. A fixed family of simultaneous observations

Pass to a subsequence with $\operatorname{rt}/n^3$ tending to a
positive limit. Use [R-CUBIC-PRICE](../research/cor-cubic-price.md)
after the extractions there. Fix a sufficiently large constant
$P$, put $b=P/n^2$ and minimize $|Qu|+b|u|$. Write
$$
 Z=Qu,\quad R=|Z|,\quad e=b|u|,\quad
 \rho=\frac{1+e}{n},\quad h_w=b|w|.
$$
Thus $R/n\to\alpha>0$, $\rho=o(1)$ and for every $s$
$$
        R-|Zs|\le h_s,\qquad |Qs|-R\ge e-h_s.                    \tag{3}
$$

**Theorem 2.** There are constants $c,C>0$ and an integer $k$
independent of $n$, a nonnegative row $x$ of mass $R$, and
at least $cn$ pairwise disjoint nonempty sets $F$ of size at
most $k$ with the following properties. Write $\mathcal D$
for this family and $xw(F)=xM_w\mathbf1_F$, with indicators
as columns. Then
$$
 \begin{aligned}
   |x(F)-1|&\le C\rho &&(F\in\mathcal D),\\
   \sum_{F\in\mathcal D}|xw(F)-x(F)|^2
      &\le C h_w(\rho+h_w) &&(\text{every word }w).               \tag{4}
 \end{aligned}
$$
Each selected set is an actual fibre of a word. The words
giving the different fibres may differ. Passing to a smaller
linear family allows a common cardinality.

For $|w|=O(n)$ the sum of **absolute** changes is $O(\sqrt\rho)$
by Cauchy–Schwarz. For $|w|=O(n^2)$ the sum of **squared**
changes is $O(1)$. For longer words the quadratic term in (4)
is needed in the proof. A reset to a point of any selected set
gives a change of order $n$ in that single coordinate.

Take $p=x/R$ and $L$ spanned by the selected indicators.
They are orthogonal and have norms at least one. Thus (4) gives
$\sup_w\|d_p(w)\Pi_L\|_2^2=O(1)$, also on any smaller subspace
of $L$. Choosing $0<\delta<c$ contradicts (2) and proves
the remaining implication of Theorem 1. Here and below a
failure of a little-oh bound admits a subsequence with positive
limiting cubic ratio by the elementary pair bound.

The next two sections prove (4). The first builds a quadratic
form by averaging. The second selects unweighted disjoint
observations while preserving an inequality of quadratic forms.
An expectation bound for each word by itself would not justify
choosing a single family.


## 3. From rank to a quadratic form

Let $\mathcal P_s$ denote the nonempty fibres of $s$ and
$r_s=|Qs|$. Define
$$
 \phi(v)=\sqrt{\rho^2+v^2},\qquad
 V(s,y)=4r_s-\sum_{F\in\mathcal P_s}\phi(y(F)-1)+8h_s.
$$
Choose $x$ maximizing $\min_s V(s,y)$ over rows $y\ge0$
of mass $R$, and denote the value by $V_*$. It suffices to
take shortest representatives, now allowing the empty word.
There are finitely many relevant functions and the domain
is compact.

### 3.1. The active partitions

Call a representative active if $V(s,x)=V_*$. There is a law
$\mu$ on active representatives such that
$$
  \mathbb E_\mu D_y V(s,x)[y-x]\le0
  \qquad(y\ge0,\ y\mathbf1=R).                                   \tag{5}
$$
Indeed, if there were no such law, the finite minimax theorem
applied to the active representatives and the vertices $R e_q$
would give one feasible $y$ with strictly positive directional
derivative for every active representative. A small step
towards $y$ then increases the minimum, since every inactive
representative has strict slack.

Let $z$ be the indicator row of $Z$. Counting empty and
multiply occupied fibres gives
$$
 \sum_{F\in\mathcal P_s}|z(F)-1|
      =r_s-R+2(R-|Zs|).
$$
Using $\phi(v)\le |v|+\rho$ and (3) gives
$$
 V(s,z)\ge 4R+3(r_s-R)+6h_s-n\rho
          \ge 4R+3e+3h_s-n\rho.
$$
By concavity and (5),
$\mathbb E_\mu V(s,z)\le V_*\le V(u,x)\le 4R+8e$.
The two lower bounds, together with $R-r_s\le h_s-e$,
therefore give
$$
 \mathbb E_\mu h_s=O(n\rho),\qquad
 \mathbb E_\mu |r_s-R|=O(n\rho).
$$
The lower bound on $V(s,z)$ also gives $V_*\ge4R+3e-n\rho$.
Substitution in the identity for the active value yields
$$
 \mathbb E_\mu\sum_{F\in\mathcal P_s}\phi(x(F)-1)=O(n\rho).          \tag{6}
$$

### 3.2. Variation under every prefix

Write $b_F=\mathbf1_F$, $v_F=xb_F-1$, $r(w)=xM_w-x$
and $z_F(w)=r(w)b_F$. A fibre $F$ of $s$ gives a fibre
$w^{-1}F$ of $ws$ unless the preimage is empty. In the latter
case $v_F+z_F(w)=-1$. Thus for active $s$,
$$
 \begin{aligned}
 0\le V(ws,x)-V(s,x)
   &=8h_w-\sum_{F\in\mathcal P_s}
       \big(\phi(v_F+z_F(w))-\phi(v_F)\big)\\
   &\quad -(4-\phi(-1))(r_s-r_{ws}).
 \end{aligned}
$$
The last term is nonpositive for all large $n$. Taking $y=xM_w$
in (5) gives $\mathbb E_\mu\sum_F\phi'(v_F)z_F(w)\ge0$.
With $D(v,z)=\phi(v+z)-\phi(v)-\phi'(v)z$ we obtain
$$
      \mathbb E_\mu\sum_{F\in\mathcal P_s}D(v_F,z_F(w))\le8h_w
                     \qquad(\text{every }w).                    \tag{7}
$$
For each fixed $K$ there is $c_K>0$ such that
$$
 |v|\le K\rho\quad\Longrightarrow\quad
 D(v,z)\ge c_K\,\frac{z^2}{\rho+|z|}.                            \tag{8}
$$
For $|z|\le\rho$ integrate
$\phi''(a)=\rho^2(\rho^2+a^2)^{-3/2}$ on the segment.
For larger $|z|$ use convexity along the ray starting at zero
and the estimate at distance $\rho$.

### 3.3. Keeping the same coordinates at all lengths

We show that for any fixed $0<\eta<\alpha$ we can keep sets
of bounded size with weights $\omega_F\ge0$ satisfying
$$
 \sum_F\omega_F\ge(\alpha-\eta)n,\qquad
 \sum_{F\ni q}\omega_F\le1\quad(q\in Q),\qquad
 |v_F|\le K\rho\quad(\omega_F>0),                                \tag{9}
$$
such that the matrix $B=\sum_F\omega_F b_F b_F^{\mathsf T}$ obeys
$$
       r(w)B r(w)^{\mathsf T}\le C_\eta h_w(\rho+h_w)
                               \qquad(\text{every }w).           \tag{10}
$$

Put $a_w=r(w)/(\rho+h_w)$ and $D_F=\sup_w|a_w b_F|$.
There is a single law $\sigma$ on words with
$$
        D_F^2\le n\,\mathbb E_\sigma |a_w b_F|^2
                                \qquad(\text{all }F).            \tag{11}
$$
For completeness, use shortest representatives and work on
the span of the rows $a_w$, of dimension $d$. If $d=0$ this
is immediate. Otherwise maximize the determinant of
$G=\mathbb E_\sigma a_w^{\mathsf T}a_w$ on that span.
A positive determinant is attainable. Differentiating the log
determinant towards the point mass at $w$ gives
$a_wG^{-1}a_w^{\mathsf T}\le d$. Cauchy–Schwarz gives (11).
This is the design argument used for
[inverse mass](../research/prop-inverse-mass.md).

By (7) and (8), on dividing by $\rho+h_w$ and using
$\rho+|z_F(w)|\le(\rho+h_w)(1+D_F)$,
$$
 \mathbb E_\mu\sum_{|v_F|\le K\rho}
              \frac{|a_w b_F|^2}{1+D_F}\le 8/c_K .
$$
Here and in the next display the sums run over fibres of $s$.
Average over $\sigma$ and apply (11) to obtain
$$
 \mathbb E_\mu\sum_{|v_F|\le K\rho}
              \frac{D_F^2}{1+D_F}\le 8n/c_K.                    \tag{12}
$$
Discard first the fibres with $|v_F|>K\rho$, then those of
size greater than $k$, then those with $D_F>J$. By (6),
disjointness within each partition, and (12), the expected
numbers discarded are respectively
$O(n/K)$, at most $n/k$, and $O_K(n/J)$ for $J\ge1$.
Choose the three constants in that order so the total is
at most $\eta n/2$. Since $\mathbb E_\mu r_s=(\alpha+o(1))n$,
the probabilities $\omega_F$ that $F$ occurs and is retained
satisfy (9). Every retained set satisfies
$|z_F(w)|\le J(\rho+h_w)$ simultaneously for all $w$.
Now (7) and (8) give (10).

There is already a large subspace here. Indeed
$$
   0\preceq B_0=\sum_F\frac{\omega_F}{|F|} b_F b_F^{\mathsf T}
       \preceq I,\qquad \operatorname{tr} B_0\ge(\alpha-\eta)n .
$$
The upper bound follows by Cauchy–Schwarz and the loads in
(9). The spectral subspace for eigenvalues at least $\eta$
has dimension at least $(\alpha-2\eta)n$, and its projection
is bounded above by $B_0/\eta\preceq B/\eta$. Hence the bounded
quantity in (2) is available at **every** fixed $\delta<\alpha$.
The next step obtains concrete coordinates at a smaller density.

## 4. Selecting disjoint sets

We give the selection argument separately. Suppose that
$\omega_F$ are weights on nonempty sets of sizes at most $k$,
with loads at most one and total weight at least $a n$,
where $0<a\le1$. Define $B$ as in (10). There is a disjoint
family $\mathcal D$ in the support, of size
$m=\lfloor a n/(2k)\rfloor$, such that
$$
         \sum_{F\in\mathcal D} b_F b_F^{\mathsf T}
                      \preceq (16/a)B.                          \tag{13}
$$
Only an upper bound is required, and no rescaling of the
chosen terms is allowed.

Use the upper barrier argument of
[Batson, Spielman and Srivastava, Lemma 3.3](https://arxiv.org/pdf/0808.0163#page=11).
We include the calculation for unit increments with
the disjointness constraint.
Work on the range of $B$, which contains all supported
columns $b_F$. Set $v_F=B^{-1/2} b_F$ there, so that
$\sum_F\omega_F v_F v_F^{\mathsf T}=I$. We use a moving
upper barrier for the sum $A$ of the chosen $v_F v_F^{\mathsf T}$.
Initially $A=0$. At step $j$ put $t=t_0+j\Delta$ with
$t_0=8/a$, $\Delta=8/(an)$. Maintain
$$
           A\prec tI,\qquad
           \Phi(t,A)=\operatorname{tr}(tI-A)^{-1}\le n/t_0.
$$
For $H=(t+\Delta)I-A$ the decrease
$D=\Phi(t,A)-\operatorname{tr}H^{-1}$ satisfies
$D\ge\Delta\operatorname{tr}H^{-2}>0$ by diagonalization.
The sum over all candidates, with weights $\omega_F$, of
$$
        v_F^{\mathsf T}H^{-1}v_F+
        \frac{v_F^{\mathsf T}H^{-2}v_F}{D}
$$
is at most $n/t_0+1/\Delta=an/4$. At $j<m$, the weight
still disjoint from the chosen sets is at least
$an-jk\ge an/2$ by the load bound. Thus one such candidate
has the displayed quantity at most $1/2$. Write $v=v_F$.
Then $H-vv^{\mathsf T}\succ0$, and the rank-one inverse formula
gives
$$
 \operatorname{tr}(H-vv^{\mathsf T})^{-1}-\operatorname{tr}H^{-1}
     =\frac{v^{\mathsf T}H^{-2}v}{1-v^{\mathsf T}H^{-1}v}
     \le D.
$$
The induction continues. Finally $t_0+m\Delta\le16/a$.
Conjugating by $B^{1/2}$ proves (13), also on the full space
since both sides vanish on the kernel of $B$.

Apply this with $\eta=\alpha/2$ and $a=\alpha/2$ in (9).
Equations (10) and (13) prove (4), completing Theorem 2.

## 5. One experiment that moves small sets

The projections above might conceivably be small because the
test sets hardly move as sets. There is an elementary way to
rule this out simultaneously at linear length. It uses strong
connectivity alone.

**Lemma 3.** For $1\le k<n$ there is a law $\sigma_k$ supported
on words of length at most $kn$ such that
$$
 \Pr_{\sigma_k}\{w^{-1}F\ne F\}\ge c_k>0
         \qquad(1\le |F|\le k).                                  \tag{14}
$$
The constant depends only on $k$. The same experiment works
before $F$ is specified.

For each state $q$ choose $k+1$ distinct states accessible
from it in at most $k$ letters, together with the corresponding
paths. This is possible since the reachable set grows strictly
at each step until it is all of $Q$. A random factor chooses
$q$ uniformly in $Q$ and then one of these paths uniformly.
Use independent factors. With probability $1/2$ take exactly
$n$ factors. Otherwise choose their number uniformly from
$0,\ldots,n-1$.

Fix $F$ and say a product preserves $F$ if its inverse image
of $F$ equals $F$. Write $p_j$ for the probability that a
product of $j$ factors fails to preserve $F$. If the average
of $p_0,\ldots,p_{n-1}$ is at least $1/4$, the second half
of the experiment suffices.

Otherwise consider the product of $n$ factors. For each
position $i$ the chance that the preceding and following
products both preserve $F$ is at least $1-p_{i-1}-p_{n-i}$.
Fix a point of $F$. Ask that its image under the preceding
product be the source chosen at $i$, and that the destination
lie outside $F$. Conditional on the two products preserving
$F$, the probability of these choices is at least $1/(n(k+1))$.
The following product then keeps the destination outside $F$.

Let $N$ count positions satisfying the latter conditions.
We have $\mathbb E N\ge1/(2(k+1))$. Also $N$ is at most
the number of sources sampled in $F$, a binomial variable
of second moment at most $k+k^2$. A positive $N$ forces the
product to change $F$. Cauchy–Schwarz yields (14), for example
with $c_k=1/(8(k+1)^2(k+k^2))$.

**Corollary 4.** Under the hypotheses of Theorem 2 there are
a single word $d$ of length at most $kn$ and $\Omega(n)$
pairs of nonempty sets $(U_i,V_i)$ such that **all** these
sets are disjoint, have bounded size, and
$$
  \sum_i |xv(U_i)-xv(V_i)|^2
       \le C (h_v+1/n)(\rho+h_v+1/n)
                              \qquad(\text{every word }v).       \tag{15}
$$
One can take $U_i=F_i\setminus d^{-1}F_i$ and
$V_i=d^{-1}F_i\setminus F_i$ for distinct $F_i\in\mathcal D$.

Indeed by (14) some $d$ changes at least $c_k|\mathcal D|$
members. The symmetric differences have total size at most
$2n$. Discarding those above a sufficiently large constant
leaves linearly many. Each point is in at most two symmetric
differences, by disjointness of each of the two families.
A greedy choice therefore keeps linearly many disjoint ones.
The difference of readings on each pair equals
$xv(F_i)-xvd(F_i)$. Apply (4) to $v$ and $vd$ to get (15).
If one side were empty, route an atom of $x$ of mass at
least $R/n$ to the other in at most $n-1$ letters. This
contradicts (15).

In particular the columns $b_{U_i}-b_{V_i}$ are independent
over every field. Their real span has an orthogonal basis
of bounded integral columns. For each fixed $A>0$, every
$xM_v$ with $|v|\le An$ is at distance $o(n^{-1/2})$
from their common kernel. The sum of the absolute errors
in (15) is $o(1)$ throughout this window.

## 6. An integer obstruction in the observable space

There is a useful scale at which one can apply integrality
despite having constructed a real row. Use the disjoint
columns $c_i=b_{U_i}-b_{V_i}$ of Section 5. Put
$$
  N=\{y:yM_w c_i=0\text{ for all }w,i\},
      \qquad E=N^\perp,\qquad \Lambda=\Pi_E(\mathbb Z^n).
$$
Identify rows with Euclidean vectors when projecting them.
The space $E$ has dimension $d=\Omega(n)$. It is spanned by
the integral columns $M_w c_i$ with $|w|\le n$. Indeed the
increasing spans stabilize by then, and equality at a step
makes the span invariant under every letter. In particular
the projection matrix is rational, so $\Lambda$ is a lattice
in $E$. Every member of $N$ has mass zero, by testing a
reset routed to $U_1$.

For an integer $H\ge0$ define
$$
   K_H=\operatorname{conv}\{\pm\Pi_E(xM_v):|v|\le H\},\qquad
   \epsilon_H=\sqrt{ ((H+n)/n^2)(\rho+(H+n)/n^2) } .
$$
Write $B_1$ for the unit ball in the ordinary row $\ell^1$
norm.

**Proposition 5.** For a fixed $a>0$ independent of $n,H$,
$$
 \left( \frac{a}{\epsilon_H}K_H+\tfrac14\Pi_E B_1\right)
                    \cap\Lambda=\{0\}.                          \tag{16}
$$
In particular, with Euclidean volume in $E$,
$$
       \operatorname{vol}_d(K_H)
              \le (2\epsilon_H/a)^d\operatorname{covol}(\Lambda).
                                                                    \tag{17}
$$
At $H=O(n)$ the factor $a/\epsilon_H$ in (16) is
$\omega(\sqrt n)$.

To see (16), suppose the projection of an integral row $z$
belongs to the indicated sum. Write
$$
 z=\sum_{|v|\le H}\theta_v xM_v+e'+y,\qquad
 \sum_v|\theta_v|\le a/\epsilon_H,\quad \|e'\|_1\le1/4,\quad y\in N.
$$
For $|w|\le n$, (15) on $vw$ bounds each $|xM_{vw}c_i|$
by $C'\epsilon_H$, uniformly. Also $\|M_w c_i\|_\infty\le1$.
Consequently $|zM_w c_i|\le C'a+1/4<1$ if $a$ is small
enough. All these integers vanish. The span observation
forces $z\in N$, proving (16). For (17), distinct translates
of $(a/(2\epsilon_H))K_H$ by $\Lambda$ are disjoint by (16)
and central symmetry. Comparing volume in a fundamental
domain proves the assertion.

The projection in (16) matters. A nonzero integral row can
be invisible in every test, but any integral row of nonzero
mass is detected.

## 7. Where an upper bound is still needed

Here is a sufficient target confined to short words. Fix
$\delta>0$. Given **any** probability row and $\lfloor\delta n\rfloor$
disjoint pairs as in Corollary 4 (bounded sizes with a fixed
bound), find a word $v$ of length at most $An$ with
$$
     \sum_i |npM_v c_i|^2\ge b/n                                  \tag{18}
$$
for some constants $A,b>0$ depending only on the two fixed
parameters. Proving this for every such choice would rule out
cubic delay by (15) with $p=x/R$. For integral $np$ even a
single pair suffices. The linear span argument of Section 6
forces a nonzero integer reading within $n$ letters. The
obstacle for real rows is quantitative. Full dimension alone
does not bound the size of a nonzero reading.

One should also distinguish changing an inverse set from
changing its mass. For example, take a cyclic permutation
and the uniform row. Every singleton moves under one step
and every reading is unchanged. Adding a letter that sends
one state to its cyclic successor and fixes the others gives
a synchronizing example with exactly the same behaviour
on the cyclic letter. Indeed its conjugates let us collapse
successive adjacent pairs round the cycle. Thus a word
witnessing (14) need not witness any change of mass.
No lower bound such as (18) for general rows has been proved
here.

## Proposed integration

Keep this manuscript outside trusted dependencies during review.
The proof of (7) adapts [T-LINEAR-DISCREPANCY](../research/thm-linear-discrepancy.md)
at the [fixed cubic price](../research/cor-cubic-price.md).
Compare [T-WEIGHTED-PACKING](../research/thm-weighted-packing.md),
where a random family consists of fibres of one word. Here
the family in (4) is fixed for all words, at the expense of
allowing fibres from different partitions. Both statements are
useful. The selection argument (13) and the experiment (14)
are independent finite lemmas. The equivalence and its use
of these observations belong on the subcubic route. No
computational assertions are used.
