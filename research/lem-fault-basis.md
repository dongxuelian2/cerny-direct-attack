---
id: L-FAULT-BASIS
status: proved
statement: "For the transversal partition in (PF1) with L=3m≤c(S), t+h=2m+g−1 and k=n−s−g, any shortest first fault has length k+1. Its prefix rows X₀,…,X_i form an integral basis of the compatible (s+g)-rows at t+i for 0≤i≤k."
requires: [T-PAID-FLAG]
---

# A single word determines the allowable later directions

[Route](main-budgets.md) · Uses [T-PAID-FLAG](thm-paid-flag.md)

Fix a partition $\Pi$ as above, and just one $D$-set $B$ at
$t$. Let $\ell$ be the shortest length for which the counts
from $B$ fail to give exactly one per block. Assume $B$ is a
transversal, so $1\le\ell\le k+1$ by (PF1). Choose **any**
first failing word $w=f_1\cdots f_\ell$ and **any** block
$C$ missed at its end. A missed block exists because the
total count is $D$. Put
$$
 X_j=\chi_B D_{f_1\cdots f_j},\qquad
 Z_j=D_{f_{j+1}\cdots f_\ell}\chi_C^{\,T}
                   \qquad(0\le j<\ell).
$$
Here $Z_j$ is a zero-one column. Fix any block $C_0$ of the
partition and let $\lambda(x)=x(C_0)$,
$\psi_j(x)=xZ_j-\lambda(x)$. Then
$$
        \psi_j(X_l)=0\quad(l<j),\qquad
        \psi_j(X_j)=-1.                                         \tag{PF4}
$$
Indeed the shorter splice is a transversal and the diagonal
splice is the chosen failure. All $X_l$ here are transversals.

Let $F_{\mathbb Z}$ be the lattice of integer vectors with
equal block sums. It has rank $k+1$ by using one common sum
and all but one coordinate per block. By (PF4) the rows
$X_0,\ldots,X_{\ell-1}$ are part of an integral basis. More
precisely, put
$$
 R=\{x\in F_{\mathbb Z}:\psi_j(x)=0\ (0\le j<\ell)\}.
$$
The triangular evaluation matrix has determinant $\pm1$.
Subtracting the unique integral combination that reproduces
the evaluations gives
$$
 F_{\mathbb Z}= R\ \oplus\ \bigoplus_{j=0}^{\ell-1}\mathbb Z X_j,
 \qquad \operatorname{rank}R=k+1-\ell.                          \tag{PF5}
$$

Now test a proposed lower bound $L\le c(S)$ with
$u=L-t-h>0$. Necessarily $u\le\ell$. For every compatible
$D$-set $Y$ at time $t+i$ with $0\le i<u$ we have
$$
 \boxed{\chi_Y\ \in\
          R\ \oplus\ \bigoplus_{j=0}^{i+\ell-u}\mathbb Z X_j.}   \tag{PF6}
$$
In fact $Y$ is a transversal. For $j>i+\ell-u$ the splice
starting at $Y$ and using the marked suffix followed by at
most $h$ letters costs less than $L$. Its block counts must
be one. Thus $\psi_j(\chi_Y)=0$ there, and triangular back
substitution gives (PF6). The **same** residual lattice works
for all times and all new sets. The unspent allowance $k+1-u$
splits into a residual rank $k+1-\ell$ and an advance
of $\ell-u$ positions on the chosen word. This argument also
applies to every earlier set followed by any prefix ending by
$t+i$.

At $L=3m$, $t+h=2m+g-1$, the allowance is zero. For every
choice of the initial $B$, the word and the mark, we get
$\ell=k+1$ and
$$
    \boxed{\operatorname{span}_{\mathbb Z}
       \{\chi_Y:Y\text{ compatible of size }D\text{ at }t+i\}
            =\bigoplus_{j=0}^i\mathbb Z X_j
             \qquad(0\le i\le k).}                             \tag{PF7}
$$
For the reverse inclusion concatenate actual pair witnesses
with the prefix of the chosen word. In particular one may
disprove the proposed delay with a single later set outside
the indicated span. No search for a second short compression
word is required. At $i=0$ all such sets equal $B$.

## What zero allowance requires of the alphabet

Keep the zero allowance hypotheses, and write $A$ for the
block incidence matrix with columns indexed by $\Pi$. There
are functions $\sigma_1,\ldots,\sigma_k$ on the letters,
taking only the values $0,1,-1$, and rows $z(a)$ indexed
by the **last** letter such that
$$
 \boxed{\chi_B D_{a_1\cdots a_{k+1}} A-\mathbf1
              = \left(\prod_{i=1}^{k}\sigma_i(a_i)\right)
                        z(a_{k+1}).}                           \tag{PF8}
$$
The marked final letter and the omitted block stay together.
For each last letter all nonzero deviations have the same
pattern up to sign. If any block can receive at least three
inputs at this length, **all** the functions $\sigma_i$
take only $0,1$.

**Proof.** Take $z(a)=X_kD_a A-\mathbf1$. For $1\le i\le k$,
$X_{i-1}D_a$ is in the lattice through $X_i$ by (PF7).
Define $\sigma_i(a)$ as its coefficient at $X_i$. Lower
rows map into the preceding lattice. Thus the coefficient
of the last available basis row after any $i$ letters is
the product of these coefficients. For the final step, the
map $x\mapsto xD_a A-\lambda(x)\mathbf1$ annihilates
$X_0,\ldots,X_{k-1}$. This gives the formula with integer
coefficients and $\sigma_i(f_i)=1$. Change just one of the
first $k$ letters and use the original final letter. Its
$z$ has entries of both signs, with a $-1$ and a positive
integer, whereas no deviation can be below $-1$. Hence each
coefficient lies in $\{-1,0,1\}$. If some block can receive
at least three inputs, a $z(a)$ has an entry at least two
since its negative entries are at worst $-1$. A negative
coefficient anywhere would then give an impossible count by
changing that one letter and ending in $a$.

The same word gives coordinates on the **original smaller
rows**, which are generally outside the equal-sum lattice.
For $x\in\mathbb Z^Q$ use
$$
           x\longmapsto(xA,xZ_1,\ldots,xZ_k).                   \tag{PF9}
$$
This map is unimodular. Prescribe the block sums by assigning
them to one point per block. On the kernel of the block sums
the differences $X_j-X_0$ for $1\le j\le k$ are an integral
basis by (PF7), and their evaluations on the last $k$ columns
are triangular with diagonal $-1$. For every actual row
through $t$ the first $D$ entries are binary with exactly
$g$ vacancies and the remaining $k$ entries are binary by
safety, since the tested suffixes have length at most $k$.
The omitted test $Z_0$ could already be at the failure time.
Thus the original letters in these coordinates have to
preserve these restrictions on every early trajectory while
satisfying (PF8) at the larger size.
