---
id: T-REFILL
status: proved
statement: "For arbitrary S in a strongly connected synchronizing DFA let R⊆S satisfy p(r,y)=a(y) for r∈R,y≠r. Starting with S and adjoining R after each letter, the earliest collision before restoration is exactly c(S). For |w|<c(S), c(S)≤|w|+c(T_w)."
requires: [L-ARRIVAL-SUPPORT]
---

# A recurrence across defects by restoring missing states

[Route](main-arrivals.md) · Uses [L-ARRIVAL-SUPPORT](lem-arrival-support.md)

<a id="problem4-refill"></a>

This argument works for **every** strongly connected synchronizing
automaton, with arbitrary initial $S$. Take $R\subseteq S$ with
$p(r,y)=a(y)$ for every $r\in R$, $y\ne r$, using actual first
appearances (or the cap $c(S)$ on both sides). The choice (FA4)
is available in the long-delay regime. Write $W=Q\setminus R$,
$k=|W|$, $b=|W\cap S|=k-m$. One may also use a smaller $R$.
For a word $w$ and a letter $f$ put
$$
 T_\epsilon=S,\qquad T_{wf}=(T_w f)\cup R.
$$
Stop a branch **before restoration** at the first letter that
identifies two inputs of the current set. On surviving branches set
$g(w)=|T_w|-|S|$.

**Exactness.** The earliest stop is precisely $c(S)$. Indeed
$Sw\subseteq T_w$, and every member of $T_w$ is individually
reachable from $S$ by time $|w|$. Every pair of distinct members
co-occurs in an actual image by that time. For two old outputs
append the letter to the witnessing word for their inputs, and
for a restored member use the defining property of $R$.
This inductive argument through depths below $c(S)$ rules out
an earlier stop. The reverse bound follows by following a shortest
compression. Thus one can repeatedly fill all vacancies in $R$,
even if the enlarged sets themselves are unreachable.

For $|w|<c(S)$,
$$
 g(wf)-g(w)=|R\setminus T_w f|\quad (|wf|<c(S)),\qquad
 c(S)\le |w|+c(T_w).                                                \tag{RF1}
$$
For the second assertion append a shortest merger of two members
of $T_w$ to their actual co-occurrence witness.
Consequently if $e_j<c(S)$ is the first time $g\ge j$, then
$$
 c(S)\le e_j+C^\circ(n,m-j).                                      \tag{RF2}
$$
Use any $|S|+j$ members of the enlarged set. The arbitrary-set
maximum here is essential even for reachable $S$. In a least-defect
counterexample to the linear compression bound for arbitrary sets
at a fixed $n$, every word before compression therefore satisfies
$$
 |w|\ge 3g(w)+1
 \quad\text{if }g(w)>0,\quad m-g(w)\ge4,                        \tag{RF3}
$$
provided the smaller-defect bound holds at that $n$.
For remaining defects $1,2,3$ the corresponding bound from $3(m-g)$
is $|w|\ge3g(w)$, and at defect zero it is $3m-1$.
Equivalently each path starts with zero credit, earns one unit
per letter and spends three per restored point, with (RF3)
requiring positive credit after a gain in its stated range.
These inequalities can also use bounds at a common enlarged size
via (FA1) whenever the smaller-defect hypotheses hold there.

**A finite-field test at each gain threshold.** Use $x=\chi_{T_w\cap W}$.
The next row on $W$ is affine in $x$, with coordinates
$$
        |R\cap f^{-1}(y)|+\sum_{u\in W:\,uf=y}x_u
        \qquad (y\in W).
$$
For each output in $Q$ the analogous count $l_y$ detects a collision
by $l_y(l_y-1)\ne0$ over a prime field of characteristic greater
than $n$. To detect gain at least $j$, use
$\prod_{i=0}^{j-1}(\sum x_u-b-i)\ne0$.
Take all squarefree monomials through degree $d=\max(2,j)$,
including the constant. The lifted dimension is at most
$\sum_{i=0}^d\binom{k}{i}$. Substitution of an affine letter and
reduction by $x_u^2=x_u$ act linearly on these lifted rows as
long as the step is collision-free.

