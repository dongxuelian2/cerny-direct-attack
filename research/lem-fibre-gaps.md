---
id: L-FIBRE-GAPS
status: proved
statement: "In a synchronizing n-state DFA let B permute m≥2 parts transitively and K be a B-closed set of R≥1 points with fibres K_i. For each label k and y∈K take q≥1 B-words t sending K_k to y. Let L be the mean word length and d the mean of |K∖⋃_t Kt| over (k,y). Let φ be the linearly interpolated sum of the largest fibre sizes, capped at R. For full merging distances μ (diagonal zero) put H(i,j)=max_{x∈K_i,y∈K_j} μ(x,y). For a>0 at most R(d+φ(2qR(m+L)/a)) ordered pairs (x,y)∈K² have H(i,j)−μ(x,y)>a at their labels i,j."
requires: [D-DELETION-KERNELS]
---

# Comparing a pair with the worst pair in its two fibres

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md)

Let $\pi$ be the label map. Every $K_i=K\cap\pi^{-1}(i)$
is nonempty by closure and transitivity. Write $b_1\ge\cdots\ge b_m$
for their sizes in decreasing order. Put $\phi(0)=0$,
$\phi(j)=\sum_{i\le j} b_i$ for integers $1\le j\le m$,
interpolate linearly, and set $\phi(u)=R$ for $u\ge m$.
This gives a nondecreasing concave function.

A list for $(k,y)$ may repeat a word. Here $q$ is the common
list length and $L$ the arithmetic mean over all $mRq$ entries.
The union in the definition of $d$ uses just the list for
one $(k,y)$. The proof needs coverage of points by those
images. Different points can use different words.

## Fixing the first point

Use all words of the full alphabet to compute $\mu(x,y)$,
the minimum length of a merger, with $\mu(x,x)=0$. Between
that array and $H$ put
$$
 U(x,j)=\max_{z\in K_j}\mu(x,z),\qquad
 E(x,j)=H(\pi x,j)-U(x,j)\ge0 .
$$
Include pairs from the same part in all these definitions.
Write $S(i)=\sum_j H(i,j)$. For $b\in B$ one has
$H(ib,jb)\ge H(i,j)-1$ by acting on a maximizing pair.
Since the labels are permuted, $S(ib)\ge S(i)-m$. A directed
path of length at most $m-1$ in either direction gives
$$
 |S(i)-S(j)|\le m(m-1).                                  \tag{1}
$$

Fix $x\in K$. If $t$ sends $K_i$ to $x$ and induces the
permutation $\sigma$ of the labels, applying it to the
maximizers for $H(i,j)$ gives
$$
 U(x,j\sigma)\ge H(i,j)-|t|.
$$
Sum over $j$ and use (1). Thus
$\sum_j E(x,j)\le m(m+|t|)$. For this fixed $x$, average
over the $mq$ listed words with destination $x$, then sum
over $x$. We get
$$
 \frac1m\sum_k\sum_{v\in K} E(v,k)\le R(m+L).             \tag{2}
$$

## Fixing the second point

Now fix $k,y$ and a listed word $t$ with label permutation
$\sigma$. For each input label $i$, set
$$
 c_i=\max_{v\in K_i}\big(H(i\sigma,\pi y)-\mu(vt,y)\big).
$$
For each $v\in K_i$ we have $\mu(vt,y)\ge U(v,k)-|t|$,
since $K_k t=\{y\}$. Therefore
$$
 c_i\le H(i\sigma,\pi y)-H(i,k)+|t|+\max_{v\in K_i} E(v,k).
$$
The signed difference of the first two terms is important.
Sum before estimating it. Symmetry, the permutation of labels
and (1) give
$$
 \sum_i c_i\le m(m+|t|)+\sum_{v\in K} E(v,k).              \tag{3}
$$

Let $N(k,y)$ count output labels where **some** point
$x\in\bigcup_t Kt$ has $H(\pi x,\pi y)-\mu(x,y)>a$.
For each such label some $c_i$ exceeds $a$. All $c_i$ are
nonnegative, so add (3) over the list, divide by $a$,
and average over $(k,y)$. By (2),
$$
 \operatorname{mean}_{k,y} N(k,y)
 \le q(m+R)(m+L)/a\le 2qR(m+L)/a .
$$
For fixed $y$ the total number of bad $x$ is bounded, for
**every** $k$, by
$$
 |K\setminus\bigcup_t Kt|+\phi(N(k,y)).
$$
The first term counts the uncovered points one by one.
Averaging and using concavity proves the claim.

This comparison uses neither equal fibre sizes nor a choice of
one representative per label. The [reset application](thm-part-coverage.md)
uses the sum of the largest fibre sizes only at a single scale.
