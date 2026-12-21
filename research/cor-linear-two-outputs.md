---
id: R-LINEAR-TWO-OUTPUTS
status: proved
statement: "On strongly connected synchronizing sequences let p∈Qv stay separate from Qv∖{p} through B, and ∅≠F⊊Q. Suppose y≥0 has yM_w b_F=c+o(1) uniformly through B, 0<c₀≤c≤M fixed bounds, with all positive entries outside E uniformly o(1) from positive integers. If (1+|E|)(n+|v|)+|u|+|t|=o(B), then |(Qu∩F)t|≥3 eventually. If every output in Qu∩F is protected on Qu through B and h^(5/3)(n+|u|)=o(B) with h=1+|E|, then |Qu∩F|≥4 eventually. Also |(Qu∩F)t|→∞ if h²(n+|v|)+h|ut|=o(B) for h=1+|E|."
requires: [T-ONE-REMAINING-OUTPUT, T-TWO-REMAINING-OUTPUTS, T-PRESCRIBED-COORDINATE, L-INCIDENCE]
---

# Two output positions require a linear budget of exceptions

[Route](main-pair-orbits.md) · Uses [T-ONE-REMAINING-OUTPUT](thm-one-remaining-output.md), [T-TWO-REMAINING-OUTPUTS](thm-two-remaining-outputs.md), [T-PRESCRIBED-COORDINATE](thm-prescribed-coordinate.md) and [L-INCIDENCE](lem-incidence.md)

The word $v$ giving protection may have no connection with
$F$. The words $u,t$ in the conclusion are paid for once, even
if the number of exceptions grows in the two-output case.

*Proof.* Suppose along a subsequence that $|(Qu\cap F)t|\le2$.
Put $P=u^{-1}F$ and $t'=ut$, so $|Pt'|\le2$. The mass estimate
on $P$ holds with the same $c$ through $B-|u|$. In particular
$P$ is nonempty. It is proper for large $n$. Indeed, if $P=Q$,
then $y$ has mass $c+o(1)$ and $Qt'=Pt'$ has at most two
points. A largest atom of
$yM_{t'}$ has mass at least $c_0/3$, and routing it outside $F$
contradicts the estimate on $F$.

Write $X$ for the positive support of $y$ and discard from $E$
any points outside $X$. As in the last part of
[T-ONE-REMAINING-OUTPUT](thm-one-remaining-output.md), a word $s$
of length at most $|E|(n+|v|)$ routes the exceptional inputs
successively through $p$ at cuts ending in $v$. On $Y=Xs$ the
set $Z=Es$ is independent through $B/2$, and each of its
positions stays separate from the rest of $Y$ through $B/2$.
The row $Y_0=yM_s$ has bounded entries by routing any atom to
$P$ in fewer than $n$ letters. Its entries on $Y\setminus Z$
are uniformly $o(1)$ from positive integers, since each is
a sum of boundedly many entries of $y$ outside $E$.

We first obtain a test of $P$ missing $Z$. If $Z$ is empty,
use the empty word. Otherwise put $D=v^{-1}\{p\}$. We have
$|Y|\ge2$ since a single occupied position could be routed
outside $P$. Thus $D$ is proper by separation of a point of
$Z$ from the rest of $Y$ through $B/2$. Every test of $D$ through $n$
meets $Z$ at most once by independence after $v$. Thus
[L-INCIDENCE](lem-incidence.md) gives $|r|\le n$ with
$p\notin Zrv$. Then $Zrv\cup\{p\}$ is independent through
$B/3$. Fix $q\in P$ and apply
[T-ONE-REMAINING-OUTPUT](thm-one-remaining-output.md) to send
$p$ to $q$ while $Zrv$ misses $P$. Here $d=|t'|$ works since
$|Pt'|\le2$ and $q\in P$. The total length including $rv$
is $o(B)$. In either case the test has boundedly many points
on $Y\setminus Z$, by their lower mass bound. It follows that
$c$ is within $o(1)$ of a positive integer $k$.

Next, for each $z\in Z$, apply the same theorem on $Z$ with
first input $z$ and the same $q$. Only $z$ among these inputs
is read. Subtracting the other contributions on $Y\setminus Z$
shows that $Y_0(z)$ is within uniform $o(1)$ of an integer.
Each of these words is used in a separate test.

Finally every test of $P$ through $n$ reads at most two points
of $Z$ by independence after $t'$, and boundedly many other
points of $Y$. Rounding $Y_0$ to integers gives sum exactly
$k$ on every such test. Divide by $k$ and apply
[L-INCIDENCE](lem-incidence.md) on $Y$, a contradiction.
$\square$

For the three-output conclusion suppose $1\le|Qu\cap F|\le3$,
put $t$ empty and take $v=u$ with any $p\in Qu\cap F$.
Use the same proof with $3$ in place of $2$ in the count
bound and $c_0/4$ in place of $c_0/3$ in the properness
argument. At both selection steps apply
[T-TWO-REMAINING-OUTPUTS](thm-two-remaining-outputs.md) with
its terminal word equal to $u$, protected outputs $Pu=Qu\cap F$
and target $P=u^{-1}F$. The required lengths are
$O(h^{5/3}(n+|u|))=o(B)$. Empty $Qu\cap F$ is already
excluded by the test at $u$.

For the last conclusion suppose $|(Qu\cap F)t|\le j$ along a
subsequence for a fixed $j\ge1$. Use the same proof, replacing
the bound two by $j$ and the lower bound $c_0/3$ by
$c_0/(2j)$. At both selection steps use
[(AG12)](thm-prescribed-coordinate.md) with target $P$ and
terminal word $t'$. Its budget is
$O_j(h^2(n+|v|)+h|ut|)=o(B)$. This recovers the
[quadratic estimate](cor-quadratic-exceptions.md) with an
arbitrary positive support and a change of target by $u$.