Thus at each depth one needs to extend only a basis of **actual**
lifted rows seen so far, retaining their first depths. Test the
collision polynomials on the inputs of every letter before accepting
a new depth. If all vanish on the basis they vanish everywhere in
the family, and substitution spans the next family. The gain test
on its basis is exact by the same argument. This computes the first
of collision and gain, giving collision priority at ties. A plateau
before an event would propagate forever, contrary to synchronization.
This combines the basis-image principle used in
[Alex Strugacz's affine flag calculation](thm-strugacz-strip.md#problem4-strugacz-strip)
with the [quadratic lift](thm-quadratic-exit.md#problem4-quadratic-exit-sparsification).
The restoration rule and the higher-degree tests here concern pure
compression. For a separately certified safe horizon the gain test
alone needs degree $j$.

**Exact recursion with smaller-defect leaves.** There is also a
binary-field version giving an equality in place of the worst-case
estimate (RF2). At each call choose $R$ afresh, even the empty set
if necessary. Use a single basis over $\mathbb F_2$ on
$$
       \Phi(T)=(1,(x_i)_{i\in W},(x_i x_j)_{i<j\in W}).
$$
Process candidates in nondecreasing depth starting at $(S,0)$.
Discard a candidate if its vector is in the span of previously
retained vectors. Keep every other candidate in the basis.

* At a retained row of size $|S|$ and depth $d$ generate every
  one-letter successor. Record $d+1$ for a collision. Otherwise
  submit the restored successor at depth $d+1$.
* A retained larger row $T$ at depth $d$ is a leaf. Record
  $d+c(T)$ by recursion with its smaller defect. At defect zero
  return one.

Then
$$
 c(S)=\min\{\text{recorded values}\},\qquad
 \#\{\text{retained candidates per call}\}\le1+k+\binom k2.          \tag{RF5}
$$
Every candidate has each of its pairs witnessed by the stated
depth whenever that depth is below $c(S)$. Thus every recorded
value is at least $c(S)$, including values at greater depths.
For the reverse inequality, follow a pair attaining $c(S)$.
Whenever a candidate is discarded, **each** of its pairs occurs
in a retained candidate of at most that depth. Indeed membership
of any fixed pair is one coordinate of $\Phi$, including the
constant for a pair in $R$. Switch to such a candidate for the
current pair and follow the remaining suffix. A leaf can use this
suffix as a compression, and an earlier collision only shortens
the cost. This proves the equality by induction on the defect.
The same argument permits discarding a candidate when its pairs
are covered separately by earlier retained rows. In particular
one can use different rows for different suffixes.

This recursion applies to a fixed alphabet and to the maximal
alphabet from (FA5). Its descendants are arbitrary subsets on the
same machine. For a numerical inductive bound $3m-1$ it suffices
to find a collision within budget or a leaf with
$c(T)\le 3(m-g)-1+(3g-d)$, where $g=|T|-|S|$.
The term $d-3g$ measures exactly how much a late leaf must save.
A uniform estimate on this saving for at least one branch of
every instance remains open. The branching bound is per call,
and the recursion can be more expensive than direct pair search.

**Rigidity at the first gain.** Suppose $R\ne\varnothing$, $b\ge1$
and $e=e_1<c(S)$. Then $e\le k$ by the affine flag bound:
before $e$ all ordinary rows contain $R$ and have weight $b$ on
$W$, and a plateau there is impossible by resetting outside $R$.
For $e\ge2$ each letter sends the $R$ inputs to singleton fibres
by (FA4)'s co-occurrence property and $c(S)>m+1$ in the long case.
More generally the following refinement assumes singleton fibres
on $R$. For each $y\in R\setminus Rf$ take the equation
$$
                  \sum_{u\in W:\,uf=y}x_u=1.
$$
Let $\rho$ be the rank of all these affine forms (left side minus
right side) modulo $\sum x_u-b$, e.g. over the rationals.
Then
$$
                          e+\rho\le k+1.                         \tag{RF4}
$$
Indeed the homogenized rows through $e-2$ have rank at least $e-1$
and annihilate these forms and the weight relation in dimension
$k+1$. For $e=k\ge2$ and $b\ge3$ this forces **one common nonempty
fibre in $W$ for every replacement slot of every letter**.
Each fibre meets the starting row exactly once, so is proper.
Two such indicator vectors dependent modulo the all-ones vector
must be equal or complementary, and complementary sets would
give $b=2$. Hence each entry letter supplies just one entry, since
distinct slots have disjoint fibres.

**Sharp delay and an obstruction to induction by gain alone.**
In the [two-block family](thm-two-block.md#problem4-two-block-proof) with
$t=m-1$, $p\ge4$ and no padding, take $R=P$. The first $t$ steps
move the initial window one place each time under either letter.
They realize the first arrivals of the successive $Y$ points,
and $a^{t+1}$ realizes that of $z$ with $P$ present. Thus (FA4)
holds for this choice. From time $t$ through $2t-1$ the point
$y_t$ stays present, since the entire $Y$ chain was full at $t$
and both letters advance all its interior points. Hence the
replacement slot stays filled. The word $a^{2t}b$ misses the slot,
so $e=2t+1=k$. The delay is $3t+2$. In particular the uniform
shortcut $e_1\le3$ fails even at the conjectured optimum.
Here (RF1) at the first gain needs the compression time of the
specific enlarged row. It equals $t+1$ by (RF1) and the suffix
$a^t b$ of the attaining word. Replacing it with a worst-case
smaller-defect estimate discards this saving.
