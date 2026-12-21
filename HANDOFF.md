# Research handoff for the subcubic reset problem

The target is $R_n=o(n^3)$ for the largest reset threshold of a
complete synchronizing automaton with $n$ states and arbitrary finite
alphabet. The strongest general bound in this working copy is
[Theorem XVII](PROOF.md#global-doubling-coefficient),
$$
                     \limsup_{n\to\infty}R_n/n^3<111/1000 .
$$
This is a proof draft with a rational calculation on a compact
parameter range. Independent mathematical review is the next
validation step. The open problem is to force the limiting ratio
to be zero.

**Where to resume.** Start with the [pair orbit proof](#pair-orbits-and-individual-selection)
and [Theorem LXXIII](PROOF.md#global-conditional-spreading).
On a putative cubic family there is a protected point reached
by a word $v$ of length at most $n^{2-\xi}$. For bounded targets,
one can prescribe the output of one input while simultaneously
excluding $h$ other inputs from the target at cost
$O(h^2(n+|v|))$, provided each stays separate from the first
input through that budget. This forces polynomially many
exceptions in a calibrated row that is almost integral elsewhere.
The central remaining estimate is the size of this exceptional
set relative to the cost of creating the protected point.
The [research priorities](#the-next-research-tasks) give the
estimates to improve.

The main result on the exponent is the proof draft of
[Theorems XLI and XLII](PROOF.md#global-few-cycle-power).
For every fixed $k$ and $\eta>0$, a single word of length
at most $n^{1-\eta}$ with at most $k$ directed cycles gives
$\operatorname{rt}\le n^{3-\epsilon(k,\eta)}$ for all large $n$.
All common divisors, trees and other letters are allowed.
The proof also works for $k^2\log(2k)=o(\log\log n)$ with
the current exponent in (Z1)–(Z2). This resolves the
fixed-cycle question posed in the earlier handoff.
[Theorem L](PROOF.md#global-exceptional-cycles) also allows
arbitrarily many other cycles on at most $n^{1-\eta}$ points
off one cycle. For general automata begin with
[pair orbits](#pair-orbits-and-individual-selection), the
[integer ratios](#integer-ratios-and-the-length-of-a-constant-interval),
the [two orders of extension](#two-consequences-of-protection-of-an-output)
and [the obstruction for one row](#a-test-for-a-single-row).

For work on the exponent go straight to
[the proof for arbitrary fixed cycle count](#the-proof-for-arbitrary-fixed-cycle-count)
and [the next research tasks](#the-next-research-tasks).
The only earlier results needed there are the incidence lemma,
(K1) and (Q1). The numerical coefficient and the earlier
cycle proofs are independent lines of work.

For the numerical bound read [the notation](#notation) and
[the current proof](#the-current-proof). All proofs live
in [PROOF.md](PROOF.md). The earlier
[manuscript](papers/reset-bound/main.tex) uses the coefficient
$5786025327509/48000000000000$ from
[Theorem 10](PROOF.md#global-mixing-coefficient). The later results
are in the research body and the checker linked below.

The parent of this research update was main at
[06665e1](https://github.com/dongxuelian2/cerny-direct-attack/commit/06665e148f678b758232432b99f60f367c7b9801).
The research update consists of this file, the research body,
[check_kernel_bound.py](scripts/direct_attack/check_kernel_bound.py)
and [check_count_transport.py](scripts/direct_attack/check_count_transport.py).
Use the revision containing all four files when resuming.

## Notation

Use right actions and count original letters. A unique sink component
can be reached in at most $n(n-1)$ letters. Hence work on strongly
connected sequences, passing to subsequences for the stated limits.

| Symbol | Meaning |
|---|---|
| $\mu(x,y),\tau(S)$ | Shortest merger of two states, and shortest strict size decrease of $S$ |
| $E_i,G_i$ | Simple graph of pairs with $\mu\le i$, and its complement |
| $D(L),d(t)$ | Maximum defect within $L$ letters, and the limiting value of $D(\lfloor tn^2\rfloor)/n$ |
| $c,m,A$ | $c=d(0+)$, $m=1-c$, $A=Qv$ with $|v|=o(n^2)$ and $|A|/n\to m$ |
| $H_t,f(t)$ | $E_{\lfloor tn^2\rfloor}[A]$ and the common limiting degree divided by $n$ at regular times |
| $b_*$ | Infimum over fixed $i$ of the limiting minimum rank density within $in$ letters |
| $\alpha$ | Minimum limiting rank density attainable in $o(n^3)$ letters on the extracted sequence |
| $\kappa_j$ | First positive limiting density of distinct ordered $j$-tuples of $A$ merged by one word of length $\le tn^2$ |
| $\kappa,k,D_*$ | $\kappa=\kappa_2\le k=c^2/2$ and $D_*=\sup_j(\kappa_{j+1}-\kappa_j)$ |
| $L(s)$ in Theorem XV | Limiting minimum cost in units of $n^3$ to attain rank density $\le s$ |

The three ranks satisfy $\alpha\le m\le b_*$. A word attaining
$\alpha$ can have length much larger than $n^2$. In Theorem VIII
the scalar $L$ denotes $\kappa_3$. In Lemma 9 the symbol $T$
denotes a different threshold based on independent sets.
All statements about fixed powers take the tuple size fixed before
the limit in $n$.

## The current proof

### 1. Stable images and the first positive density

[Theorems 3 and 4](PROOF.md#global-skew-closure) bound the cost of
compressing a set of limiting density $s$ by $G_c(s)n^2+o(n^2)$.
The closure argument recovers pair functionals from slow edges,
counts reachable fast edges through the dimension of the relations,
and uses the last distinct pairs on a shortest merger. In (T2)
the same two counts on a slow pair from $A$ give $t\le J_c(f(t))$
when $f(t)<m$. In particular $\kappa\le c^2/2$.

The [multiscale matching theorem](PROOF.md#direct-attack-multiscale-merge-graphs)
shows that $\kappa=0$ suffices for subcubic reset. A cubic example
must have $0<c<1$, $\alpha>0$ and $\kappa>0$. In this case there
is a fixed initial interval on which $H_t$ has $o(n^2)$ edges
while the whole pair graph has at least $\lfloor tn^2\rfloor$ fast
edges. They can occur outside $A$ or in different images.

At a regular time, every return $uv$ with $|u|<n$ preserves every
row of the adjacency matrix of $H_t$ up to $o(n)$ entries, uniformly.
Such returns are transitive. An exact nontrivial partition permuted
by all of them is impossible by the span argument of (S5).
[Theorem 8](PROOF.md#global-pollard) uses these facts, extremal
intersections and spectral truncation to give, for sizes $xn,yn$
up to lower-order terms and ordered incidences $e$,
$$
       \liminf e(U,V)/n^2\ge p(x+y+f-m-p),
                    \qquad 0\le p\le\min(x,y,f).
$$
The internal maximum degree bound is $P_m$ in (M4).

### 2. Inverse sets and the case of large $\alpha$

[Proposition I](PROOF.md#global-inverse-mass) uses concave
optimization, a gradient distribution and a determinant-maximizing
design to obtain almost $\alpha n$ disjoint small targets. Every
short inverse is nonempty, with a common antichain when the target
masses are in one sufficiently narrow interval.

A selector for $F$ is a word $v$ with $Qv\cap F=\{p\}$. Route $p$
to a preimage of a specified point in a word image, then prepend
the selector and the route. Every inverse test containing that
point restricts to the singleton there. [Propositions II and III](PROOF.md#global-inverse-elimination)
use the resulting cancellations in a minimal inconsistent system
of counting equations. With a selector of length $O(n)$ a graph
of cheaply mergeable pairs retains a linear component even after
arbitrary deletion of a small linear number of vertices.

[Theorem IV](PROOF.md#global-inverse-jump) colours by finitely many
sampled adjacency entries. A nonconstant degree profile at a regular
time would give small colour classes and $o(n)$ crossing edges after
degree reduction. The preceding component bound forbids this.
Hence a linear selector gives $f(t)\in\{0,m\}$ and coefficient
at most $2/27$. In the other case a linear-length image of size
below $2\alpha n$ would select one of the disjoint targets.
This proves $2\alpha\le b_*$. The
[second stable image](PROOF.md#global-linear-stable-image) also
bounds $\kappa$ by $(1-b_*)^2/2$ if $b_*<2m$, and by $1/2-m$
otherwise.

### 3. The new use of a minimizing partition

Fix a subcubic word $V$ attaining $\alpha$ and partition $A$ by
its fibres. Every subcubic image contained in $A$ hits all but
$o(n)$ cells, by appending $V$. This holds for each choice of word
within a common subcubic budget.

[Proposition V](PROOF.md#global-tuple-gaps) uses a gap after the
$j$-th threshold to choose a simultaneous $j$-tuple with $o(n)$
extensions. Its merger, a short route and an existing suffix of
cost $l n^2$ preserve any prescribed point of the current image
while removing almost all its neighbours at time $h$, whenever
$l+h<\kappa_{j+1}-\kappa_j$. A cell hit only once must keep its
point apart from $o(n)$ exceptions. Thus on an image of density
$b<2\alpha$, a positive $f(h)$ in this range satisfies
$2\alpha+f(h)\le m$. In particular $\alpha>m/2$ gives
$D_*=\kappa$, and otherwise $D_*\le l+G_c(\alpha)$ when $b<2\alpha$.

[Lemma VI and Theorem VII](PROOF.md#global-kernel-averaging) turn
the small cells into a lower bound on degree distributions.
Minimize a squared norm over averages of translates of a continuous
function of a degree. A midpoint argument gives approximate
invariance in mean square. The polynomial kernels $K_r K_r^*$
turn this into uniform invariance, so the average is asymptotically
constant. A cell all of whose points have high degree forces at
least one high-degree point in each translated image. Count the
complement by a union bound on the points of small cells.
For $m/3<\alpha\le m/2$, put $\rho=(3\alpha-m)/m$. Every subcubic
image $Y\subseteq A$ then has
$$
       e(Y,Y)/n^2\ge \rho^2 f^2-o(1),\qquad
       \Delta(H_h[Y])/n\ge \rho f^2/m-o(1).
$$

### 4. The bound below one ninth

[Theorem VIII](PROOF.md#global-kernel-coefficient) integrates the
rank gaps only up to $\alpha$. The cases $\alpha\le m/3$,
$\alpha>m/2$ and $c\ge1/5$ follow from explicit integrals and the
earlier structural bounds. In the remaining range normalize
$a=\alpha/m$ and put $L=\kappa_3$. Removing neighbours using the gap
after $\kappa_2$ with $F_i=2(L-(i+2)k)_+$ and
$B_0=1,\ B_i=B_{i-1}-P_1(B_{i-1},F_i)$ gives
$$
   B_i\ge a,\qquad
   4\rho(L-(i+3)k)_+^3\le3k(B_i-a).
$$
The cubic inequality counts all subsequent steps by an integral.
The first time $B_i<2a$, use $\kappa_4\le L+ik+g$ from (T18).
The range $0<c\le0.0003$ is analytic. The remaining three-parameter
calculation uses exact rational numbers and at most five explicit
updates per box. The strict inequality for the limsup follows by
excluding a sequence attaining a limit at least $1/9$.

### 5. A comparison between two time budgets

[Theorem XVI](PROOF.md#global-two-times) uses the maximum slow
clique density $\omega(t)$ on the full automaton. Choose minimum
images at $x$ and $\ell$ in units of $n^2$, with $x,\ell,x+\ell$
regular for $d$. Put $b=1-d(x)$ and $e=d(x+\ell)-d(\ell)$.
When $e$ is small, Theorem 3 forces many fast neighbours in an
image near time $\ell$. A route followed by the word for that
image transfers these neighbours to each point of the image at
$x$, losing at most $(e+o(1))n$. Sampling translates of a maximum
slow clique and applying Hajnal's inequality gives (W1), which
bounds the excess $(\omega(t+x)-b/2)_+$ by a difference in time.
Integrating makes this difference cost at most the width $x$
times a height bound. A second integration over rank gaps gives
(W3).

[Theorem XVII](PROOF.md#global-doubling-coefficient) applies this
to exclude a limit at least $0.111$. On $0.0015\le c\le1/5$
the same exact box calculation uses eight removal steps and the
additional margin $1/9000$. For smaller $c$ a proposed example
would have $\alpha>0.332$, $d(t)<0.668$ and $\kappa_3>0.066$.
Eight applications of (T18) give $d(\ell_0)>0.499$ at a regular
time near $0.000009$. Five applications of (W3) with $x=\ell$
give lower bounds $0.549,0.594,0.632,0.662,0.671$ at successive
doublings. The last contradicts the upper bound.

## Additional structural results

- [Theorem IX](PROOF.md#global-persistent-mass) supplies the
  selector alternative when a linear-length fibre retains a fixed
  positive mass under every short prefix and each output mass stays
  bounded. Maximize the number of disjoint pullbacks of that fibre
  inside one subquadratic fibre. A strict extra inclusion would
  create one more disjoint pullback. The maximizing word can be
  subquadratic because each actual elimination still uses the
  original linear word.
- [Lemma X and Theorem XI](PROOF.md#global-dfs-communication)
  give a set of ordered pairs of $A$ with only $o(n)$ exceptions
  per row and column, all mutually reachable in $o(n^2)$ letters,
  under the selector hypothesis. The row argument works for directed
  reachability. A depth-first search stack upgrades short paths
  between any two dense sets to uniform short paths between almost
  all vertices. All distances count original letters.
- [Propositions XII and XIII](PROOF.md#global-bounded-incidence)
  choose $z$ minimizing $|Qz|+K|z|/n$ and obtain bounded degree
  for the full fast graph at a fixed positive time on $Y=Qz$.
  All projected inverse tests have bounded size and each point
  belongs to boundedly many. The component bound persists. One
  can enlarge a set passing the tests by one point with a linear
  reduction of the testing window.
- [Theorem XIV](PROOF.md#global-finite-powers) gives the same
  positive-density transfer on each fixed power and a zero or full
  limiting merger density in the selector case. The individual
  path bound in Theorem XI uses the quadratic size of the pair graph.
- [Theorem XV](PROOF.md#global-rank-interpolation) uses the whole
  fibre histogram of any subcubic word $W$. At ranks where $L$
  is strictly decreasing on the left, an optimal image loses
  $o(n)$ points under every subcubic continuation. This gives a
  partial transversal. If $\nu_r n$ counts the size-$r$ cells to
  leading order, put $\Phi_W(x)=\sum_r\nu_r\min(1,rx/m)$.
  Then $-L'(s)\le G_c(\Phi_W^{-1}(s))$ almost everywhere, with
  the leftmost inverse. This allows direct use of large fibres.

## Shared labels and the current research priority

The question suggested by [Arithmetic tensor geometry](https://github.com/openai/math/tree/main/preprints/Arithmetic-tensor-geometry-December-11-2026)
is how to count information needed jointly at many cuts. In the
automaton a common suffix word specifies one inverse column, read
after many prefixes. Our results use direct linear algebra over
each field. The numerical coefficient above uses a separate proof.

- [Lemma XVIII](PROOF.md#global-joint-readings) produces one set
  of $o(n^2)$ fast pairs covering every subquadratic image of $A$
  after excluding $o(n)$ points in each image. In the bounded
  degree case of (U3) even $o(n)$ exceptional **edges** suffice
  per image, throughout a fixed quadratic time window. The
  elementary example following (J1) explains why one exceptional
  edge per image can still carry the whole long trajectory.
- [Lemma XIX](PROOF.md#global-erasure-relations) works under the
  linear selector hypothesis. Take $Y$ as in (U3). Represent
  each projected test $U$ by a basis vector $e_U$. Quotient out
  a relation with zero incidence if it splits into small pieces
  whose incidence errors are all supported on the same small
  set $W$ of points. Use actual prefixes to isolate the points
  of $W$. Their coefficients cancel, and (I4) shows that the
  total coefficient of each remaining piece is zero. Thus the
  resulting vector still recovers both the incidence column and
  the total coefficient, two genuinely distinct readings.
- [Theorem XX](PROOF.md#global-joint-rank) stores all these
  readings across every pair of short prefix and suffix words
  in a matrix of rank $O(n)$. Cover the images up to a small
  fraction by finitely many of them. Each inverse column is
  sparse on this union. Random restriction bounds the dimension
  modulo small linear relations. Use the preceding quotient to
  handle the coordinates outside the union.
- [Corollary XXI](PROOF.md#global-joint-representation) realizes
  the matrix by letter operators in dimension $O(n)$ on any
  field. The true inverse incidence is recovered at every
  length. The quotient labels are recovered through a fixed
  quadratic budget. Their total has to extend as an invariant
  functional. At a reset outside $P$ the actual column vanishes
  and the invariant functional still has value one.

- [Theorem XXII](PROOF.md#global-persistent-readings) minimizes
  the number of points plus the number of distinct remaining
  tests plus $C|d|/n$ on words containing a fixed factor. Both
  counts decrease under two-sided extension. Along any one word
  $w$, all but $O(|w|/n)$ initial points keep every incident test
  at **all** cuts simultaneously. A point with two incident tests
  sent to $p$ at a cut ending in the selector must be exceptional.
  The exceptional set can depend on $w$.

## Integer cancellation

[Theorem XXIII](PROOF.md#global-cyclic-cancellation) gives
$$
     \operatorname{rt}=O\!\left(n^3(d^3\log^2(2n)/n)^{1/29}\right)
$$
if one word $g$ of length at most $d$ has at most two cycles.
This includes nonpermutations. Only the incidence lemma and the
optimization and design argument of Proposition I precede the
proof. The inspiration from
[simultaneous adelic comparison](https://github.com/openai/math/tree/main/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026)
is to use real estimates and integrality on the same operator.
The actual proof is elementary.

1. Write $S=n^3/\operatorname{rt}$. Failure of the bound gives
   $S^{29}d^3\log^2(2n)=o(n)$. Use (K1) to extract a target $F$
   of size and mass at most $8S$, with discrepancy at most
   $200S^{3/2}\sqrt{|w|}/n$ over the indicated window. Apply
   $g^n$, average over powers of $g$, normalize and obtain the
   row $\mathbf1_H+\beta\mathbf1_L$ on cycles of sizes $h,l$.
   All words below are measured in original letters.
2. The two count differences through length $n$ span a space
   containing $(h,l)$. An integer determinant makes
   $\beta=O(S^{5/2}\sqrt{d/n})$. A test with changed $H$ count
   then has at least $1/(2\beta)$ hits on $L$. Average after
   any short word preserving the cycles and use that same test
   to bound the number of $H$ inputs reaching $L$ by $O(\beta l)$.
3. Send the largest part of those hits at a common target to
   $H$. Alternate this word with independent rotations. After
   the first entry to $H$, the next rotation and the bound of
   step 2 apply to the entire remaining word, avoiding an
   accumulated leakage error. Some realization $v$ leaves only
   an $O(\beta l/h)$ fraction of the $L$ inputs in $L$.
4. For each test $u_w$ restricted to the cyclic points track
   $(u_w,1)$. The operator $D$ in (K7) cancels $H$ exactly by
   cyclic convolution. Its lift multiplies the extra scalar by
   $m=|F\cap H|\ge1$ and subtracts the old column sum on $H$.
   On the remaining coordinates $D M_v$ has absolute entry sum
   at most $O(S^2\beta l)$. Three independent shifts between
   copies reduce the expected absolute sum of the whole integer
   matrix to less than one. Fix shifts giving the zero matrix.
5. Including the initial $D$, the output is
   $(0,m^4+\lambda u_w)$ with the **same row** for all $|w|\le n$.
   Its expression has coefficient norm $O(S^4)$, since each
   short test contains at most $8S+1$ heavy points. The discrepancy
   times this norm tends to zero. Hence the scalar is exactly
   zero. This would give a row with constant nonzero value on
   all the length-$n$ tests, contrary to the incidence lemma.

## Linear discrepancy and three cycles

The key new estimate is [Theorem XXVI](PROOF.md#global-moving-caps).
On a putative cubic sequence, partition the cyclic points of a
bounded word into its fixed number of cycles. Averaging costs
$O(n)$ original letters. There is one row $y$ of mass $n$
constant on each cycle and there are linearly many disjoint
targets $U=p^{-1}F$ of common mass $m\asymp1$. The word $p$
has length $O(n)$, $|F|=O(1)$, and uniformly
$$
                  |yw(U)-m|\le K(|w|+n)/n^2 .
$$
In particular the error through length $n$ is $O(1/n)$.

1. Optimize the truncation levels $\theta_j$ jointly with $y$.
   The objective (N2) averages the sum of masses truncated at
   each level less $B_j\theta_j$, with $B_j=jn/J$. Slopes
   from a common law of active affine pieces give both the
   first-order conditions on $y$ and the quantile conditions
   on the levels. The latter force positive mass on a linear
   number of small fibres.
2. The bounded number of cycle counts on each small fibre
   forces a jump in the expected mass histogram. Two prescribed
   quantiles strictly inside this jump have the same level but
   their slopes differ on a positive fraction of the fibres.
   The two tangent remainders together dominate an absolute
   value. A basis of maximum determinant costs one factor $n$
   and makes the estimates simultaneous for all words.
3. [Lemma XXVIII](PROOF.md#global-bounded-remainder) works
   with arbitrary automata. A calibrated row cannot consist
   of a fixed finite set of positive weights up to $o(1)$
   plus bounded residual mass, if $U$ can be sent to boundedly
   many points in $O(n)$ letters. Maximize the squared norm of
   the transported residual with a length penalty. In every
   subsequent test only boundedly many residual atoms matter.
   Each positive limiting atom occurs in an exact nonnegative
   sum from a finite list. Induction gives finite rounding
   and the incidence contradiction. For a single output
   [Lemma XXIX](PROOF.md#global-selector-remainder) works with
   any $o(n)$ residual mass. Theorem XXVII forces at least
   two densities to tend to zero.
4. [Lemma XXIV](PROOF.md#global-light-reading) and
   [Theorem XXV](PROOF.md#global-light-cancellation) treat
   the earlier square-root discrepancy with a single light
   cycle and linear-size heavy cycles. Three transports give
   finite readings on the light cycle. Independent count rows
   allow successive eliminations (L7). Bounded common divisors
   give a separate shift recurrence. The operation (L7) is
   also used in the three-cycle theorem.

[Theorem XXX](PROOF.md#global-three-cycles) splits the cycles
by $W_X(t)$, the largest number of inputs in $X$ sent to a
single point by one word of length at most $t$. On a further
subsequence $I$ consists of cycles with $W_X=n^{o(1)}$ at
**every** $n^{1+o(1)}$ budget. The cycles in $J$ have a common
positive power lower bound at some such budget. A cycle $H$
carrying at least $n/3$ mass belongs to $I$. The count-difference
span eliminates $J=\varnothing$.

- If $I=\{H\}$, random rotations and routes from the large
  fibres of cycles in $J$ send almost all inputs to $H$.
  The initial uniform row on $H$ controls leakage for the
  entire suffix after first entrance. Equation (P4) makes
  the entry sum contract by a power of $n$ on every remaining
  block. Boundedly many integral factors kill the whole
  matrix. This case works for any fixed number of other cycles.
- If $I=\{H,B\}$ and $J=\{L\}$, the linear discrepancy forces
  the density of $L$ below $n^{-1+o(1)}$ and some word of
  length $O(n)$ captures $n^{1-o(1)}$ inputs of $L$ at one point.
  Dependent counts on $H,B$ are proportional on all words.
  Absorb their densities on $H$ and use Lemma XXVIII.
  Otherwise (L7) kills $H,B$ with coefficient norm $n^{o(1)}$.
  A transport of length $n^{1+o(1)}$ makes the surviving
  $L$ mass polynomially small. A two-variable approximate
  system with small integer entries becomes exactly consistent
  by minors in (P6), contradicting the incidence lemma.

## Transport and repeated cancellation

The [suffix comparison](PROOF.md#global-suffix-domination) works
on **every** strongly connected complete automaton. For any two
nonnegative rows $|y|=n$, $|z|=B$ and $1\le T\le n$, it gives
coupled words $v,u$ of length at most $T(n-1)$ with $v$ a suffix
of $u$ and
$$
                        \mathbb E zv\le(2B/T)\mathbb E yu
$$
coordinate by coordinate. At step $i$ remove mass
$(1-1/n)^{i-1}$ from a largest remaining atom, route it to
the law $z/B$ and transport the remaining row by the same
averaged transition. At the end, each removed part contributes
a copy of $z$ moved by a suffix, with its known scalar multiplier.
A single suffix works for a fixed finite list of nonnegative
tests at the cost of the list size. For all tests simultaneously
the comparison holds in expectation.

For a bounded number of cycles, use [the density split](PROOF.md#global-density-split).
Let $l_i=|X_i|$ and define $a_i$ by the limiting exponent of
the maximum density $yw(X_i)/l_i$ attainable in $c n^2$
letters, first letting $n$ increase and then $c$ decrease to
zero. The density scale is $n^{-a_i}$ with $0\le a_i\le1$.
Set $I_0=\{i:a_i=0\}$, $J_0=\{i:a_i>0\}$, $a_*=\min_{J_0}a_i$,
$H=\bigcup_{I_0}X_i$, $L=\bigcup_{J_0}X_i$.
These sets use a different time scale from $I,J$ in Theorem XXX.

* On every specified subquadratic window, the number of hits
  on $X_i$ of any inverse test is at most $n^{a_i+o(1)}$.
  Route mass to the cycle and average it over rotations before
  applying the test. The suffix comparison gives (Q6), one
  $C$-preserving word $v$ of length $O(n^{2-\theta})$ with
  $|z|v(X_i)\le \|z\|_1 l_i n^{-1+\theta-a_i+o(1)}$ for every
  $i$. Here $|z|$ means the entrywise absolute value for a signed
  row. The word can depend on that row.
* Theorem XXXII forces $\sum_{i\in B}a_i\ge1$ on every row
  basis $B$ of the matrix of count differences, and $|I_0|\ge2$.
  [Theorem XXXIII](PROOF.md#global-weighted-cancellation)
  excludes full rank on $I_0$ on tests with a power saving in
  every $J_0$ count. It also excludes full rank through $n$
  if $\sum_{J_0} l_i n^{-a_i}\le n^{1/2-\eta}$ for fixed
  $\eta>0$.
* [Theorem XXXV](PROOF.md#global-phase-separation) forces
  $y(L)\ge n^\eta$ for some $\eta>0$, hence $|J_0|\ge2$.
  With subpower residual mass, (Q6) moves it, up to polynomially
  small error, to cycles of length $n^{1-o(1)}$ in $H$.
  Group periods whose gcd has exponent one. A shift by a random
  multiple of the group lcm isolates the reading of that group.
  Integer combinations of the fixed densities that are
  polynomially small are imposed as exact relations by Lemma
  XXXIV. For each group only $n^{o(1)}$ residues survive this
  step. Positivity allows truncation before summing over the
  period. Equation (R7) then makes the exact mean a linear
  combination of the count rows, contradicting incidence.

### The power saving

[Theorem XXXVI](PROOF.md#global-iterated-isolation) handles
residual mass up to $n^{1-a_*+o(1)}$. The key is the invariant
(R10). On the current window, an unknown signed row $z$ on
$L$ satisfies
$$
             z u_w=M+\beta^{\mathsf T}A u_w+O(n^{-\delta}).
$$
Here $M$ is a nonzero integer, $\beta$ contains one and the
normalized initial densities on $H$, and $A$ is integral with
$A u_w$ of subpower size. Initially use $z=y|_L/m$.

1. Apply (Q6) to the absolute values of $z$. For $Z=zv$ the
   remaining mass on $L$ falls by a power of $n$. To iterate
   one must remove the term from $H$ while retaining a common
   matrix $A$.
2. Partition $I_0$ into groups satisfying (R9) with independent
   count rows inside each group. On a fixed shifted reference,
   use the product of differences $(1-T^{r_jl_j})$ over cycles
   outside the group. This cancels every outside term. For an
   inside cycle $i$ any nonempty shifted term costs a factor
   $\gcd(l_i,l_j)/l_i+O(n^{-1+\theta})$ per hit in expectation.
   Thus the group reading is approximated by a short integer
   combination of the entries of $\beta$. The choices can vary
   between references.
3. In (R14) keep the variable part of the elimination as a
   polynomial $P_G$ in the rotation. Its coefficient sum is
   nonzero. The other terms are fixed shifted references with
   linear multipliers. Substitute the readings from step 2 in
   those terms. This gives one matrix $A_G$ valid on **every**
   variable test. The polynomials commute, so apply their product
   to (R10) and subtract the group corrections as in (R17).
   The residual becomes $(Z|_L)\prod P_G$ and its norm still
   falls by a power. Repeat a fixed number of times, then use
   integer minors as in (P6).

[Theorem XXXVII](PROOF.md#global-fixed-cycle-power) applies
the proofs on a hypothetical sequence with $S=n^3/\operatorname{rt}$
and $|g|$ both at most $n^{o(1)}$. The constants of (N1)
grow at most as a fixed power of $S$ for fixed $k$. Thus
the same contradictions yield existence of a positive exponent
in (R18). The argument supplies an explicit exponent for
two cycles in (K0) and an existence statement in (R18).

### How the averaging argument arose

* [Theorem XXXVIII](PROOF.md#global-sparse-references) reverses
  (Q1) on the union of many targets. It gives separate reference
  columns for each long cycle and puts the errors that have a
  small sum over phases into the next residual row. This removes
  the gcd condition between the long cycles and the rest.
* [Theorem XXXIX](PROOF.md#global-sparse-large-atoms) treats
  two proportional long-cycle counts using the full period.
  Positivity and the integer reading (R30) bound the number of
  large atoms by the residual mass up to subpower factors.
  Keep track of when each part of the mass first entered the
  long cycles. Later tests still read few entries from each
  group of arrivals. This gives the constraint (R26) in the
  four-cycle case.
* [Theorem XL](PROOF.md#global-positive-iteration) discards
  small entries so that tests with zero integer reading are
  exact. A random suffix makes the chance of a positive reading
  small, multiplying the error by that probability. The reference
  condition (R34) restores a nonnegative residual after averaging.
  The next proof uses a new exact fit each round. Its hypotheses
  cover all fixed cycle counts.

## The proof for arbitrary fixed cycle count

[Theorem XLII](PROOF.md#global-few-cycle-power) assumes a law on
words of length at most $n^{2-\eta/2}$ such that every row of
its expected transition matrix $P$ is a nonnegative combination
of $k$ nonnegative integral rows $b_i$ with entries at most
$n^{\nu/100}$. Here $B=100(k+1)$, $A=B^{k+5}$ and
$\nu=\eta/(4A^{k+1})$. A word with at most $k$ cycles supplies
this law by a power taking all points onto cycles followed by
the sum of independent uniform residues for all periods.
The $b_i$ can then be the cycle indicators. Passing to the
sink component gives exponent $\nu/1000$ in (Z2).

1. Under failure of the desired bound, [estimate (K1)](PROOF.md#global-cyclic-cancellation)
   gives a mass $n$ row $x$ and a target $F$ with nearly
   constant readings on all words through $5N_0$, with
   $N_0=\lceil n^{2-\nu}\rceil$. Write
   $u_w=M_w\mathbf1_F^{\mathsf T}$ and $c_i(w)=b_i u_w$.
   Choose a gap $(n^{p_0},n^b]$ among the $k$ maxima of
   $c_i(w)$ through $N_0$. Let $H$ be the union of supports
   of the small rows. Every test reads few points of $H$.
   Every $xM_sP$ for $|s|\le N=\lceil n^{2-\theta}\rceil$,
   $\theta=Bp_0$, places little mass outside $H$ by pairing
   with the maximizing columns for the other rows.
2. [Recording first visits](PROOF.md#global-record-transport)
   gives a word $v_0$ during which every starting point visits
   $H$ at a marking time. Apply (Q1) to the current unmarked
   points and append the law of $P$. One suffix reduces their
   number by a factor at most $n^{-b/2}$. At each marking time
   record the full vector of $b_i$ counts of each group
   newly arriving together. The groups partition the inputs.
   Carry the records all the way to the end of $v_0$. Formula
   (Z10) bounds the number read by any continuation, counting
   records separately even after a later merger.
3. A further use of (Q1), starting from $(\sum b_i)M_{v_0}$,
   gives one law of suffixes $v$ ending in an independent draw
   for $P$. For every fixed continuation $w$, (Z11) bounds
   the mean total count of $v_0vw$ by $n^{\theta+\nu/20}$.
   This statement is about the same law for all $w$.
4. [Lemma XLIII](PROOF.md#global-count-adjustment) is the
   arithmetic step. Fit $\beta\cdot c=1$ exactly on small
   counts by integer minors and projection onto a nonnegative
   solution polytope. Every coordinate positive in some solution
   has a witness of size at least $1/(k!K^k)$. This controls
   that coordinate of every count in the augmented span.
   On the remaining coordinates the correction has one sign.
   As a result (Z5) bounds the change on **every part of a
   count**, even when the full count has large coordinates.
5. [The iteration](PROOF.md#global-record-iteration) assigns
   each record $p$ the corrected mass $\beta^*\cdot p$ if its
   change is small and its original mass otherwise. Every test
   below the threshold becomes exact. On a larger test the
   change is bounded by the number of records read times the
   cutoff. Averaging multiplies this error by the probability
   of a large test. The final independent $P$ returns the
   corrected row to the original cone. Equation (Z14) is the
   main inequality.
6. The first round uses the gap in the maxima, and the later
   rounds use two consecutive thresholds with equal augmented
   count span. The error decreases by a factor at most
   $n^{-\theta}$ per later round. At error $n^{-k-4}$ the
   integer minors force an exact constant reading through
   length $n$. This contradicts the
   [incidence lemma](PROOF.md#global-inverse-circuits).

### A common sparse image for arbitrary automata

[Theorem XLIV](PROOF.md#global-universal-records) gives an alternative
to finding a fixed region $H$. In (Q1) take $r$ to count the current
unmarked positions and use a fresh $y_i=\mathbb E x M_u$ at each
step. Mark at positions where $y_i(q)\ge T/(4n)$. One realization
of the suffix leaves at most half the inputs unmarked. After
$D=\lceil\log_2(n+1)\rceil$ steps the average of the $y_i$ carried
along the remaining suffixes has mass at least $T/(4nD)$ at every
point of the final image. Each marked group contributes this much
separately. For $T$ of order $n/\log n$ this gives $O(\log^2 n)$
hits on the image for every singleton and for every retained target
of Proposition I simultaneously, over a remaining quadratic window.
The cost and coverage tradeoff is explicit in (AA2)–(AA4).

### A test for a single row

[Theorem XLV](PROOF.md#global-adaptive-row) separates the three
uses of a fixed cone in Theorem XLII. On a putative sequence with
$\operatorname{rt}\ge n^{3-\nu/100}$ there is one target $F$ and
one row $z\ge0$ satisfying (AA5). No affine combination of $zM_p$
of coefficient norm at most $n^\nu$ and lengths at most
$n^{2-\eta/2}$ comes within $n^{-k-6}$ on the tests of length
$\lceil n^{2-\nu}\rceil$ of a nonnegative combination of $k$
integer rows of mass at most $n^{1+\nu/100}$ each. The integer
rows and the law may both depend on $z$. To prove this, assume
such an approximation is available at each step, use the common
records of (AA8), and change the generators after each step.
Take the initial gap among **coefficients**. The initial bound
for the large coefficients in (AA7) is needed on $R_0$.
The contractive update absorbs the additive approximation error.
The final exact fit uses just the last list of generators.

### Two consequences of protection of an output

[Theorems XLVI–XLIX](PROOF.md#global-fibre-protection) give a
general reduction to the selector problem with length parameters.
Here $P=v^{-1}\{p\}$, $p\in Qv$. Both conclusions
$$
      Qwv\ni p,\qquad pw\notin(Qv\setminus\{p\})w
                                  \qquad (|w|\le B)
$$
hold on a subsequence of every strongly connected cubic sequence.
There are two choices of scale.

| Length of $v$ | Common window $B$ | Construction |
|---|---|---|
| $o(n^2)$ | $\Omega(n^2)$ | First bounded set size with positive normalized avoidance time |
| $\le n^{2-\xi}$ for fixed $\xi>0$ | $n^{2-o(1)}$ | First bounded set size with limiting avoidance exponent two |

Take a worst set of the indicated size. Use $v$ avoiding all
but one of its points. The first conclusion then holds on a long
window. For the second, use (Q1) with the uniform row. A single
averaged row assigns mass at least $T/(2n)$ to **every** short
inverse of every unavoidable set, and has bounded mass per fibre
by (K1). A short merger of $p$ with a second output would yield
a word $g=vsvtr$ in (AA12) mapping both $P$ and a disjoint inverse
$E$ into $P$. The disjoint sets $P,E,g^{-1}E,\ldots$ inside one
fibre violate the mass bound. This is the step that turns
unavoidability into separation.

Apply the two orders of word extension separately.

* Prepending a route isolates a selected point inside the tests
  containing it, after restriction to a smaller image. By (I4)
  and (AA15), every relation among at most $n^{\xi/2}$ tests
  on $X=Qz$, $|z|+\max|w|\le B/4$, has coefficient sum zero,
  over every field. On an image of size $\Omega(n)$ the tests
  through $B/8$ also have size at most $n^{o(1)}$ by (AA3).
* Appending routes to $z$ gives
  [Theorem LII](PROOF.md#global-forward-erasure).
  Prescribe any $E\subseteq X$ satisfying (AC1). There is still
  an inconsistent certificate over every field on the original
  $X$ using exclusively tests disjoint from $E$. Send each of
  those inputs to $p$ at its own cut ending in $v$. Every test
  meeting their final positions is a singleton there and drops
  out of any relation on distinct sets. Pull back the remaining
  relation. Thus for **each** row the tests on which it fails
  need more than the allowed number of points to hit them all.
  With $|v|=O(n)$ and $B=\Omega(n^2)$ both lower bounds are
  linear. Rounding outside $o(n)$ exceptional inputs now suffices
  whenever the other positive weights approach a fixed finite
  list of positive values.

### A large cycle with an arbitrary exceptional part

[Theorem L](PROOF.md#global-exceptional-cycles) gives
$\operatorname{rt}\le n^{3-\eta^2/10000}$ for a word of length
at most $n^{1-\eta}$ with at most $n^{1-\eta}$ cyclic points off
one cycle $H$. Allow $\eta^2\log n\to\infty$. Choose one good
fibre avoiding the exceptional cyclic points $L$ and average
onto the cycles. If it has $m$ hits on $H$, every short test
has at most $m$ hits there. The cancellation (K7) kills $H$
and acts on $L$ by a sum of $m$ permutations. The mixed blocks
are zero because the reference misses $L$. By (Q1) the expected
absolute column sum contracts on $L$ by at least the power in
(AB4). After $\lceil4/\eta\rceil$ repetitions the expected
absolute sum over the whole matrix is below one. Integrality
gives one zero product. Lifting its action to the extra scalar
coordinate forces an exact nonzero constant reading, contradicting
the incidence lemma.

[Proposition LI](PROOF.md#global-clean-pivots) handles several
main cycles under (AB6) and full rank of their count vectors
on tests missing $L$. Use (L7) on successive references, keep
one label per target, and obtain a signed sum of permutations
on $L$. The last step uses fixed dimensional integer minors
on the labels. The rank condition is a precise remaining issue
when several long cycles coexist with many exceptional cycles.

## Integer ratios and the length of a constant interval

This part applies without a cycle count. The argument for
[Theorem LIX](PROOF.md#global-integer-rank-profile) starts
with two facts.

1. In (Q1) one may take $T>n$ by retaining the factor
   $1-(1-1/n)^T$. Each step costs at most the directed
   diameter $\Delta$. On appending $a$ for an image $A=Qa$,
   the transported uniform row of $A$ differs from the
   original uniform row by twice the missing mass. This gives
   [(AD1)](PROOF.md#global-common-row-coupling).
2. Add a large but slowly growing price per unit of rank to
   the concave optimization in Proposition I. Compare the
   maximizing row with the uniform row on a subcubic image
   attaining $\alpha$. The average Jensen deficit is $o(n)$,
   so the active fibres have mass $1/\alpha$ outside a
   collection of expected total mass $o(n)$. The same
   partition law gives an expected absolute error
   $n^{o(1)}\sqrt{t/n}$ summed over bounded-mass fibres for
   each word of length $t$. See
   [Lemma LX](PROOF.md#global-full-fibre-mass).

Write $r(t)$ for minimum rank through length $t$, and $R(p)$
for the limit of $r(n^p)/n$ on the extracted sequence.
Here $R(p)$ concerns rank and $R_n$ concerns reset length.
At continuity points $1+\gamma<p<3$, where
$\Delta=n^{\gamma+o(1)}$, the quotient $R(p)/\alpha$ is
an integer. Any two such values divide one another in order
of decreasing rank. In particular **every** cubic sequence
has this restriction on $(2,3)$. At the lower end of that
interval an $n^2$ budget times a fixed constant can behave
differently from $n^{2+\epsilon}$.

For the quantitative estimate fix $2<D<4$ and write
$d_t=r(t)-r(Dt)$. At two lengths $s<t$ in a closed
subinterval of a constant range, most of the mass lies on
fibres having equal integer counts at the two cuts. Subtract
the two approximations, using one sign of each error, to get
$$
             (1-o(1))(r(s)-r(t))
                   \le d_s+d_t+n^{o(1)}\sqrt{t/n}.
$$
The signs give coefficient one in front of each loss. The
intervening losses must grow roughly by a factor two per
step above the error scale. Bound the sum from above by $n$,
solve back and take $D$ down to two. This gives (AE2),
$$
        r(n^p)-r(2n^p)
               \le n^{\max(1-q+p,(p-1)/2)+o(1)}
$$
for $p<q$ in one open interval. Read the choice of the
earlier cut in the proof of (AE2) to avoid starting with a
large isolated loss. The argument also bounds the difference
for $D$ slightly above two with a small loss in the exponent.

If $p<2$, couple the calibrated row of (AE10) onto that
image. All except $n^{1-\beta+o(1)}$ coordinates have
nearly constant density for $\beta=\min(q-p,(3-p)/2)$.
For any selector of length at most $n^{1+\eta}$ with
$\eta<\beta$, (AC2) would delete all exceptions in $o(n^2)$
letters, leaving a constant integer count on an inconsistent
certificate. See [Theorem LXI](PROOF.md#global-selector-exponent).

### Shortening an inconsistent relation

[Theorem LVI](PROOF.md#global-circuit-contraction) pulls a
whole certificate back by a single random prefix sending its
ground set into itself. If each resulting inverse is nonempty
and has mean size at most $1+\theta<2$, only a fraction
$\theta$ of the terms need have size above one. Under the
antichain hypothesis all singleton coefficients cancel.
Without the antichain, the total number of incidences divided
by two bounds the size of the union. Taking a new minimal
relation adds at most one to that bound. The latter argument
works down to a contradiction for mean at most $1+1/16$.
The law is common to all columns. The chosen realization can
depend on the entire current relation.

If $k$ outputs all have to survive, simultaneous lower
bounds of one for the other $k-1$ bring a total mean
$k+1/16$ into the last case for any specified output.
[Theorem LVIII](PROOF.md#global-losing-one-output) thus
removes at least one output. In particular when
$\Delta=n^{o(1)}$, a count of two at an early cut would give
a short selector and violate (AC2) as above. This proves
$R(1+)\ge3\alpha$. More generally (AE12) limits constant
intervals to length one. To compare $p$ with a terminal
power $q$, the uniform design estimate needs $p<q-1$,
while the summed discrepancy estimate needs only $p<q$.

### What changes with two or more exceptional inputs

[Theorems LXIV–LXVI](PROOF.md#global-two-group-rounding)
use $D=\|y/\rho-\mathbf1_X\|_1$ enlarged to at least one.
If a short word $v$ leaves at most two outputs in $F$, combine
exceptional inputs until their positions survive every $wv$
with $|w|\le n$. With tolerance of order $1/D$ this costs
$O(D^2(n+|v|))$ letters. Each test then sees at most two group
weights, whose total distance to integers over all groups is
at most $D$. Choose one cut in $[1/8,1/5]$ away from those
distances. Round to the nearest integer below the cut and to
a half-integer above it. In a pair summing nearly to an integer
the two distances agree within the error, so these choices
give the required sum exactly. The full word budget is (AF2).
The rank density at continuity points $1+\gamma<p<2$ is at
least $2\alpha$, at least $3\alpha$ for $p<3/2$, and at least
$4\alpha$ for $p<6/5$.

There is a concrete limit to purely numerical rounding with
three inputs. In a chain of depth $m$ require each sum on
$\{x_i,y_i\},\{x'_i,y_i\}$ and
$\{x_i,x'_i,y_{i+1}\}$ to be one, with pairs at $0\le i\le m$,
triples at $i<m$ and a final pair $\{x_m,x'_m\}$. This forces
$x_i=x'_i=2^{i-m-1}$. Two chains of depths $m,m+1$ sharing
$y_0$ are inconsistent, with a nonnegative solution to error
$2^{-m-2}$ and total distance to integers below six. Their
tests form an antichain of maximum point degree four. The
word action supplies the extra ingredient in the next argument.

## Pair orbits and individual selection

The general result to read first is
[Theorem LXVII](PROOF.md#global-orbit-fans). A protected state
$p$ in $Qv$ through $B$ exists by Theorem XLIX with
$|v|\le n^{2-\xi}$ and $B=n^{2-o(1)}$. For any ordered pair
$(a,b)$ staying separate through $B$, form the relation of
pairs $(aw,bw)$ reached in at most $i(2n+|v|)$ letters.
Maximize the number of outgoing neighbours of a single point
that stay separate from it and each other through the remaining
horizon. **The maximum increases at every step.**

If the number stays fixed, take a maximizing root $x$ and
neighbours $S$. For every $|u|\le 2n$ the number of points
of $S$ sent to $p$ by $uv$ equals the indicator that $xuv$ has
$p$ as an outgoing neighbour in the next relation. Indeed if
that neighbour is available and absent from $Suv$, protection
allows adding it to the set. The equality is linear on two
copies of the row space. Its validity through $2n$ extends to
all words. A reset to a preimage of $p$ gives $|S|=0$.
The argument uses the same word on both copies. The words
that first produced the different neighbours can differ.

Use this fact for [Theorem LXIX](PROOF.md#global-small-transversals).
Suppose every word sending $a$ into $A$ also sends one of at
most $h$ independent companions into $F$. After a shift the
same assertion holds with the remaining budget. Whenever some
shift of length at most $L$ permits removing a companion, do
so and subtract $L$ from the budget. After fewer than $h$
steps all shifts of that length bound give inclusion-minimal
transversals at their new root. If these shifts end with $d$,
the ground set is $Y=Qd$. At any fixed new root all witnesses
come from a single family of inverse sets on $Y$. If these
have size at most $k$, the union of possible companions has
size at most $(2k-1)\binom{k+h-1}{k}$ by the set-pair count
(AG4). Orbit growth exceeds this bound. Appending $d$ once
after growth suffices. See (AG5) for the full budget.

Two applications require different sizes of the two parameters.

* For arbitrary diameter and fixed $h$, first make $k$ a
  small power of $n$ by (AA3) with singleton targets. Then
  [(AG11)](PROOF.md#global-prescribed-point) sends one input
  of a short independent tuple to **any** prescribed state
  and simultaneously avoids polynomial-size forbidden sets
  on all the other inputs. The exponent depends on $h,\xi$.
* For [Theorem LXX](PROOF.md#global-few-exceptions) fix $k$
  and vary $h$. A row of nearly integral positive weights
  outside $h$ exceptions gives bounded counts after routing
  the exceptions through the protected state. Their final
  positions stay separate. Select one at a time by (AG6).
  To miss all of them, first enlarge their set by one via
  the incidence lemma and the protected state. The nearly
  constant test sum and then each remaining weight must be
  near an integer. Rounding contradicts the incidence lemma.
  For $\Delta=n^{o(1)}$, a constant profile on $(1,2)$ would
  give $h\le n^\epsilon$ for arbitrarily small $\epsilon>0$,
  using (AE2) near one. Hence there is a strict integer rank
  drop **inside** $(1,2)$ and $R(1+)/\alpha$ is composite.
  See [Corollary LXXI](PROOF.md#global-first-rank-drop).

### The quadratic cost in the number of companions

[Theorem LXXIII](PROOF.md#global-conditional-spreading)
improves the budget for bounded targets. Regard the companions
as $h$ units of mass. Maintain a law on prefixes with one
deterministic first image. Route it to $q$. If every such word
has a companion in $F$, the expected count there is at least
one. A portion spread uniformly over $4hj$ independent points
can contribute at most $1/(4h)$ of its mass after any further
word in budget, where $|Ft|\le j$. All spread portions together
contribute at most $1/4$. Append $t$ and find at least $1/(2j)$
unused mass at a single point. Use (AG2) on this point and the
common first image to spread this mass, with one new common
first image. Earlier portions maintain their bounds because
the appended choice is independent of the prefix. The unused
mass runs out within $2hj+1$ steps. Only separation of each
companion from the first point enters the proof.

Thus (AG13) replaces the polynomial of degree $k+1$ in (AG9)
by $h^2(n+|v|)+h|t|$ for fixed $j$. With $t$ empty the
resulting lower bound for $h$ is $n^{\xi/2-o(1)}$ in the
setting of Theorem XLIX. Taking $F$ itself as the destination
set recovers selection of a specified exceptional point.
The finite checks below test the local combinatorial steps.
The transport of an independent portion through all subsequent
random choices is a separate proof step in Theorem LXXIII.

## The next research tasks

### Compare the two exponents in (AG13)

Take a sequence with $\Delta=n^{o(1)}$. Write $q_0$ for
the right endpoint of the first interval of constancy after
one and choose $\xi$ from Theorem XLIX. For $p$ near one
inside that interval, (AE2) gives an upper exponent for
the number of exceptional inputs tending to $2-q_0$.
With (AG13) this requires $2-q_0\ge\xi/2$. The first
possible value $R(1+)/\alpha=4$ would force a later ratio
two below exponent two, hence $q_0\ge3/2$ by (AF4).
The equality case of the budget requires separate work.

Try to spread the unused row at several points in one
application of (AG2). Its proof adds one available neighbour
at cost $2n+|v|$. Reusing previously separated points could
lower the factor $h^2$ in (AG13). The other route is to
lower $|v|$ in (AA13), or to get a smaller exceptional set
than the total variation estimate in (AD1). In each case
check independence after every shared suffix. A favourable
choice of word for one companion may move all the others.

### Pass from a partition average to a uniform statement in arbitrary diameter

Focus on (AE6)–(AE8). They work with arbitrary alphabet and
diameter on the open interval $(2,3)$. The main loss is the
factor $n$ in the determinant design when switching from a
fixed prefix to a prefix chosen for each individual target.
Try a comparison using one relation across many targets or
one targeted low-dimensional space of differences. The rank
estimate for (J3) is useful if several prefixes share a
suffix. Keep the dependence of the optimizing partition on
the input row, and ensure that every word inside the average
in (AE4) is chosen independently of that partition.

A second approach is to improve (AD1). The current comparison
uses $O(n\log n)$ separate routes, hence reaches powers only
above $1+\gamma$. A law comparing an arbitrary row with a
uniform image row in subquadratic time would move the integer
constraints into the window of Proposition I. A precise test
case is linear diameter with a sparse set of states through
which all long directed paths must pass.

### Use both orders of extension

Start from (AA13), (AA15) and (AC2) on the **same image**.
Over any field, a short inconsistent relation must be large
and the error family of every proposed solution must require
many points to hit. The word action preserves all the small
relations. Search for a simultaneous constraint on the joint
readings (J4) using these two facts. Solving a sparse system
at one cut leaves the compatibility between cuts open.

For the linear selector regime first work on (J6). At each
prefix of a word of length $o(n^2)$, all but $o(n)$ input points
retain their original incident tests, each with some continuation.
In (AC2) the prescribed inputs may be chosen after this exceptional
set is known. A sufficient result would be finite-valued positive
weights off the exceptional set with uniform $o(1)$ test error
as in the consequence of (AC2). Track how many exceptions each
application introduces. For the general sequence use the second
scale of (AA13) to budget $n^{\xi/2}$ deletions and repetitions.
The first scale alone can give arbitrarily slow growth of the
number of affordable repetitions.

### Make the obstruction in (AA6) impossible

The question for the unrestricted bound is how to restore
a sufficiently simple row after the averaging in (Z14).
The fixed list of $b_i$ has three uses. It supplies a region
$H$ with few hits, bounds the minors in the exact fit and
puts every averaged row back into a space of controlled
dimension. Separate these requirements.

* (AA6) allows signed combinations and adaptive integer
  generators. Try to build them by averaging a single
  calibrated row on a small family of word images. An
  alternative is a contraction on its inverse readings with
  error proportional to the incoming error. The initial
  accuracy required to repeat the argument depends on how
  the complexity of the generator list grows.
* For the arithmetic requirement try to bound the sensitivity
  of exact small-test equations directly on each individual
  record. A bound for their total signed error leaves open
  the changes on parts of a count. The nonnegative polytope
  in (Z5) supplies the latter estimate for fixed $k$. With
  the coordinate unit vectors as generators the determinant
  cost can grow exponentially and the final precision
  requirement increases as well.
* Check the first round separately from all later rounds.
  Its accuracy comes from the length window, whereas later
  rounds can choose the thresholds from a larger range
  after an improvement. Always keep the distribution of $v$
  independent of the test and the correction to a record
  independent of the sampled suffix.

The next independent approaches below concern the unrestricted
problem. The fixed-cycle theorem supersedes the earlier objective
of separating two proportional counts at a common period.

### Identify the extra invariant in (J4)

Study the kernel of the map $P_0$ in (J4). The lift preserves
every relation among at most $J=\Omega(n)$ short inverse columns
and carries all the simultaneous readings of (J3). Determine
whether these local identities force the functional $\lambda$
to vanish on the kernel. A positive result excludes the linear
selector case. Extending a finite Hankel matrix by stabilization
alone recovers all **linear** identities on short words. Equations
saying that a readout has a specified support are nonlinear.
Appending a constant coordinate to an ordinary inverse column
illustrates the issue.

Try to use second moments of an inverse column $b_U$ together
with its class $[e_U]$. At a fixed vertex $p\in Y$ only boundedly
many tests contain $p$, so their classes are linear functions
of $b_U$ on that star by Lemma XIX. Multiplying by $b_U(p)$
gives a quadratic identity on all tests. The hard step is to
extend a useful set of these identities in $o(n^2)$ time.
The naive tensor square has quadratic dimension. (J1) gives
common sparse coordinates and the erasure argument treats
linear relations. Check exactly which bilinear relations survive
the erasures. The non-selector case in task C is also needed
for the unrestricted goal.

### A. Attack the time outside the mutually accessible pairs

Under the selector hypothesis write $\mathcal C$ for Theorem XI's
set and suppose $\kappa>0$. All its pairs have merge time
$(\kappa+o(1))n^2$ uniformly. A shortest merger starting there
spends all but $o(n^2)$ steps outside $\mathcal C$. Study the
directed distance from $\mathcal C$ and the remaining merge time
on this **one trajectory**. A useful sufficient estimate would be
$o(n^2)$ distinct pairs at positive normalized distance from
$\mathcal C$ and positive remaining time on that trajectory.

First split the external pairs according to whether an $o(n^2)$
return can put them back into $\mathcal C$. Keep track of which
pairs occur together in the same image. Each short image $Au$
inherits almost all of $\mathcal C$ forward, and its return to
$A$ loses $o(n)$ points. A late pair may be absent from every
early image even though both states are individually accessible.
Use the [transport branch](https://github.com/dongxuelian2/cerny-direct-attack/blob/688085b93c42e551162da0f646ed25a70d441ed5/PROOF.md#global-common-neighbours)
for the earlier work on unreachable pairs, late pairs, rectangular
mixing and tuple costs. It treated the two former candidates about
common neighbours and external pair counts.

### B. Use the bounded incidence graph and the exact prefix rule

For the $Y$ of (U3), write the equations $y(U)=1$ for the restricted
inverse tests. There are $O(n)$ equations, row and column incidences
are bounded, and every inconsistent subsystem has linear size.
A linear component persists after deletion of any sufficiently
small linear set of vertices. The extra constraint is that an
actual prefix can isolate **any** selected point while deleting
at most a fixed number of vertices. Try to derive a bounded-size
inconsistent subsystem from these compatible restrictions, or a
sublinear separator. Either would exclude this branch.

An alternative uses inclusion-exclusion for the nonempty tests.
On $Y$ only $O(n)$ clique coordinates are needed because the
degree is bounded. The missing estimate is a dimension bound
after translating through all intermediate images. Counting
coordinates on $Y$ alone loses control when an input leaves $Y$.
Test this on the family of images $Yw$ with $|w|=O(n)$, where
(U3) still gives uniform bounds.

### C. Treat the case of several representatives per target

The price of a selector matters. If the hypothesis of Theorem IV
fails and $0<f(t)<m$ at a regular time, Proposition I gives nearly
$\alpha n$ targets each meeting every linear-length image at least
twice. Theorem IX excludes a bounded output mass with a uniformly
positive lower mass on a linear-length fibre. Decide whether one
can force such a lower bound from the common target family, or
replace one-point elimination with a construction that works for
two surviving points. A positive lower bound on the sum over a
target can be shared differently after different prefixes.

For a fixed integer $k$ and a positive-density packing of disjoint
$k$-sets $\mathcal F$, let $D_{\mathcal F}(w)$ count the members
missed by $Qw$. The [inverse-set equivalence](https://github.com/dongxuelian2/cerny-direct-attack/blob/9964352812b6048f057a903197715c53b42b4063/global/PROOF.md#packing)
asks for $\max_{|w|>0} n^2 D_{\mathcal F}(w)/|w|\to\infty$
uniformly over these packings. Combine the smallest-obstruction
argument there with (T3), (V3) and the current multiplicity
bounds. This can prove the global goal even when some individual
targets are very slow to avoid.

### D. Seek a sublinear cost per simultaneous merger

It suffices to show $\liminf_j\kappa_j/j=0$. For fixed $j$ and
rank density $s>0$, the mean number of entries of a simultaneous
tuple in a current set after applying $v$ is $js/m+o(1)$. Thus the
cost per drop can be bounded by
$\kappa_j/(\lceil js/m\rceil-1)$ away from endpoints. For each
fixed lower rank cutoff, take $j$ large, then use the pair bound
below the cutoff. The difficult scenario has linear growth in
$j$. Apply (T4) to all gaps, and quantify how disjoint batches can
share a word. The cost of a word merging one tuple gives no direct
control of the other tuples it merges.

## Verification and safeguards

Run from the repository root, with Python assertions enabled.

~~~sh
git status --short --branch
git rev-parse HEAD
python3 run.py script scripts/direct_attack/check_skew_reset_bound.py
python3 run.py script scripts/direct_attack/check_mixing_bound.py
python3 run.py script scripts/direct_attack/check_kernel_bound.py
python3 run.py script scripts/direct_attack/check_count_transport.py
git diff --check
~~~

All four checks passed locally. They cover the old nine rational
comparisons, the previous million boxes with 2400 rank intervals,
and the exact rational calculations for (T15) and (W4) with
3626 and 2239 terminal boxes, two initial iterations and five
time doublings. The fourth check uses rational arithmetic on
543780 parts of columns, 657 combinations of targets and rotations
with repeated mergers, and 2208 pairs of adjacent exponents.
It also tests 90 exact instances of (Q1) and 249 lifted coordinate
columns in (AB3) and (L7) with overlapping periods, repeated target
labels, deficient counts and perturbed references as controls.
For (AD1), (AD5) and (AE7)–(AE8) it also covers 12 laws with
more rounds than states, 205 pullbacks of one integer certificate
and 65856 pairs of signed rank errors. It checks 664 rounded sums,
864 tests in the incompatible chains, all 4096 family and size
choices for nonempty edges of rank at most two on four points,
and 3081 largest independent neighbourhoods at a protected point.
These are finite checks of the stated calculations. The logical steps to review
first are (M1) to (M2), the exact antichain use in (I4), the
polynomial smoothing in (T10), the single-suffix accounting in
(T4) and the order of limits in (T18).

- A family with individual $o(n)$ exceptional sets may have a
  union of linear size. Use a fixed finite family or prove an
  additional uniform estimate.
- The pair merge time can increase after a word acts on both
  states. Pairwise mergers can use different words.
- A point on a cycle can have extra predecessors even when its
  trajectory never merges with another input. For $0\mapsto1$,
  $1\mapsto0$, $2\mapsto0$, the point $0$ has two predecessors.
  The valid transfer to an unavoidable state is at the end of
  [Proposition XIII](PROOF.md#global-bounded-incidence).
- A subquadratic word repeated a linear number of times can exceed
  a quadratic budget. In particular (I4) needs linear selector
  length to give a linear lower bound for the certificate size.

The earlier [cycle argument](https://github.com/dongxuelian2/cerny-direct-attack/blob/07d6b70fed48e7b0295f427236b8efc4a23ca5f8/PROOF.md#cycle-rank)
and [stable-image obstructions](https://github.com/dongxuelian2/cerny-direct-attack/blob/0f2efd2549dd26117d8fba6cc69506e88756e801/PROOF.md#direct-attack-multiscale-merge-graphs)
are useful before imposing extra orbit assumptions. External inputs
include [Gu's proof](https://doi.org/10.5281/zenodo.25196201)
and [Szykuła's survey](https://arxiv.org/abs/2608.24245).
