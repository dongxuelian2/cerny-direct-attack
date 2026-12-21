---
id: T-PHASE-MASS
status: proved
statement: "In Theorem XXXII, the mass of y on cycles with a_i>0 eventually exceeds n^ε for some fixed ε>0. There are at least two such cycles, even with dependent count rows for the other cycles."
requires: [L-COUNT-SEPARATION, T-CYCLE-DENSITIES]
---

# Polynomial mass on the exceptional cycles

[Route](main-phases.md) · Uses [L-COUNT-SEPARATION](lem-count-separation.md), [T-CYCLE-DENSITIES](thm-cycle-densities.md)

**Theorem XXXV.** In the setting of [Theorem XXXII](thm-cycle-densities.md) the mass of
$y$ on $L=\bigcup_{i\in J_0} X_i$ must exceed a fixed positive
power of $n$ eventually. In particular
$$
                         |J_0|\ge2 .                               \tag{R1}
$$
This applies with arbitrary dependencies among the count rows on
$H=\bigcup_{i\in I_0}X_i$.

*Proof.* Suppose on a subsequence that $z=y|_L$, extended by
zero, has $|z|\le n^{o(1)}$. Write
$y-z=\sum_{i\in I_0}\rho_i\mathbf1_{X_i}$ and apply [Lemma XXXIV](lem-count-separation.md) to the column
$\beta=(m,(\rho_i)_{i\in I_0})^{\mathsf T}$ of [(N1)](thm-moving-levels.md).
Extract limits of $\log l_i/\log n$. Let $P$ consist of
the indices in $I_0$ with limit one. For $i\notin P$ the gap
$1-\lim(\log l_i/\log n)+a_i$ is strictly positive. Choose
$\theta>0$ smaller than all these gaps and less than $1/2$.
Take the word $v$ of [(Q6)](thm-cycle-densities.md) for $z$, and write $Z=zv$. Thus
$$
 \begin{gathered}
             |v|=O(n^{2-\theta}),\qquad |Z|\le n^{o(1)},\\
             \sum_{i\notin P}Z(X_i)\le n^{-c_1}
 \end{gathered}                                                      \tag{R2}
$$
for some fixed $c_1>0$. With $z=0$ take $v$ empty. The set $P$
is nonempty by the bounded densities and total mass.

For $|w|\le n$ and $0\le j\le n^{3/2}$ define the integral row
$$
 b(j,w)=\left(1,\left(-\mathbf1_{X_i} M_v M_{g^j} u_w
                                          \right)_{i\in I_0}\right).
$$
Its entries have magnitude $n^{o(1)}$ by [(Q3)](thm-cycle-densities.md). By [(N1)](thm-moving-levels.md) and
(R2), for a fixed $c_2>0$ we have
$$
     b(j,w)\beta =
           \sum_{i\in P} Z|_{X_i}M_{g^j}u_w+O(n^{-c_2}).             \tag{R3}
$$
The rows restricted to individual cycles are extended by zero.

## Isolating one group

