---
id: L-RANK-PRODUCT
status: proved
statement: "In a strongly connected n-state DFA of diameter Δ let r(t) be minimum rank through t. For integers s,t,h≥0, T≥1 put L=s+t+TΔ, R=r(h), e=R−r(2h+L), d=1−(1−1/n)^T. Then r(L)−R≤e+(r(s)−R+e)(r(t)−R+e)/(Rd)."
requires: [L-SUFFIX-DOMINATION]
---

# A product of two rank differences

[Route](main-rank-ratios.md) · Uses [L-SUFFIX-DOMINATION](lem-suffix-domination.md)

All lengths count original letters. The reference word can
be much longer than the word constructed in this lemma.
Synchronization is unnecessary.

Choose words $a,b,u$ realizing the minima at $s,t,h$,
respectively, and put
$$
         X=Qa,\qquad Y=Qb,\qquad Z=Qu,\qquad |Z|=R.
$$
Only $a$ and $b$ occur in the word we construct. Its middle
factor will be a random suffix $v$ of length at most $T\Delta$.
There are two separate savings.

* In $X$, the points of $Za$ already belong to the image of
  the reference set. Only $E=X\setminus Za$ needs averaging.
* Among the fibres of $u$, only those meeting $Y$ at least
  twice can contribute an excess to the size of the new image.

*Proof.* Let $\mathcal D$ consist of those fibres meeting
$Y$ at least twice, and put $D=\bigcup_{F\in\mathcal D}F$.
Then
$$
 |E|=r(s)-|Za|\le r(s)-R+e,\qquad
 |\mathcal D|\le r(t)-|Yu|\le r(t)-R+e .
$$
For every word $c$ of length at most $L$,
$$
               \mathbf1_Z M_c b_D \le |\mathcal D|+e.               \tag{1}
$$
Indeed $|Zcu|\ge r(2h+L)=R-e$. The total excess of the
multiplicities from $Z$ over one on occupied outputs of
$cu$ is at most $e$.

When $E\ne\varnothing$, apply [(Q1)](lem-suffix-domination.md)
with first row $n\mathbf1_Z/R$ and second row $\mathbf1_E$.
Use shortest routes of length at most $\Delta$. With the
geometric factor $d$ the proof works for any integer $T\ge1$,
since the unused mass before each step is $n$ times the
parcel being removed. It gives words $v,w$ of length at most
$T\Delta$ with
$$
       \mathbb E\,\mathbf1_E M_v
           \le \frac{|E|}{Rd}\mathbb E\,\mathbf1_Z M_w .
$$
Append $b$ and test $D$, using (1). When $E$ is empty use the
empty word for $v$ and the same resulting bound of zero.

Write $m=R-|Yu|$ and $\lambda=|E|/(Rd)$. If
$\lambda>1$, the proposed upper bound on $r(L)-R$ is at
least $e+(r(t)-R+e)\ge r(t)-R$, since $r(t)\ge R-e$.
This case follows from $r(L)\le r(t)$.

Otherwise $Xvb\subseteq Y$ for each realization. At most
$R-|\mathcal D|-m$ points of this image lie outside $D$.
Inside $D$ the part from $Za$ has size at most
$|\mathcal D|+e$ by (1) with $c=avb$. Since
$|\mathcal D|\le r(t)-R+m$, we have
$$
 \begin{aligned}
 r(L)-R&\le\mathbb E|Xvb|-R\\
       &\le e-m+\lambda(|\mathcal D|+e)\\
       &\le e+\lambda(r(t)-R+e)-(1-\lambda)m.
 \end{aligned}
$$
Substitute the bound on $|E|$ to obtain the claim. $\square$

In particular with $s=t$ the error after the reference loss
is quadratic in $r(s)-R+e$. The precise role of the reference
length is visible in [the finite iteration](thm-finite-rank-loss.md).
