---
id: T-TWO-GROUP-ROUNDING
status: proved
statement: "In the strongly connected synchronizing (AE10) setting, let ρ=n/|X|=O(1) for X=Qa, and y supported on X in the convex hull of xM_s through L have ‖y/ρ−1_X‖₁≤D, D≥1. If b≥n and D²L+D⁴b=o(n²), then |(Qv∩F)t|≥3 for all |v|,|t|≤b eventually."
requires: [L-HALF-INTEGERS, L-SUFFIX-DOMINATION, T-FORWARD-ERASURE]
---

# At least three outputs after rounding two groups

[Route](main-rank-ratios.md) · Uses [L-HALF-INTEGERS](lem-half-integers.md), [L-SUFFIX-DOMINATION](lem-suffix-domination.md), [T-FORWARD-ERASURE](thm-forward-erasure.md)

**Theorem LXV.** Consider a strongly connected synchronizing
sequence and nonempty proper targets $F$. Suppose $x\ge0$ of
mass $n$ satisfies [(AE10)](thm-selector-width.md). Let $X=Qa$ with
$\rho=n/|X|=O(1)$ and let $y$ be a convex combination of
$xM_s$ for $|s|\le L$, supported on $X$, with
$$
                 \|y/\rho-\mathbf1_X\|_1\le D,\quad D\ge1.
$$
Suppose $b\ge n$ and
$$
             D^2 L+D^4 b=o(n^2).                \tag{AF2}
$$
Then for all large $n$, for **every** $v,t$ with $|v|,|t|\le b$,
$$
                           |(Qv\cap F)t|\ge3.
$$
Either word may be empty.

*Proof.* Write $Y=y/\rho$ and $\mu=x(F)/\rho$. Routing a
largest atom of $x$ to $F$ gives $\mu$ bounded below by a
positive constant. Fix
$$
       \epsilon=\frac{1}{1000D},\qquad
       \tau=\frac{\epsilon}{100(M+2)},\qquad
       E=\{q\in X:|Y(q)-1|>\tau\}.
$$
Then $|E|\le D/\tau=O_M(D^2)$. Uniformly for words $w$
of length $O_M(D^2 b)$ we have
$$
                |YM_w b_F-\mu|=o(\epsilon) .                        \tag{AF3}
$$
Indeed the budget in [(AE10)](thm-selector-width.md) includes the initial $L$.
By (AF2), $D\sqrt{L+O_M(D^2 b)}/n=o(1)$.

To specify that integer, if $E$ is nonempty use [(Q1)](lem-suffix-domination.md) for
$x,\mathbf1_E$ with $T=\lceil4(M+1)|E|\rceil$. Here
$T=O_M(D^2)\le n$ for large $n$. Some suffix $s$ of length
at most $T\Delta$ has $E\cap s^{-1}F=\varnothing$, because
the expected count is at most $2|E|(M+1)/T\le1/2$.
Use the empty word for empty $E$. The count
$k=|X\cap s^{-1}F|$ is bounded by $2(M+1)$ by (AF3) and
the lower bound $1-\tau$ on the entries used. Thus
$|k-\mu|\le 2(M+1)\tau+o(\epsilon)$. The count $k$ is positive for
large $n$ by (AF3) and the positive lower bound for $\mu$.

Suppose now $|(Qv\cap F)t|\le2$ with $|v|,|t|\le b$.
The set $P=v^{-1}F$ is nonempty by [(AE10)](thm-selector-width.md).
It is proper for large $n$ whenever $Qvt$ has rank greater
than two. This last condition follows directly from [(AE10)](thm-selector-width.md).
Every atom of $xM_{vt}$ has bounded mass by routing it into
$F$ in at most $n-1$ more letters. Its total mass is $n$.

Construct $d$ starting at the empty word. As long as some
word of length at most $n+2b$ strictly reduces the current
image of $E$, append it. There are at most $|E|$ such steps
and $|d|=O_M(D^2 b)$. Partition $E$ according to the positions
in $Ed$. Any test with word $dwv$, $|w|\le n$, reads at most
two of these groups. Indeed the distinct positions of $Ed$
remain distinct under $wvt$, and each group read reaches
$(Qv\cap F)t$. Put $z_i$ equal to the sum of the $Y$-weights
in group $i$. Then
$$
       \sum_i \|z_i\|_{\mathbb R/\mathbb Z}
           \le\sum_{q\in E}|Y(q)-1|\le D .
$$
Use [Lemma LXIV](lem-half-integers.md) once for this list.

For each $w$ let $j$ be the number of inputs outside $E$
in $X$ read by $dwv$, and $I$ the set of groups read.
Again $j\le 2(M+1)$. Thus
$$
        \left|\sum_{i\in I}z_i-(k-j)\right|
                    \le 4(M+1)\tau+o(\epsilon)\le\epsilon.
$$
It follows that $j+\sum_{i\in I}z'_i=k$ exactly. On $Xd$ put
one unit for each input of $X\setminus E$ at its final
position, and add $z'_i$ at the position of group $i$.
After division by $k$ this row solves the incidence equations
for $P$ through length $n$, a contradiction. $\square$

**Finite control.** [Coverage and reproduced counts](calc-count-transport.md) · [check_count_transport.py](../scripts/direct_attack/check_count_transport.py)
