---
id: L-CYCLE-COUNT
status: proved
statement: "For independent integral cycle-count change columns V_j bounded entrywise by B_j≥1, j=1,…,m, whose span contains a positive vector, Vξ≥1 has a solution with ‖ξ‖₁≤m!∑_j∏_{i≠j}B_i."
requires: [D-CYCLE-DATA]
---

# How an integer count detects a change of mass

[Route](main-cycles.md) · Uses [D-CYCLE-DATA](def-cycle-data.md)

<a id="cycle-counts"></a>

Let $C_i$ be the cycles of the permutation letter $a$, $c_i=|C_i|$,
and $(Nb)_i=\sum_{q\in C_i} b_q$. For a nonempty proper $F$ define
$$
       V_F(w)=N(M_w-I_n)b_F
             =\big(|C_i\cap w^{-1}F|-|C_i\cap F|\big)_{i=1}^k .
$$
Three elementary facts connect these integer columns to (1).

**Eventual span by length $n$.** The span of $(M_w-I_n)b_F$ through
length $j$ starts at zero and grows until invariant, by
$M_{fw}-I_n=M_f(M_w-I_n)+(M_f-I_n)$ for a letter $f$.
Equality at consecutive lengths gives stabilization, hence length $n$
suffices. Resets ending inside and outside $F$ exist by synchronization
and strong connectivity. Subtracting their columns gives $\mathbf1$.
Thus the span of $V_F(w)$ through length $n$ contains $(c_i)_i$.

**Averaging within cycles.** Choose independent uniform integers $J_i$
from $0$ through $c_i-1$ and set $P=\mathbb E M_{a^{\sum_i J_i}}$.
Each residue modulo $c_i$ is uniform. Thus $Pb$ equals $(Nb)_i/c_i$
on $C_i$ and every word used has length at most $n-k$.

**Coefficient bound.** Let $V$ have independent columns $V_F(w_j)$,
$j=1,\ldots,m$, with entries in column $j$ bounded in absolute value by
$B_j\ge1$. If their span contains a strictly positive vector, there is
$\xi$ satisfying
$$
 V\xi\ge\mathbf1,\qquad
 \|\xi\|_1\le T:=m!\sum_{j=1}^m\prod_{i\ne j}B_i .                 \tag{6}
$$
Minimize $\mathbf1^{\mathsf T}V\xi$ on $V\xi\ge\mathbf1$.
Injectivity makes the minimizing face compact. At a vertex take $m$
independent tight rows. Cramer's rule gives (6) because the denominator
is a nonzero integer and the replaced column consists of ones.

If $|w_j|\le h$, this proves for every $x$ of mass $n$ that
$$
          \max_{|w|\le h+n}|xw(F)-x(F)|\ge 1/(2T).                  \tag{7}
$$
Indeed $P\sum_j\xi_j(M_{w_j}-I_n)b_F$ is at least $1/c_i$ on $C_i$,
so pairing with $x$ gives at least one. Each summand before weighting
compares two averages of tests through length $h+n$. Their difference
is bounded by twice the left side of (7).

The issue is now the size of the inverse sets in a basis. There are
two ways to control it. Sections 3–4 grow a basis one column at a time.
Section 5 bounds every inverse set through length $n$ at once.
