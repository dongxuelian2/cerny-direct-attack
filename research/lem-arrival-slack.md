---
id: L-ARRIVAL-SLACK
status: proved
statement: "For the compatible-row filtration of (PF1), u=L−t−h>0, L≤c(S), any first-change observations of (PF12) satisfy dim W₀−1+∑_{1≤i<u}(z_i+max(0,rank T_i−1))≤r−u without a partition."
requires: [T-PAID-FLAG]
---

# Charging the failure of common arrival languages at arbitrary slack

[Route](main-budgets.md) · Uses [T-PAID-FLAG](thm-paid-flag.md)

The language restriction also gives a rank test **without**
a partition and before locating any first exit. Fix $F,h,t$
as in (PF1) and test $L\le c(S)$ with $u=L-t-h>0$. Then
$W_{u-1}\subseteq F$. Choose any $B$ available at $t$.
Take a list of column observations $v$. Let $l_v$ be the
first $j$ for which some generating row of $W_j$ takes a
value different from $\chi_B v$. Use those with
$1\le l_v<u$. These include first appearances, first
omissions, and first distinctions of equally occupied
coordinates. The clock includes all the chosen sources.
For the first changes from $B$ alone use just that source
throughout, including in $z_i$ and $W_0$. At each
$1\le i<u$ form the table
$$
 T_i[(Y,a),(b,v)]=(\chi_Y D_{ab}-\chi_B)v,\qquad
       t_Y+|a|=t+i,\quad |a|\ge1,\quad |b|=l_v-i,\quad l_v\ge i .
$$
With $z_i$ from (PF1), one has
$$
 \boxed{(\dim W_0-1)+
 \sum_{i=1}^{u-1}\bigl(z_i+\max(0,\operatorname{rank}T_i-1)\bigr)
                       \le r-u.}                               \tag{PF12}
$$
Indeed the rows $\chi_Y D_a$ used here already lie in $U_i$
since $a$ is nonempty. The column
$D_bv-(\chi_B v/D)\mathbf1^{\,T}$ annihilates $W_{i-1}$,
since every corresponding total time is below $t+l_v$
and the rows have mass $D$. Its evaluations give exactly
the displayed entries. Hence
$\operatorname{rank}T_i\le\dim U_i-\dim W_{i-1}=1+p_i$.
Summing through $u-1$ proves (PF12). For instance two
different nonempty sets of prefixes of shortest arrival
words at the same cut give nonproportional binary columns
when obtained by fixing their marked suffixes. This charges
a letter even if the two arrival depths differ. The use of
nonempty prefixes for each source prevents counting the
same direction again as a fresh arrival.

**A state graph test for fresh directions.** Give each state
$x$ the first time $\eta(x)$ at which it occurs in any of the
generating rows, including the later sources and their
continuations. Equivalently
$$
         \eta(x)=\min_Y\bigl(t_Y+\operatorname{dist}(Y,x)\bigr)
$$
in the ordinary directed state graph. At level $i\ge1$ let
$$
   J_i=\{x:\eta(x)=t+i,\quad
            1+\min_{yf=x}\eta(y)>\eta(x)\}.
$$
The minimum uses all incoming arrows. Every row in $U_i$
vanishes on $J_i$. Consequently $z_i$ is at least the rank of
the source rows with $t_Y=t+i$ restricted to $J_i$. This is
an additive charge in (PF12) obtained from distances alone.
In particular, if $B$ is the only initial source and a later
source beats even one distance from $B$ before $t+u$, some
$J_i$ in this interval is nonempty. Follow incoming arrows
of equality backwards until they stop. Ending at $B$ would
give a path contradicting the strict improvement.

For the two sources in the sharp family above, $x_k$ is at
distance $k$ from $B$ but occurs in $Y_*$ after only $k-1$
steps of the common clock. Indeed one must first enter
$x_1$ from $z$ and traverse the $X$ chain. This single
distance comparison already supplies the necessary unit in
(PF2) under the proposed delay $3m$ independently of which
pair merges last.

**What is still needed.** With a partition available, (PF2)
specifies the entire rank saving required. At zero allowance
the obstruction is simultaneous satisfaction of (PF6) for
every late arrival and (PF8) for the common alphabet. A
general proof would have to force an extra direction or a
shorter exit, or otherwise find a faster pair. For positive
allowance a single new direction need not suffice. Nor is a
suitable partition at the desired time automatic. In its
absence (PF1) and (PF3) apply to a proper test space, but
their dimension need not be $k+1$.
