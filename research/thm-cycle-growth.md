---
id: T-CYCLE-GROWTH
status: proved
statement: "For fixed k, strongly connected synchronizing complete DFAs with a k-cycle-count permutation letter and maximum letter indegree n^o(1) have reset length ≤n^(3−1/(2^(k+1)−1)+o(1))."
requires: [L-FIBRE-PRICE, L-CYCLE-COUNT]
---

# Growing the count space for any number of cycles

[Route](main-cycles.md) · Uses [L-FIBRE-PRICE](lem-fibre-price.md), [L-CYCLE-COUNT](lem-cycle-count.md)

<a id="cycle-growth"></a>

Fix $1\le|F|\le A$, $F\ne Q$. Put
$$
    B=k!AD,\qquad B_j=B^{2^{j-1}},\qquad
    \Pi_m=\prod_{j=1}^m B_j=B^{2^m-1}.
$$
Start with the zero space. At dimension $m$, keep a basis matrix $V$
with columns $V_F(w_j)$ for which $|w_j^{-1}F|\le B_j$ and
$|w_j|\le jn$. Write $W$ for its span. Stop when $W$ contains a strictly
positive vector. Until then one of the following operations applies.

**Case I. The nonnegative cone meets $W$ at zero alone.**
There exists an integer row $d$ with
$$
                 dV=0,\qquad 1\le d_i\le k!\Pi_m .                \tag{8}
$$
Separate the probability simplex from $W$ and rescale the separating
row to get feasibility over the reals. Minimize the coordinate sum
under $dV=0$ and $d_i\ge1$ and choose a vertex of the compact
minimizing face. Use the $m$ equations and $k-m$ additional independent
tight constraints. After clearing the absolute determinant, Cramer's
rule bounds each coordinate by $k!\Pi_m$. For $m=0$ take all ones.

Choose a shortest $w$ with $V_F(w)$ outside $W$. It exists through
length $n$ by Section 2. Writing $w=fv$ gives $dNM_v b_F=dN b_F$.
Positivity of $d$ thus bounds $|v^{-1}F|$ by $Ak!\Pi_m$, so
$|w^{-1}F|\le B\Pi_m=B_{m+1}$. Insert this column.

**Case II. A nonzero nonnegative vector belongs to $W$.**
Choose $V\alpha\ge0$ of maximal support $I$. This support is proper
by the stopping rule, and addition shows it contains every nonnegative
support in $W$. The column
$$
            b=P\sum_{j=1}^m\alpha_j(M_{w_j}-I_n)b_F
$$
is nonnegative and positive exactly on the cycles in $I$.
Strong connectivity gives a letter $f$ sending some point from outside
these cycles into them. Then $NM_f b$ is nonnegative and positive at
a new index, forcing it outside $W$. Writing $P=\sum_p\mu_p M_p$ gives
$$
      NM_f b=\sum_{p,j}\mu_p\alpha_j\big(V_F(fpw_j)-V_F(fp)\big).
$$
Choose one actual column on the right outside $W$. The averaging words
are permutations of length at most $n-k$, so the new inverse set has
size at most $DB_m\le B_{m+1}$ and its word costs at most $(m+1)n$.
The coefficients $\alpha_j$ serve to locate one independent column.
Only the resulting basis enters the final determinant estimate.

**Cost.** Each operation increases the dimension. After at most $k$
insertions, (6) and (7) apply with
$$
 e=2^k-2,\qquad T\le k\,k! B^e,\qquad H=(k+1)n .
$$
Indeed the smallest exponent omitted in a product in (6) is one.
Taking $A=8s$ and $J=k\,k!(8k!D)^e$, use
$\gamma=1/(2Js^e\sqrt H)$ in (1). This gives
$$
 \operatorname{rt}\le 16384 nHJ^2 s^{2e+2}+(r-2)\binom n2.
$$
Put $p=2e+3=2^{k+1}-1$ and $u=(HJ^2/n^2)^{1/p}$. For $u<1$ use
$r=\lceil nu\rceil$ and $s\le1/u$. Here $nu\ge n^{1-1/p}>1$.
For $u\ge1$ use the pair bound. With an absolute implicit constant,
$$
         \operatorname{rt}=O\left(n^3\min\{1,u\}\right).           \tag{9}
$$
For fixed $k$ this gives $O_k(n^{3-1/p}D^{2e/p})$. For bounded $D$,
$\log J=O(2^k k\log(k+1))$. When $k\le(1-\eta)\log_2\log n$,
$\log J=o(\log n)$ and $p=o(\log n)$, so $u\to0$.
