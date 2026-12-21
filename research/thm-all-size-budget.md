---
id: T-ALL-SIZE-BUDGET
status: proved
statement: "For a nonempty proper R contained in every maximum compatible set at every safe time, c(S)=ε+N+v−1−F+I, with ε the terminal charge, N positive size intervals, v=|Q∖R|, F unused dimensions and I total repeated dimensions of the marked fault spaces."
requires: [L-UNCOVERED]
---

# One rank budget over all sizes

[Route](main-budgets.md) · Uses [L-UNCOVERED](lem-uncovered.md)

<a id="problem4-all-size-budget"></a>

Use a nonempty proper set $R$ such that every **maximum**
compatible set at every safe time contains $R$. In the
avoid-or-compress problem this is automatic in the long-delay
regime. If $\operatorname{ac}(S,A)>m$ and $A$ is nonempty,
take $R=A$. Every row through $m$ contains $A$, so each
of its points co-occurs with every other point at the latter's
first arrival. All states arrive by $m$. Hence these points
can still be added freely at later times, even after an
actual row first misses one of them. Here $v=n-|A|$.
One may enlarge $R$ by any other points with that same
first-arrival property.

For pure compression the following choices are useful.

* The points of (FA4) work, whenever available. A missing
  point there can be added as soon as all the other points
  have appeared individually.
* If $c(S)>m$, $n>2m$ and no larger set is compatible by
  $m$, take all isolates of $G_m$. They occur in every
  compatible $s$-set up to $m$ by maximality at $m$, and
  can be added freely thereafter. Here $v=|Q\setminus R|
  \le2m$ by the maximum-set bound.

Put $X=Q\setminus R$, $v=|X|$, $c=c(S)$ and use the capped
times $e_D=\min(c,T_D)$ for $s\le D\le n$, with $e_s=0$.
Write
$$
 d_D=e_{D+1}-e_D,\qquad
 \mathcal D=\{D:s\le D<n,\ d_D>0\},\qquad N=|\mathcal D|.
$$
These definitions skip a size if the maximum jumps over it.
For $D\in\mathcal D$ the compatible $D$-sets are maximum
from $e_D$ through $e_{D+1}-1$. There is a terminal charge
$\epsilon=c-e_n\in\{0,1\}$, since if $Q$ is compatible
one more letter suffices by synchronization. Thus the
original delay is exactly $\epsilon+\sum_D d_D$.

## Independent directions inside one interval

For each $D\in\mathcal D$ take a compatible $B_D$ of size
$D$ at $e_D$. From $B_D$ choose a shortest word $w_D$ for
which some state $r\in R$ has count different from one.
Count with multiplicity, even beyond compression. Such a word
exists by resetting. Its length $\ell_D$ satisfies
$$
                          \ell_D\ge d_D.
$$
For a shorter word of length below $d_D$, transport of the
pair witnesses gives a maximum compatible set, still containing
$R$. The first fault can occur later than the end of the interval.

Let $u_{D,i}$ be the prefix of $w_D$ of length $i$, and use
the rows
$$
      v_{D,i}=\chi_{B_D}D_{u_{D,i}}-\chi_{B_D},
                  \qquad 1\le i<d_D.
$$
They vanish on $R$ and have sum zero on $X$. For any nonzero
row $z$ define its first detection by the least $j$ for which
$zD_w e_r\ne0$ for some $|w|=j$, $r\in R$, or infinity if
there is none. Here $e_r$ denotes a unit column. The first
detection of $v_{D,i}$ is **exactly** $\ell_D-i$. All shorter
tests give the difference of two ones, and the matching
suffix gives a nonzero difference. Distinct first detections
give linear independence by testing at the shortest remaining
length. Therefore
$$
              M_D=\operatorname{span}\{v_{D,i}:1\le i<d_D\}
              \quad\text{has dimension }d_D-1.                 \tag{AS1}
$$
The common space for every size has dimension $v-1$.

## The exact cost of using directions again

