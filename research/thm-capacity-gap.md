---
id: T-CAPACITY-GAP
status: proved
statement: "In a strongly connected synchronizing n-state DFA, n≥2, let C(h) be fibre capacity through h, Δ the state diameter and r the minimum rank. Suppose v has a fibre P≠Q meeting every image through B, with |v|+B≤h. For integers s≥0, T≥1, s+TΔ≤B, put D=r(s)−C(h), d=1−(1−1/n)^T. If D<C(h)d then r(t)−r(t+j(n+s))≥j for all integers t,j≥0 with t+j(n+s)≤B−TΔ. Hence D≥min(C(h)d,⌊(B−TΔ−s)/(n+s)⌋)."
requires: [L-FIBRE-CAPACITY, L-SUFFIX-DOMINATION, L-INCIDENCE]
---

# From small surplus to a reusable unavoidable fibre

[Route](main-rank-ratios.md) · Uses [L-FIBRE-CAPACITY](lem-fibre-capacity.md), [L-SUFFIX-DOMINATION](lem-suffix-domination.md) and [L-INCIDENCE](lem-incidence.md)

The word $v$ can be long. Once one singleton has been found
on the short image, each subsequent rank drop uses at most
$n+s$ letters, with no further occurrence of $v$ required.

*Proof.* Write $C=C(h)$ and let $z$ attain this mass, so
every fibre through $h$ has $z$-mass at most one. Choose
$X=Qa$ realizing $r(s)$, and split
$$
           \mathbf1_X=zM_a+e,\qquad e\ge0,\quad |e|=D .
$$
For $D>0$ apply [(Q1)](lem-suffix-domination.md) with
$nz/C,e$, routes of length at most $\Delta$ and $T$ steps.
Its geometric sum works for all $T$ since the unused mass
before each step is $n$ times the next parcel. The random
suffix $b$ has $|b|\le T\Delta$ and
$$
   \mathbb E eM_b b_P\le D/(Cd).
$$
Indeed the other side tests the row $z$ against a fibre
through $T\Delta+|v|\le h$. For $D=0$ take $b$ empty.
Also $zM_{ab}b_P\le1$. If $D<Cd$, then
$$
                \mathbb E\,\mathbf1_X M_b b_P<2 .
$$
Each reading is at least one by unavoidability of $P$
applied to $ab$. Fix a realization with $X\cap b^{-1}P=\{p\}$.
Then
$$
              p\in Qwa\qquad (|w|+s+T\Delta\le B),               \tag{5}
$$
since $Qwab$ must meet $P$.

For any current word $w$ with $|w|+n+s\le B-T\Delta$
put $S=Qw$. If $|X|>1$, the set $a^{-1}\{p\}$ is proper.
All its inverse tests of length through $n$ on $S$ are
nonempty by (5). Some test has size at least two by
[incidence](lem-incidence.md), since otherwise the all-ones
row solves the count-one equations. Appending its word and
$a$ gives a strict decrease. If $|X|=1$, (5) alone would
not give this conclusion. In that case $ab$ is a reset to
a state of $P$, and appending a route outside $P$ costs at
most $n-1$. Hence $s+n+T\Delta>B$, and there is no allowed
positive $j$.

Start at a word attaining $r(t)$ and repeat $j$ times. The
last length bound is $t+j(n+s)\le B-T\Delta$. Taking $t=s$
and using $r(h)\ge C$ proves the last assertion. $\square$

## Obtaining the input from a set of bounded size

Suppose a nonempty proper $k$-set $F$ meets every image
through $h$ and set $B=\lfloor h/k\rfloor$. Let
$m_i=\min_{|w|\le iB}|Qw\cap F|$ for $0\le i\le k$.
Since $m_0=k$ and $m_k\ge1$, some $m_i=m_{i+1}$. Choose
$v$ at the earlier minimum. Every member $p$ of $Qv\cap F$
belongs to $Qwv$ for $|w|\le B$, by nesting and the later
minimum. Thus $P=v^{-1}\{p\}$ works if $|Qv|>1$. When
$B\ge n$, a reset of length at most $iB$ could be followed
by a route out of $F$, which excludes the remaining case.

For $h=\Theta(n^2)$, bounded $k$, $C(h)=\Omega(n)$ and
$s=o(n^2)$, choose $T=\lfloor B/(4\Delta)\rfloor$.
Then $Cd=\Omega(n)$ even at linear diameter, so
$$
                      r(s)-C(h)=\Omega(n^2/(n+s)).                 \tag{6}
$$
The constants in this statement are independent of $s$.
The comparison with a shorter length $t$ in the theorem
allows a separate starting image for the successive drops.
