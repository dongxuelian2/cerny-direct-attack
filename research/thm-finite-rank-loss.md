---
id: T-FINITE-RANK-LOSS
status: proved
statement: "In a strongly connected n-state DFA of diameter Δ let r be minimum rank by length. For integers 0≤s≤H, H,T≥1 put D=r(s)−r(H), U=r(H)(1−(1−1/n)^T), sᵢ=2^i(s+TΔ)−TΔ. If D≤U/64 then r(sᵢ)−r(h)≤(U/8)(8D/U)^(2^i)+10Dh/H for every integer i≥0 and sᵢ≤h≤H. Thus r(t)−r(h)≤n^(−2)+10Dh/H when 2(s+TΔ)log₂(2n)≤t≤h≤H."
requires: [L-RANK-PRODUCT]
---

# A finite linear bound on a rank interval

[Route](main-rank-ratios.md) · Uses [L-RANK-PRODUCT](lem-rank-product.md)

Here all time parameters indexing ranks are integers. There
is no synchronization hypothesis or limiting profile. If the
total loss $D$ is small compared with $U$, a short initial
part of the interval suffices to obtain a bound linear in
the later length, with the coefficient $10D/H$. Two
different iterations enter the proof.

## Varying the reference length

Write $b=T\Delta$. Fix any $a\ge s$ with $L=2a+b\le H$ and
put $d=r(a)-r(L)$. We first prove
$$
        r(L)-r(h)\le 4d^2/U+5D h/H\qquad(L\le h\le H).              \tag{2}
$$
The case $D=0$ is immediate, so we can assume $n\ge2$.
Put $F(h)=r(L)-r(h)$, and compare $h$ with $h'=2h+L$
whenever $h'\le H$. With $e=r(h)-r(h')$, the
[product inequality](lem-rank-product.md) at $a,a,h$ gives
$$
            F(h)\le e+(d+F(h)+e)^2/U.
$$
If $e\ge F(h)$ then $F(h')\ge2F(h)$. Otherwise use
$(d+2F(h))^2\le2d^2+8F(h)^2$ to obtain, in both cases,
$$
       F(h')\ge 2F(h)-2d^2/U-8F(h)^2/U.
$$

Set $B=4d^2/U$, $W(h)=F(h)-B$. Since $d\le D\le U/64$,
$B\le U/32$. Substituting $F(h)^2\le2W(h)^2+2B^2$ gives
$$
             W(h')\ge 2W(h)(1-8W(h)/U).
$$
Indeed the remaining constant is $B/2-16B^2/U\ge0$.
For $W(h)>0$ this is growth by a factor at least $7/4$.
Run the recursion $h_0=h$, $h_{j+1}=2h_j+L$ until the
last $h_J\le H$. Then
$$
 \sum_{j<J}8W(h_j)/U\le (8/U)(4/3) W(h_J)\le 1/6.
$$
Thus the product of the factors $1-8W(h_j)/U$ is at
least $5/6$. Since $h_{J+1}>H$ and $L\le h$,
$$
     W(h)\le (6/5)2^{-J}D\le (24/5)D h/H .
$$
If $W(h)\le0$, (2) holds directly. This proves (2).

## Varying the starting length

Now $s_0=s$ and $s_{i+1}=2s_i+b$. Set $v=8D/U\le1/8$.
We prove the stated estimate by induction. At $i=0$ the
first term already equals $D$. For $i\ge1$ and $s_i\le h\le H$,
put $z=8(r(s_{i-1})-r(s_i))/U$ and $w=v^{2^{i-1}}$.
The induction hypothesis implies
$$
      0\le z,w\le1/8,\qquad z-w\le 80D s_i/(UH).
$$
The derivative of $z^2/2$ on this interval is at most $1/8$.
Apply (2) with $a=s_{i-1}$ to get
$$
 \begin{aligned}
 \frac8U(r(s_i)-r(h))
    &\le z^2/2+40D h/(UH)\\
    &\le w^2/2+10D s_i/(UH)+40D h/(UH)\\
    &\le v^{2^i}+80D h/(UH).
 \end{aligned}
$$
This proves the induction. Take the least $i$ with
$2^i\ge\log_2(2n)$. Then $s_i\le 2(s+b)\log_2(2n)$ and
$(U/8)v^{2^i}\le n^{-2}$, proving the last assertion by
monotonicity. $\square$

At $T=n$ the denominator $U$ is at least $r(H)/2$.
A smaller $T$ shortens the initial length when $D$ is
small. For the resulting obstruction on strongly connected
synchronizing automata see [the rank gap](cor-rank-gap.md).
