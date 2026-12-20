# Global reset time through disjoint inverse sets

The target is $\operatorname{rt}=o(n^3)$ uniformly over complete synchronizing
automata with arbitrary finite alphabets. We use right actions, count original
letters, and write $w^{-1}F=\{p:pw\in F\}$. The empty word has length zero.

* [Theorem 1](#packing) gives an equivalent formulation of the global problem.
  It uses disjoint sets of **one fixed cardinality**, with no reachability
  condition on the family.
* [Theorem 2](#weighted) gives a weighted equivalent. In a sequence with
  cubic delay, one row of masses works for an entire distribution of
  disjoint families. Every family has a long-lived set of representatives.
* [Theorem 3](#returns) gives a sufficient condition in terms of random
  returns. Its permutation case gives $O(n^{14/5}(\log n)^{1/5})$ with
  arbitrary ranks for all other letters.
* [Examples and obstructions](#tests) explain the choices of variables.
  The [open step](#target) is an inequality for all such automata.

It suffices to work with strongly connected automata. A reset state is
reachable from every state, so the condensation has one sink component.
As long as an image meets its complement, route one such point into the
component within $n-1$ letters. The number outside decreases. This costs
at most $n(n-1)$ in total. The restriction to the component synchronizes.
A uniform little-oh bound on its size gives the desired bound on $n$,
splitting bounded and growing component sizes.

<a id="packing"></a>
## 1. How many sets can one word avoid per letter?

Write $R$ for the shortest reset length. For a disjoint family
$\mathcal F$ of nonempty sets define
$$
 D_{\mathcal F}(w)=\#\{F\in\mathcal F:w^{-1}F=\varnothing\},\qquad
 B(\mathcal F)=\max_{|w|>0}\frac{D_{\mathcal F}(w)}{|w|}.
$$
One can take the maximum over shortest representatives of the finitely
many transformations with positive gain, assigning value zero if there
are none. A reset gives
$$
 R B(\mathcal F)\ge |\mathcal F|-1. \tag{1}
$$
The inverse sets are disjoint again after any common prefix, with empty
sets staying empty. The word order is important here.

**Theorem 1.** Along any sequence with $n\to\infty$, a subsequence has
$R=\Omega(n^3)$ if and only if on a subsequence there exist fixed
$k\ge1$, $a>0$, $C<\infty$ and disjoint $k$-sets numbering at least
$an$ such that
$$
 D_{\mathcal F}(w)\le C|w|/n^2\qquad\text{for every word }w. \tag{2}
$$
In the forward direction the sets can be taken as fibres of one word
$u$, with its image independent in the graph of pairs mergeable in
fewer than $n^2/C$ steps.

*Proof.* Suppose $R\ge\delta n^3$ with $0<\delta\le1$.
Minimize $\operatorname{rank}(u)+\lambda|u|$ with
$\lambda=2/(\delta n^2)$. Comparison with the empty word gives
$|u|\le\delta n^3/2$. A shortest merger of a pair visits each distinct
unordered pair at most once. Hence
$$
 R\le |u|+(\operatorname{rank}(u)-1)\binom n2,
$$
so $\operatorname{rank}(u)\ge\delta n$. For every subfamily of its
fibres, comparison with $wu$ gives
$D_{\mathcal F}(w)\le\operatorname{rank}(u)-\operatorname{rank}(wu)
\le\lambda|w|$. Comparison with $uw$ gives the independence assertion.
At least $\delta n/2$ fibres have size at most $\lceil2/\delta\rceil$.
Group by size and pass to a subsequence. The converse follows from (1).
$\square$

**Finite form.** For each $2\le r\le n$ fix $K=\lceil2n/r\rceil$.
Suppose every disjoint family of at least $r/(2K)$ sets of one size
$1\le k\le K$ has $B(\mathcal F)>\lambda$ for $\lambda>0$. Then
$$
 R\le n/\lambda+(r-2)\binom n2 .
$$
Indeed the minimizer above has rank below $r$ by the same pigeonhole
argument. The maximizing word may depend on the whole family.

**Cuts of the same word.** Write $u=abc$, $P=Qa$, and let $\mathcal C$
be the complete partition into fibres of $c$. Set
$H(T)=\#\{F\in\mathcal C:F\cap T\ne\varnothing\}$. Every replacement
word $w$ satisfies
$$
 H(Pw)-H(Pb)\ge\lambda(|b|-|w|). \tag{3}
$$
This is the comparison with $awc$. Deleting a nonempty segment must
strictly increase the number of occupied blocks. Inserting a word at
any cut costs at most $\lambda|w|$ occupied blocks. This includes the
two endpoint tests of Theorem 1. It retains the common prefix and suffix
in the [shortest-history inequalities](../PROOF.md#direct-attack-fh1-global-shortcut-labels).

**Changing the suffix.** Consider the weaker condition below.
$$
 |w|=o(n^3)\quad\Longrightarrow\quad D_{\mathcal F}(w)=o(n). \tag{4}
$$
This condition gives the same equivalence on subsequences. All asymptotic
assertions about words quantify over sequences of words.
Condition (2) gives (4). If the reset ratios had lower limit zero, take
reset words on a subsequence with ratios tending to zero and empty words
elsewhere, contradicting (4). The gain of passing to (4) is closure
under a change of suffix. Every subfamily of the nonempty $v^{-1}F$
for $|v|=o(n^3)$ satisfies (4), by applying the original bound to $wv$.

### What a smallest obstruction forces

Fix the least $k$ for which (4) holds along any subsequence of the
given sequence with a positive density of disjoint $k$-sets. Use a
witness $\mathcal F$ on that subsequence. After a common further
subsequence the following three conclusions hold.

1. For every $|v|=o(n^3)$,
   $$
   \#\{F\in\mathcal F:|v^{-1}F|<k\}=o(n). \tag{5}
   $$
   Empty sets are covered by (4). A positive density of any smaller
   positive size contradicts minimality by the suffix observation.
2. For any fixed $\beta>0$ there is a constant $\eta>0$ and a budget
   $h_n=o(n^3)$ such that the following works for **every** choice of
   at least $\beta n$ distinct blocks and one marked point $q_F$ per
   chosen block. A single word $w$ of length at most $h_n$ satisfies
   $$
   Qw\cap F=\{q_F\},\qquad |w^{-1}\{q_F\}|\ge k \tag{6}
   $$
   on at least $\eta n$ chosen blocks.
3. Given any $\beta>0$, a bounded number of words of length $o(n^3)$
   suffice to realize (6) for every mark in every block outside at most
   $\beta n$ blocks. One can also require all these words to have
   asymptotically minimum rank on this time scale in the sense below.

The compactness argument handles choices of marks depending on the automaton.

**Finite unions.** Let $E_n$ have size $O(n)$, and let each word $w$
mark a subset $T(w)\subseteq E_n$. For fixed positive integers $b,j$
take the maximum normalized size (divide by $n$) of a union of $b$
such sets for words of length at most $n^3/j$. Pass to a subsequence
on which all these quantities converge to $u_{b,j}$. Write
$u_b=\inf_j u_{b,j}$ and $u_*=\sup_b u_b$. Every fixed $b$ admits
$b$ sequences of words of length $o(n^3)$ attaining union size
$(u_b+o(1))n$, by increasing $j$ sufficiently slowly. Every fixed
$b$-tuple of such sequences has upper limit at most $u_b$ after
normalization.

Apply this to the $k|\mathcal F|$ marked pairs $(F,q)$, with success
defined by (6). Pass also to a limit $e$ of $k|\mathcal F|/n$.
We build nested unions to handle all subcubic sequences at once.

For each integer $i$ take a fixed finite tuple of subcubic words
whose union $V_i$ has limiting normalized size at least $u_*-1/i$.
Take cumulative unions $W_i=V_1\cup\cdots\cup V_i$ and pass to a
subsequence with all normalized sizes convergent. Their limits lie
in $[u_*-1/i,u_*]$. Choose $i(n)\to\infty$ slowly so that
$W=W_{i(n)}$ has normalized size tending to $u_*$. Any subcubic
word marks at most $o(n)$ pairs outside $W$. For each fixed $i$
the upper limit divided by $n$ is at most $u_*-(u_*-1/i)$ by
adjoining that word to the fixed tuple defining $W_i$.

If $u_*<e$, select one uncovered mark in each block with such a mark,
obtaining a positive density of blocks. For $k=1$ the empty word
marks everything. For $k>1$ remove each selected point from its block.
Any subcubic word missing the remainder either succeeds at its mark
or has $|w^{-1}F|<k$. Both exceptions have size $o(n)$ by construction
and (5). This gives (4) at size $k-1$, a contradiction. Hence $u_*=e$.
A fixed finite tuple now covers all but $\beta n$ marks, for each
fixed $\beta>0$. Using $\beta/2$ and pigeonholing the tuple proves 2.

**Minimum rank and simultaneous transversals.** On a further subsequence
let $\alpha_j$ be the limit of the minimum rank divided by $n$ within
$n^3/j$ letters. Put $\alpha=\sup_j\alpha_j$. Every subcubic word has
normalized lower limit at least $\alpha$. By a slow diagonal choice
there are subcubic words $a$ with $|Qa|=(\alpha+o(1))n$. Call any
such sequence minimizing. Condition (4) gives $\alpha>0$. Prepending
$a$ to each of the finitely many selectors preserves every successful
mark except $o(n)$ by (5), since $Qaw\subseteq Qw$. All the resulting
words are minimizing. This proves 3.

Here is a second application of finite unions. It identifies where the
selected points can live. Apply the construction to $E_n=Q$ and
$T(w)=Qaw$, retaining the cumulative union $W$ as a set $C\subseteq Q$.
It has the following properties, for all sequences of subcubic words $w$.

* $|Qaw\setminus C|=o(n)$. For every fixed $\xi>0$ a fixed finite
  union of minimizing images contained in $C$ eventually covers all
  but $\xi n$ of $C$.
* $|Cw\setminus C|=o(n)$. Also $|C\cap w^{-1}B|=o(n)$ whenever
  $|B|=o(n)$. Indeed on each of the finitely many covering images
  $P=Qat$ the loss $|P|-|Pw|$ is $o(n)$ by minimality. Thus
  $|P\cap w^{-1}B|\le |B|+o(n)$. Let $\xi$ tend to zero.
* Every minimizing image $P=Qv$ lies in $C$ up to $o(n)$ points,
  since $Qav\subseteq P$ has the same limiting density. Consequently
  all but $o(n)$ blocks of the least-size packing lie entirely in $C$,
  by 3 applied at arbitrarily small fixed tolerances.
* For every minimizing word $v$, every minimizing image $P$ meets
  all but $o(n)$ fibres of $v$ exactly once. The total number of
  missing fibres plus the total excess over one in occupied fibres is
  $|Qv|+|P|-2|Pv|=o(n)$. This works simultaneously for any fixed
  number of images and words. It applies also to $wv$ for every
  subcubic $w$.

Thus the common object is a family of images and partitions linked by
actual word composition. The error estimates hold for each sequence of
words. A union of a growing number of exceptional sets requires a
separate bound.

**Density bound.** For every minimizing $v$, all but $o(n)$ fibres of
$v$ contain at least $k$ points of $C$. Indeed a subfamily of smaller
fixed positive size after restriction to $C$ would satisfy (4). Indeed $Qaw$
lies in $C$ up to $o(n)$ points and hits all but $o(n)$ fibres by the
transversal identity. Empty intersections are negligible by the same
argument. Thus $k\alpha\le\lim |C|/n$. At equality, all but $o(n)$
restricted fibres have size exactly $k$, since the total deficit below
$k$ is $o(n)$. This applies to every subcubic precomposition of $v$.

### Composition on the minimizing images

The [return-monoid argument](../PROOF.md#direct-attack-rv26-vertical-radical--return-monoid-bridge)
uses an exact group on a minimal image. Here a related description is
available on the original time scale, with a quantified type of error.

Let $u,v$ be minimizing, and $t$ any subcubic word. Then $utv$ is
minimizing. Its image agrees with $Qv$ except on $o(n)$ points.
Its kernel on $C$ agrees with that of $u$ after deleting $o(n)$
inputs. Indeed $tv$ identifies at most $o(n)$ excess points of $Qu$,
so one can discard $o(n)$ points of $Qu$ and obtain an injection.
Their inverse image under $u$ in $C$ has size $o(n)$ by the second
property of $C$. This last step is sensitive to large fibres outside
the covered set.

For an explicit multiplication rule fix $A=Qa$. For each minimizing
$u$ choose a bijection $\iota_u$ between subsets of $A$ and $Qu$
missing $o(n)$ points on each side. For a transition between two
such images write
$$
  P_{u,t,v}=\iota_u\, (tv)|_{Qu}\,\iota_v^{-1}
$$
where restrictions and inverses are partial maps acting from the right.
Discard $o(n)$ arguments so that this is injective and complete it
arbitrarily to a permutation of $A$. For a fixed finite chain the
product of these permutations agrees, on all but $o(n)$ arguments,
with the original chain in the endpoint coordinates. Indeed each
permutation pulls the exceptional set at the next step back to a set
of the same size, so a union bound suffices. This controls fixed
products. It gives neither a word realizing each completed permutation
nor a bound for a growing number of factors.

<a id="weighted"></a>
## 2. One mass distribution for all tests

We combine the rank price with the concavity and design argument of
[PR 37](https://github.com/dongxuelian2/cerny-direct-attack/pull/37).

**Theorem 2.** A lower bound $R=\Omega(n^3)$ on a subsequence is equivalent to the following
on a subsequence. There exist constants $B,C_0,\rho,\tau>0$, a
nonnegative row $x$ of mass $n$, and a law on disjoint families
$\mathcal L$ of at least $\rho n$ sets of a common fixed size at most
$B$. Write $m_F=x(F)$ and $t_F(w)=xw(F)=x(w^{-1}F)$.

* In each family the members are fibres of one word $u$ and $Qu$
  is uncompressed through $\tau n^2$ letters. Each member satisfies
  $3/4\le m_F\le B$ and $|t_F(w)-m_F|<1/4$ for **all**
  $|w|\le\tau n^2$.
* For **every** word, including longer words,
  $$
  \mathbb E\sum_{F\in\mathcal L}
  \left({\bf1}_{w^{-1}F=\varnothing}+
        \frac{(t_F(w)-m_F)^2}{1+t_F(w)}\right)
  \le C_0 |w|/n^2 . \tag{7}
  $$

At a reset, the first term gives $R\ge(\rho n-1)n^2/C_0$.

### Proof of necessity

Use $f(t)=st/(s+t)$, $\Phi(y)=\sum_i f(y_i)$, and the optimization
$$
 \max_{x\ge0,\ \sum x_i=n}\min_u
 \{b\operatorname{rank}(u)+\Phi(xu)+\lambda |u|\}. \tag{8}
$$
For Theorem 2 take $s=B=\lceil8/\delta\rceil$, $b=1$,
$\lambda=8/(\delta n^2)$ and $R\ge\delta n^3$.
We give the calculus also for $b=0$, $s\ge1$ for use in Section 3.
Comparison with the empty word gives a finite cutoff $(1+b)n/\lambda$.
Compactness gives a maximizing $x$. Call minimizers there active.
In Theorem 2 every active word has length at most $\delta n^3/4$
and rank at least $\delta n$ by pair completion. Since $\Phi$ decreases
weakly under merging coordinates, appending $w$ loses at most
$\lambda|w|$ in the rank term.

Let $g_u$ be the gradient of $\Phi(xu)$ as a function of the input.
Finite minimax gives a law $\pi$ on active words with
$(z-x)\mathbb E_\pi g_u\le0$ for every nonnegative row $z$ of mass $n$.
Indeed use the game with entries $n(g_u)_i-xg_u$. A positive guarantee
by the row player would give a direction from $x$ toward $n$ times
that mixture increasing all active values. The remaining finitely many
words have positive slack.

The input gradient on $F$ equals $f'(m_F)$. We have
$f(m)+f'(m)(t-m)-f(t)=(t-m)^2/[(1+m/s)^2(s+t)]$.
Compare $wu$ with $u$ and use $z=xw$ in the gradient inequality:
$$
 \mathbb E_\pi\sum_{F\text{ fibre of }u}
 \left(b{\bf1}_{w^{-1}F=\varnothing}+
 \frac{(t_F(w)-m_F)^2}{(1+m_F/s)^2(s+t_F(w))}\right)
 \le\lambda|w|. \tag{9}
$$

**A common design.** For integer $H\ge1$ put
$z_w=(xw-x)/\sqrt{|w|}$ for $1\le|w|\le H$.
There exists a law $\nu$ on these words such that every column $c$
satisfies $\max_w|z_wc|^2\le n\mathbb E_\nu |z_wc|^2$.
On the row span maximize the determinant of
$G=\mathbb E_\nu z_w^{\mathsf T}z_w$. A basis gives positive determinant
in positive dimension $d$. Differentiating $\log\det G$ toward each
point mass gives $z_wG^{-1}z_w^{\mathsf T}\le d\le n$, and
Cauchy–Schwarz finishes. Dimension zero is immediate.

For $m_F\le8s$ put $M_F=\max_w |z_w{\bf1}_F|$, with the indicator
written as a column. Divide (9) by $|w|$ and average over $\nu$
independently of $u$. Since $t_F(w)\le8s+\sqrt H M_F$, each such
fibre contributes at least $M_F^2/[81n(9s+\sqrt H M_F)]$.
For $0<\gamma\le1/\sqrt H$ monotonicity gives
$$
 \mathbb E_\pi\#\{F:m_F\le8s,\ M_F\ge\gamma\}
 \le810ns\lambda/\gamma^2. \tag{10}
$$

For Theorem 2 set $H=\lfloor\tau n^2\rfloor$, $\gamma=1/(4\sqrt H)$.
Choose $\tau<\delta/8$ so small that
$810\cdot16\cdot8 B\tau/\delta<\delta/8$.
By (10) with probability at least $1/2$ at most $\delta n/4$ fibres
of mass at most $B$ fail the test. Size and mass above $B$ discard
at most another $\delta n/4$ in total. Every remaining fibre has
the required discrepancy bound, and receives a point of mass at
least one by a path of length at most $n-1$, proving $m_F\ge3/4$.

On this event choose the largest size class among the remaining
fibres, breaking ties by smaller size. One common size occurs with
probability at least $1/(2B)$ and can be fixed on a subsequence.
Condition on its event. We have $\rho=\delta/(2B)$, and (9) gives
(7) since $(1+m_F/B)^2(B+t)\le4B(1+t)$ and conditioning costs at
most $2B$. This proves Theorem 2. $\square$

**Finite consequence of (10).** Take $b=0$, $s=n/r$,
$\lambda=\gamma^2/(4096s^2)$. If every row of mass $n$ and every
word of rank at least $r$ give at least $r/4$ fibres with
$m_F\le8s$ and $M_F\ge\gamma$, then (10) forces an active word of
rank below $r$. Its length is at most $4096ns^2/\gamma^2$.
This is the rank lemma in the normalization used below.

### Simultaneous control on a prescribed shorter window

The expectation in (7) concerns one test at a time. The following
variant gives a **single realized partition** satisfying (4) together
with mass control on any prescribed $n\le H_n=o(n^2)$.

Keep $b=1$, $s=B$ and the price of Theorem 2, and multiply $\Phi$
in (8) by $\theta=\sqrt{H_n}/n$. The same length, rank and suffix
bounds hold. Every active word now satisfies, simultaneously for
all words,
$$
 D_{\mathcal F}(w)\le\lambda |w|+\theta n
$$
for the entire partition, by direct comparison with $wu$ and
$0\le\Phi\le n$. In (10) replace $\lambda$ by $\lambda/\theta$,
since the curvature term in (9) gains the factor $\theta$.
Taking $\gamma=\theta^{1/4}/\sqrt{H_n}$ leaves at most
$O_\delta(n\sqrt{\theta})=o(n)$ failures in expectation.
Choose one active word attaining this bound and select a positive
density of one common bounded size as before. Its fibres satisfy
(4) and
$$
 \max_{F,\ |w|\le H_n}|xw(F)-x(F)|\le\theta^{1/4}=o(1).
$$
The family and row may depend on the chosen window. This construction
links the two time scales without exchanging an average over partitions
with a maximum over words.

### A common antichain of inverse sets

There is a useful discrete consequence of the mass estimate. In Theorem 2,
thin each family to one interval of width $1/8$ for $m_F$ by taking
the most populated interval of a fixed grid on $[0,B]$. A positive
density survives, and (7) persists because its terms are nonnegative.
The same thinning applies to the single partition on the prescribed
window. In either case let $H$ be the window length and take $n$
large enough that the discrepancy is below $1/4$. We may prescribe
$H_n\ge 2n$ in the shorter-window version.

For $h\le H-n$ put
$$
 \mathcal U_h=\{w^{-1}F: |w|\le h,\ F\text{ retained}\}.
$$
All these sets are nonempty and the distinct members form an antichain.
Indeed suppose $U=v^{-1}F\subsetneq w^{-1}G=V$. Route a point of
$x$-mass at least one to $V\setminus U$ by a word $p$ of length at
most $n-1$. Then
$$
 1\le xp(V)-xp(U)=xpw(G)-xpv(F)<1/8+2/4,
$$
a contradiction. Nonemptiness follows from $m_F\ge3/4$ and the
discrepancy bound. More generally for any $U,V\in\mathcal U_h$ and
$|t|+h\le H-n$ one has the implication
$$
 Ut\subseteq V \quad\Longrightarrow\quad t^{-1}V=U. \tag{12}
$$
Indeed $U\subseteq t^{-1}V$ and both sets belong to the larger family.
This conclusion prices mixed words, including the cost of entering
the inverse family.

In particular if $t$ is constant on $U$ and $|t|+h+2n\le H$, then
the full fibre of $t$ at that value is exactly $U$. Route the value
into a retained set $F$ by a word $p$ of length at most $n-1$ and
apply (12) to $tp$ and $V=F$. If $U=\{q\}$, this forbids every
merger involving $q$ in that time range. Also every word of length
at most $H-h$ has $q$ in its image, by nonemptiness applied to the
corresponding longer inverse set. Thus a singleton in this family
simultaneously incurs the avoidance and compress-with-another
obstructions of [Szykuła, Sections 2.2–2.3](https://arxiv.org/abs/2608.24245).

For the shorter window there is also a quantitative integer test.
Write $\theta=\sqrt{H_n}/n$ as above. If
$$
 b=\sum_i c_i({\bf1}_{v_i^{-1}F_i}-{\bf1}_{w_i^{-1}F_i})
 \ge0,\qquad b\ne0
$$
with integer coefficients and both word lengths at most $H_n-n$,
then $\sum_i|c_i|\ge1/(2\theta^{1/4})$. Route mass at least one to
a positive entry of $b$ and apply the discrepancy bound to each
pair. This is the positive-column test of PR 37 on the same partition
as (4).

Consequently, for any prescribed $2n\le H_n=o(n^2)$, one may require
(4), the common antichain, (12) and the integer test together in the
equivalence of Theorem 1, after allowing a new fixed block size.
Sufficiency of these conditions for cubic delay follows from (4)
alone. The least size used in Section 1 is minimized over (4) alone.

<a id="returns"></a>
## 3. Counting inverse sets under random returns

A return on $A\subseteq Q$ is a word $h$ with $Ah\subseteq A$.
For each ordered pair $p,q\in A$ allow a different law on returns with
$ph=q$ and $|h|\le d$, where $d\ge1$. Write $\epsilon$ for a common upper
bound on
$$
\Pr(z\notin Ah)\qquad(p,q,z\in A).
$$
The law for $p,q$ must work simultaneously for all $z$.

**Theorem 3.** Suppose $A=Qv$ and $\ell=|v|$. For $2\le r\le n$ set
$s=n/r$, $K=\lceil 8s\rceil+2$. If $\epsilon\le 1/(1000K^3)$, then
$$
\operatorname{rt}\ \le
O\bigl(ns^2(\ell+n+dK^3\log n)\bigr)+(r-2)\binom n2 .
$$
For $\epsilon=0$ the exponent of $K$ inside the parentheses drops to two.
All constants are absolute. Thus $\ell=o(n^2)$, $d\log n=o(n^2)$ and
$\epsilon=o(1)$ suffice for a subcubic bound, by first taking $r=\lceil
\alpha n\rceil$ at fixed $0<\alpha<1$ and then letting $\alpha$ tend to zero.
When the permutation letters generate a transitive group, take $A=Q$,
$d=n-1$, $\epsilon=0$ and $r=\lceil n^{4/5}(\log n)^{1/5}\rceil$
for large $n$. This gives $O(n^{14/5}(\log n)^{1/5})$ with arbitrary
other letters. With the additional hypothesis that every letter has
rank at least $n-1$, [Zhu](https://arxiv.org/abs/2407.08135) gives
the stronger quadratic bound $2n^2-7n+7$.

### Counting restricted inverse sets

Write $m=|A|$, $U_w=A\cap w^{-1}F$ for a fixed nonempty proper set $F$.
Let $\eta=1/(100K)$, $J=\lceil 400 K^2\log n\rceil$ and $L=Jd$.
For a nonnegative row $x$ of mass $n$ let $y=xv$, supported on $A$, and
$c=x(F)\le8s$. Suppose that
$$
|xw(F)-c|<1/8\quad (|w|\le H),\qquad
H=\begin{cases}
\ell+n+2L&\epsilon=0,\\
\ell+n+(2K+2)L&\epsilon>0.
\end{cases}
$$
In particular $|y(U_w)-c|<1/8$ for $|w|\le H-\ell$.

Consider nested families $\mathcal H_i$ of distinct $j$-sets in $A$,
$1\le j\le K$, indexed by $0\le i\le J$, starting nonempty.
Let $M_i$ denote maximum vertex degree. Some $i<J$ has
$M_{i+1}\le(1+\eta)M_i$, since $1\le M_0\le M_J\le n^K$
and $(1+\eta)^J>n^K$.
Suppose that for each $p$ we can transport the edges at a maximum-degree
vertex $q$ at time $i$ to distinct edges at $p$ at time $i+1$, losing at
most a fraction $\eta$. Then minimum degree at time $i+1$ is at least
$(1-\eta)M_i$. Summing $y_z$ times the degree of $z$ and dividing by
the edge count gives
$$
(1-2\eta) jn/m\ \le
\operatorname{avg}_{U\in\mathcal H_{i+1}}y(U)
\ \le\ (1+3\eta)jn/m. \tag{11}
$$

First take all $j$-subsets of $U_w$ for $|w|\le t+id$, starting from
any occurrence of size at least $j$ by time $t$, where $t+L\le H-\ell$.
For a random return taking $p$ to $q$, an edge at $q$ is covered by
$Ah$ with probability at least $1-j\epsilon$. In that event lift each
vertex to one preimage in $A$, choosing $p$ over $q$. The resulting set
lies in $U_{hw}$, and applying $h$ recovers the original edge. A single
return works for at least the expected number of edges. This proves
the transport assertion. At $j=K$, (11) contradicts the upper bound
$c+1/8$ on every such mass, since $(1-2\eta)K>8s+1/8$.
Consequently $k(t)=\max_{|w|\le t}|U_w|$ is less than $K$ through
$H-\ell-L$. Strong connectivity gives $k(n)\ge1$.

For $\epsilon>0$, choose $t=n+2iL$, $0\le i<K$, with
$k(t)=k(t+2L)=k$. Such an index exists by monotonicity and the bound
$k(n+2KL)<K$.
Apply the preceding subset argument at $j=k$ starting at $t$.
Positive minimum degree gives, for every $z\in A$, a $k$-set
$B_z=U_w$ containing $z$ with $|w|\le t+L$, since every such subset
already has maximum size.
For any of the prescribed laws and fixed $z$, if $Ah$ covers $B_z$
and $z$ has two preimages in $A$, then $|U_{hw}|\ge k+1$,
contrary to $k(t+2L)=k$. Therefore
$$
\Pr(|A\cap h^{-1}\{z\}|\ne1)\le (K+1)\epsilon .
$$
For $\epsilon=0$ this conclusion holds directly since a surjective
return on $A$ is a permutation.

Now fix any positive size $j$ occurring by time $n$.
Use the families of **whole** sets $U_w$ of size $j$ with
$|w|\le n+id$. Each edge at $q$ lifts exactly to a $j$-set at $p$
except with probability at most $j(K+1)\epsilon\le\eta$.
Distinct successful lifts are distinct since their images recover
the original sets. Applying (11) gives
$$
|cm/n-j|\le 1/8+3\eta K<1/4 .
$$
The same bound holds for size zero if it occurs, by the mass test.
Thus $|U_w|$ is constant for $|w|\le n$.

For completeness let $b$ be the indicator column of $F$ and $M_w$
the transition matrix. The spans of $M_w b-b$ through lengths
$0,1,\ldots,n$ lie in the hyperplane orthogonal to the indicator of
$A$. Two successive spans agree. The identity
$M_{aw}b-b=M_a(M_wb-b)+(M_ab-b)$ extends the equality of counts to
all lengths. Resetting and routing the reset state into and outside
$F$ gives both $m$ and zero, a contradiction.

### Conversion to a reset bound

Use the finite consequence of (10).
Its input here is $\gamma=1/(8\sqrt H)$. For every word of rank at
least $r$, at most $r/8$ fibres have $x$-mass greater than $8s$.
All remaining fibres pass the discrepancy test just proved.
The lemma gives a word of rank below $r$ within
$4096ns^2/\gamma^2$ letters. Each remaining drop costs at most
$\binom n2$ by a shortest path of unordered pairs.

<a id="tests"></a>
## 4. Tests from earlier obstructions

### When a count depends on the presentation

Let $\mathcal B$ have state set $X$ and letters $f$. Take two copies
and letters $(f,i)$ sending $(p,j)$ to $(pf,i)$ for $i=0,1$.
For $|X|\ge2$ the reset length is exactly the base reset length:
projection gives one inequality and every lift of a nonempty reset
gives the other. Every nonempty word loses at least half the states.
For any disjoint family $F_i\subset X$ the blocks $F_i\times\{0,1\}$
have **exactly the same** $D$ for every lifted word. Single-layer
copies of the blocks can all disappear in one step. Thus taking
preimages of a packing under a quotient retains the gain function
even when total corank changes by a linear amount. This is the
layer test of [PR 34](https://github.com/dongxuelian2/cerny-direct-attack/pull/34)
in the variables of Theorem 1.

The converse direction for (4) also holds for this lift. If a positive
density of disjoint bounded blocks survives in the lift, project each
block onto $X$. Each point lies in at most two projected blocks, so
a greedy selection keeps a disjoint subfamily of at least a
$1/(k+1)$ fraction for original size $k$. A word missing a projected
block misses the original block under every lift. Group by projected
size. Thus the existence of an obstruction survives in both directions.

### What the fixed-size tests see

In the [adjacent-swap example](../PROOF.md#direct-attack-e2-corank-prefix--refutation-and-fast-sweeps)
take the fold $0\mapsto1$ and all adjacent transpositions. The cost of
corank $j$ is $j(j+3)/2-1$ for $j\ge1$. This rules out a linear
budget for a linear initial loss. Yet every prescribed $k$-set,
$k<n$, is avoidable in at most $k(n+1)$ steps. To create $k$ holes,
move the holes successively away from $0,1$ as in the corank
construction, then use adjacent swaps to move the resulting holes
to the prescribed positions. The latter costs at most $k(n-k)$ by
matching the two sorted lists. The total is at most $k(n+1)$.
For fixed $k$, missing even one block in that many steps contradicts
(2). The active pair count and the cost of a linear corank prefix
lose this information.

In the band example of PR 34 the letter $a$ is a full cycle, $b$
folds the last state to zero, and $u$ reduces modulo $m$ on $3m$
states. Its auxiliary dense graph admits large independent sets and
small leakage. The actual collection of inverse sets passes Theorem 3
with $d=3m-1$ and $\epsilon=0$ using just $a$. The same test works
for the doubleton family of that PR. Here $u$ reduces modulo $m$ on
$2m$ points and $h$ increments with $2m-1$ sent to $1$.
On $A=Qu$, $hu$ is a full cycle. One can take $d=2(m-1)$.
Thus this family supplies a test for working on an image even when
the congruence generated by the fibres is universal.

### Simultaneity and cost

The [union calculation](../PROOF.md#direct-attack-union-defect-accounting)
distinguishes losses from omitted overlap and losses from unattainable
subsets. For example take $a=(2,0,0,1)$ in zero-based image notation.
Then $a^2=(0,2,2,0)$. For $S=\{0,3\}$, $T=\{2,3\}$ the inverse of
the union grows by one while the individual sizes stay fixed because the
overlap $\{3\}$ disappears. Theorem 1 uses disjoint inverse sets,
for which this overlap term vanishes identically. The first-appearance
table in [Problem 4](../PROOF.md#problem4-arrival-cutoff) tracks
simultaneous occupancy of a pair. The quantity $D$ counts simultaneous
failures of occupancy across an entire family.

The [six-state history](../PROOF.md#direct-attack-fh1-global-shortcut-labels)
has forced maps sending $S_{11}$ into $S_8$ by two letters. The
inequality $11\le 8+2$ fails despite the individual power tests.
This is why (3) tests every mixed word. The
[weak stationary example](../PROOF.md#direct-attack-weak-stationary-linear-cost-counterfamily)
has reset length $n$ but minimum maximum support cost
$\lceil3n/2\rceil-1$ for a stationary mixture with positive singular
mass. The laws of Theorem 3 may depend on the prescribed transition.
Their costs enter the budget explicitly.

### How strong is the return requirement?

* For every ordered pair of distinct points let a letter move just
  the first point to the second. For $p\ne q$ first move $p$ to $q$,
  then move a uniformly chosen $z\notin\{p,q\}$ to $p$.
  The only hole is $z$. For $p=q$ use the empty word.
  Thus $d=2$, $\epsilon=1/(n-2)$ on $Q$ for $n\ge3$, even though
  every nonempty word is singular.
* On the chain $0,\ldots,n-1$ take the capped increment and the
  floored decrement. This strongly connected automaton resets in at
  most $n-1$ steps. On any image $A$ of size at least two, every
  return sending $\min A$ to $\max A$ is constant on $A$ by
  monotonicity. Here $\epsilon=1$ is forced. The example isolates the
  role of the alternative of cheap compression.

<a id="target"></a>
## 5. The remaining inequality

For every fixed $k$ and $a>0$, prove that for every disjoint family
of at least $an$ sets of size $k$ there exists a word with
$$
 n^2 D_{\mathcal F}(w)/|w|\longrightarrow\infty
$$
uniformly over the automata and families as $n$ grows. By Theorem 1
this suffices and is necessary. Equivalently for each $k,a$ one may
seek a positive fraction of blocks avoided by one word of length
$o(n^3)$ along a subsequence of every proposed obstruction, by (4).

The outstanding case has simultaneous transversals up to $o(n)$
exceptions on minimizing images. At the least size, boundedly many
images can select almost all marks. Neither estimate prices the
individual exceptions on the $n^2$ scale. In particular a bound
$|A\setminus Ah|=o(n)$ controls the sum of the omission probabilities
for a fixed law. The lifting step of Theorem 3 needs small omission
probability on each vertex of edges at a prescribed destination.
A single repeatedly missed vertex can belong to all those edges.