For $i,i'\in P$ pass to limits of
$\log(\gcd(l_i,l_{i'}))/\log n$. Group together indices with
limit one. This is an equivalence relation. Indeed the gcd of
two divisors $d_1,d_2$ of $l$ is at least $d_1d_2/l$.
For a group $G$ let $L_G=\operatorname{lcm}_{i\in G}l_i$.
Then $L_G=n^{1+o(1)}$ and $L_G/l_i=n^{o(1)}$ for $i\in G$,
by adjoining the bounded number of periods in turn.
For $i\in P\setminus G$ we have
$$
                      l_i/\gcd(l_i,L_G)\ge n^{c_3}                 \tag{R4}
$$
for some common $c_3>0$, since $L_G$ is a subpower multiple of
any one period from $G$.

For $0\le j<L_G$ fix this residue and choose $r$ uniformly from
$0,\ldots,\lfloor n^{1/4}\rfloor-1$. On a cycle $i$ outside the
group in $P$, the chance of any prescribed residue of $j+rL_G$
modulo $l_i$ is $O(n^{-1/4}+n^{-c_3})$ by (R4).
There are at most $n^{o(1)}$ test points on $X_i$ by [(Q3)](thm-cycle-densities.md).
Since $|Z|\le n^{o(1)}$, the expected combined contribution of
all these outside cycles is polynomially small. Choose $r$
giving at most this expectation and put $b_G(j,w)=b(j+rL_G,w)$.
The chosen exponent is at most $n^{3/2}$ for large $n$.
With a fixed $c_4>0$ we obtain
$$
 b_G(j,w)\beta=D_G(j,w)+O(n^{-c_4}),\qquad
 D_G(j,w)=\sum_{i\in G} Z|_{X_i} M_{g^j}u_w.                        \tag{R5}
$$
Extend $b_G$ periodically with period $L_G$. Since $D_G$ has
that period, (R3) and (R5) imply
$b(j,w)-\sum_G b_G(j,w)\in V$ throughout the window, by
[Lemma XXXIV](lem-count-separation.md). Consequently
$$
             b(j,w)\beta'=\sum_G b_G(j,w)\beta'.                    \tag{R6}
$$

## Summing with a small number of errors

For each $G,w$ let $E$ consist of the residues $j<L_G$ with
$b_G(j,w)\notin V$. Each has $D_G(j,w)\ge n^{-o(1)}$
by (R5), nonnegativity and [Lemma XXXIV](lem-count-separation.md). On the other hand
$$
       \sum_{j=0}^{L_G-1}D_G(j,w)=
          \sum_{i\in G} Z(X_i)(L_G/l_i)\,\mathbf1_{X_i}u_w
                                     \le n^{o(1)} .
$$
Thus $|E|\le n^{o(1)}$. Outside $E$ the values $D_G$ are at
most $n^{-c_5}$ with a fixed $0<c_5<\min(\gamma,c_4)$.

Delete from $Z$ all entries at most $n^{-c_5/2}$, calling the
result $Z'$. On the complement of $E$ all its contributions
to $D_G$ vanish, since the terms are nonnegative. On $E$ the
change per residue is at most $n^{-c_5/2+o(1)}$ by [(Q3)](thm-cycle-densities.md).
Define $B_G(w)=\sum_{j\in E}b_G(j,w)$, of norm at most
$n^{o(1)}$. Summing (R5) over $E$ now gives, with fixed $c_6>0$,
$$
 B_G(w)\beta=\sum_{i\in G} (L_G/l_i) Z'(X_i)\,\mathbf1_{X_i}u_w
                                                 +O(n^{-c_6}).       \tag{R7}
$$
The truncation is common to all tests. It allows summation over
a period of order $n^{1+o(1)}$ while paying for $n^{o(1)}$
errors.

## Exact means

The row of values $B_G(w)\beta'$ over $|w|\le n$ belongs to
the span of the count rows $\mathbf1_{X_i}u_w$ for $i\in G$.
Indeed choose independent count rows spanning those rows.
Any minor testing an increase of rank on adjoining
$B_G(w)\beta'$ expands to $b_*\beta'$ with $b_*$ integral
of norm $n^{o(1)}$. With $\beta$ in place of $\beta'$ the
same minor is polynomially small by (R7), by subtracting the
linear combination of count rows there before expanding.
Thus $b_*\in V$, and the tested minor vanishes. This also covers
count rank zero.

Take $j$ to be the sum of independent uniform residues, one for
each $L_G$. This lies in the window of (R3) and is uniform modulo
each $L_G$. The mean of $b_G(j,w)\beta'$ is
$B_G(w)\beta'/L_G$ since the omitted rows lie in $V$.
The right hand side of (R6) therefore averages to a linear
functional of $u_w$. On the left, averaging gives the first
entry of $\beta'$ plus another linear functional of $u_w$.
The first entry is nonzero, contradicting the [incidence lemma](lem-incidence.md).
This proves the mass assertion. With just one index in $J_0$,
[(Q4)](thm-cycle-densities.md) gives $a_i=1$ there and [(Q2)](thm-cycle-densities.md) gives $|z|\le n^{o(1)}$.
This proves (R1). $\square$
