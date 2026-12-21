---
id: L-FIT-COUNTS
status: proved
statement: "For nonnegative integer k-columns c≤K, K≥1, with |xc−1|≤e for x≥0 and C_k K^(2k)e<1, C_k=(10(k+1))^(4(k+1)), some nonnegative exact solution has sup error ≤C_k K^k e and change ≤(2k+2)C_k² K^(2k)e on every subcolumn of each nonnegative c in the lifted span satisfying the same fit."
requires: []
---

# Fitting small counts while controlling every part of a count

[Route](main-records.md)

<a id="global-count-adjustment"></a>

**Lemma XLIII.** Let $\mathcal S$ be a finite set of nonnegative
integral columns of height $k$, with entries at most $K\ge1$.
Suppose $x\ge0$ and $|x\cdot c-1|\le e$ for all $c\in\mathcal S$.
With $C_k=(10(k+1))^{4(k+1)}$, suppose $C_k K^{2k}e<1$.
There is an $x^*\ge0$ solving $x^*\cdot c=1$ on $\mathcal S$
with
$$
              \|x^*-x\|_\infty\le C_k K^k e .                      \tag{Z4}
$$
Furthermore, for any nonnegative column $c$ such that
$(c,1)$ belongs to the span of the $(c',1)$ for $c'\in\mathcal S$
and $|x\cdot c-1|\le e$,
$$
      x^*\cdot c=1,\qquad
       \sum_i |x_i^*-x_i|c_i\le (2k+2)C_k^2 K^{2k}e .               \tag{Z5}
$$
This controls the change on every $0\le p\le c$ even when
some entries of $c$ exceed $K$.

*Proof.* The empty family permits $x^*=x$. Otherwise write
$D$ for the matrix with rows $c^{\mathsf T}$ from $\mathcal S$.
Express $Dx$ using independent columns of $D$ with nonnegative
coefficients. This is possible by reducing positive supports
along dependencies until independent. The vector $\mathbf1$
belongs to their span. A minor witnessing the opposite, of
size $r+1$ for $r$ independent columns, has absolute value
at most $(r+1)! K^r e$ by subtracting $Dx$ in its last column.
This is less than one. On a nonsingular $r$-row restriction
the exact coefficients for $\mathbf1$ differ from the
nonnegative ones by at most $r! K^{r-1} e$ by Cramer's rule.
A nonzero exact coefficient has magnitude at least
$1/(r! K^r)$, so all are nonnegative. The case $r=0$
would give $e\ge1$.

Take $x^*$ nearest to $x$ in Euclidean norm among nonnegative
solutions. Then $v=x-x^*$ is in the cone of the signed rows
$\pm c^{\mathsf T}$ and the normals $-e_i$ for $x_i^*=0$,
identifying rows and columns here. Indeed a separating vector
would be a feasible direction from $x^*$ with positive scalar
product with $v$. Take an independent subfamily of these
normals with nonnegative coefficients for $v$ by the same
support reduction. Each coefficient is at most
$k! K^{k-1}\|v\|_2$ by integral minors. Pair with $x-x^*$.
The coordinate normals contribute nonpositively and the other
scalar products are at most $e$, giving (Z4).

Let $G$ be the set of coordinates positive in at least one
nonnegative solution. For each $i\in G$ some such solution
has entry at least $1/(k!K^k)$ there. An unused coordinate
can be set to one. After deleting unused coordinates the
solution polytope is bounded since each remaining coordinate
occurs with a positive integer coefficient. Maximize the
coordinate at a vertex and use integral minors. Every solution
satisfies the additional equation at $c$ by the augmented span
condition. Hence $c_i\le k!K^k$ on $G$. On the complement
$x_i^*=0$ and all changes have the same sign. Their absolute
contribution is at most $e$ plus the absolute sum of the
changes on $G$. This proves (Z5). $\square$

**Finite control.** [Coverage and reproduced counts](calc-count-transport.md) · [check_count_transport.py](../scripts/direct_attack/check_count_transport.py)