Order the nonempty intervals by increasing size, and put
$$
 \begin{aligned}
 M&=\sum_{D\in\mathcal D} M_D,\qquad F=v-1-\dim M,\\
 I&=\sum_{D\in\mathcal D}
        \dim\left(M_D\cap\sum_{D'<D,\ D'\in\mathcal D}M_{D'}\right).
 \end{aligned}
$$
Adding the subspaces in order and using (AS1) gives
$$
       \boxed{c=\epsilon+N+v-1-F+I.}                             \tag{AS2}
$$
This separates two tasks. Connectivity and synchronization
can force changes within an interval. Across intervals the
same direction may pay more than once. The exact target is
$$
                I-F\le 3m-\epsilon-N-v .                       \tag{AS3}
$$
The identity alone gives no bound on the left side. For
example, at $v=2m-1$, $N=m$, $\epsilon=1$, one needs
$I\le F$. At $v=2m$ with the same $N,\epsilon$, one needs
$I<F$. The equality $I=F=0$ then still leaves one letter.
In particular these charges distinguish $3m$ from $3m-1$.

## Detecting overlap by common marked suffixes

For each positive $j$ collect all indices $(D,i)$ above
with $\ell_D-i=j$. Let $n_j$ be their number. Form $A_j$
with those rows and columns $(w,r)$ for $|w|=j$, $r\in R$,
using entries $v_{D,i}D_w e_r$. Write $r_j=\operatorname{rank}A_j$.
Then
$$
     \boxed{\sum_j r_j\le\dim M,\qquad
             I\le\sum_j(n_j-r_j).}                             \tag{AS4}
$$
Choose rows giving independent evaluations at each $j$.
Their union is independent by testing at the least remaining
length. This proves both inequalities. In particular
$$
 c\ge3m\quad\Longrightarrow\quad
 \sum_j(n_j-r_j)\ \ge\ 3m+1-\epsilon-N-v+F.                     \tag{AS5}
$$
This is necessary for **every simultaneous choice** of the
starting rows and first fault words, even if the words extend
past the intervals. The tables use original letters. A shared
length alone costs nothing when the marked suffix responses
are linearly independent.

There is a more local test for the first repeated direction.
In any nonzero dependence among the $v_{D,i}$, take the
smallest detection length with a nonzero coefficient.
The corresponding marked rows are dependent, with at most
one row per size. If only two sizes occur there, their
nonzero suffix responses have exactly the same support.
In particular the chosen suffix of either word, with its
mark, must give a fault after the other prefix too. This
splicing conclusion concerns the **first fault tests**,
which may be later than a gain by a different compatible set.

There is an independent lower bound on the unused dimension.
For the intervals with $d_D\ge2$ let
$$
              b=\min_{D:\ d_D\ge2}(\ell_D-d_D).
$$
If there are none then $I=0$ and $F=v-1$. Otherwise let
$\rho_b$ be the rank of the tests $D_w e_r$ with $|w|\le b$,
$r\in R$, as functionals on the zero-sum rows supported on
$X$. Then
$$
                         F\ge\rho_b\ge b .                      \tag{AS7}
$$
All charged differences have first detection strictly after
$b$, so the tests annihilate $M$. In an interval realizing
the minimum, keep following the chosen word past the charged
prefixes through length $\ell_D-1$, using counts even if
collisions occur. These additional $b$ differences still
vanish on $R$ and have zero sum. Their detection lengths are
$b,b-1,\ldots,1$, proving the second inequality. Thus the
global upper bound
$$
   c\le \epsilon+N+v-1-\rho_b+\sum_j(n_j-r_j)                   \tag{AS8}
$$
uses independent lower and upper estimates on the two terms
in (AS3). Its interval lengths still depend on the gain
profile. It gives a structural test for proposed profiles.

The unresolved estimate is how much of (AS5) the letter
action can sustain. Rank losses at the separate lengths can
overcount $I$, since cancelling the earliest tests may leave
a nonzero direction detected later. A proof based on (AS2)
must control actual reuse or show that sufficiently many
directions stay unused. No partition of a short-pair graph
enters this budget.
