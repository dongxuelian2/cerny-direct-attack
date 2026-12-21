---
id: L-CAPACITY-PRODUCT
status: proved
statement: "In a strongly connected n-state DFA of diameter Δ with minimum rank r and fibre capacity C, for integers s,t,h≥0, T≥1 and L=s+t+TΔ, one has r(L)−C(h)≤(r(s)−C(h+L))[r(t)−C(h)]₊/(C(h+L)(1−(1−1/n)^T))."
requires: [L-FIBRE-CAPACITY, L-SUFFIX-DOMINATION]
---

# A product bound with a fractional reference

[Route](main-rank-ratios.md) · Uses [L-FIBRE-CAPACITY](lem-fibre-capacity.md) and [L-SUFFIX-DOMINATION](lem-suffix-domination.md)

Two optimizations at different lengths replace the single
reference word in [L-RANK-PRODUCT](lem-rank-product.md).
The upper bound on the new rank is relative to the capacity
at the shorter horizon.

*Proof.* If $r(t)\le C(h)$ use $r(L)\le r(t)$. Otherwise
choose $a,b$ minimizing rank at $s,t$, respectively, and
write $X=Qa$, $Y=Qb$, $C_+=C(h+L)$. Let $z$ have mass
$C_+$ with at most unit mass on each fibre through $h+L$.
Then
$$
              e=\mathbf1_X-zM_a\ge0,\qquad |e|=r(s)-C_+ .
$$
Apply [(Q1)](lem-suffix-domination.md) to $nz/C_+$ and $e$,
with the geometric factor $d_T=1-(1-1/n)^T$ and routes
through $\Delta$. This gives a random $|v|\le T\Delta$
such that for each fibre $F$ through $h$,
$$
             \mathbb E e M_{vb} b_F\le |e|/(C_+ d_T).
$$
Indeed on the other side of (Q1) the longer word followed
by $b$ and the test of $F$ still fits through $h+L$.
For $e=0$ use the empty word. The term from $zM_a$ reads
at most one for every realization.

By finite linear programming duality there is a fractional
cover of $Q$ by fibres through $h$ of total cost $C(h)$.
Intersect the sets with $Y$ and thin them further to cover
every point of $Y$ with weight exactly one. For instance
at each point split a covering set into two copies of the
required weights, deleting that point on the excess part.
Keep empty sets so the total cost is unchanged. Write
$\lambda_S$ for the resulting weights on subsets of $Y$.
The number $m$ below is the total weight of the empty sets.
Then
$$
  m=\lambda_{\varnothing},\qquad
  \sum_{|S|\ge2}\lambda_S
           \le \sum_{|S|\ge1}(|S|-1)\lambda_S=r(t)-C(h)+m .
$$
For $\theta=|e|/(C_+d_T)$, the expected number of points
of $Xvb$ in $S$ is at most $1+\theta$, and at most one for
singletons. If $\theta\le1$, exact coverage gives
$$
 r(L)-C(h)\le \mathbb E|Xvb|-C(h)
    \le -m+\theta(r(t)-C(h)+m)\le\theta(r(t)-C(h)).
$$
If $\theta>1$ the result follows from $r(L)\le r(t)$.
$\square$
