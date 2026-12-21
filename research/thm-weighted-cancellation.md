---
id: T-WEIGHTED-CANCELLATION
status: proved
statement: "Under (Q2)–(Q4), cubic delay is incompatible with independent count rows on I₀ on the small tests (Q7), or with their independence through n and ∑_{j∈J₀} l_j n^(−a_j)≤n^(1/2−η) for fixed η>0."
requires: [T-CYCLE-DENSITIES, T-LIGHT-EXCLUSION, T-TWO-DIRECTED-CYCLES]
---

# Cancelling several cycles at different scales

[Route](main-phases.md) · Uses [T-CYCLE-DENSITIES](thm-cycle-densities.md), [T-LIGHT-EXCLUSION](thm-light-exclusion.md), [T-TWO-DIRECTED-CYCLES](thm-two-directed-cycles.md)

<a id="global-weighted-cancellation"></a>

The point of [(Q6)](thm-cycle-densities.md) is that one word works for all blocks,
including blocks of different lengths. The following two tests
use different parts of the matrix of inverse counts.
Write $a_*=\min_{j\in J_0}a_j>0$, and set
$H=\bigcup_{i\in I_0}X_i$, $L=C\setminus H$.

**Theorem XXXIII.** In the setting of [Theorem XXXII](thm-cycle-densities.md) each of
the following assumptions gives a contradiction.

1. For some fixed $\xi,\eta>0$ the count rows on $I_0$ are
   independent on the columns $u_w$ satisfying
   $$
        |w|\le n^{2-\xi},\qquad
        |X_j\cap w^{-1}U|\le n^{a_j-\eta}
                                   \quad(j\in J_0).                 \tag{Q7}
   $$
2. The count rows on $I_0$ are independent on the tests
   through length $n$, and
   $$
               \sum_{j\in J_0} l_j n^{-a_j}
                                \le n^{1/2-\eta}                    \tag{Q8}
   $$
   for some fixed $\eta>0$.

The first assumption allows one to choose a fixed number of
reference tests with small supports on $L$. The second allows
arbitrary reference supports, charging the total remaining
mass directly.

*Proof.* In either case choose $b=|I_0|$ tests witnessing
independence. Apply [(L7)](thm-light-exclusion.md) successively to kill the $b$ cycles in
$H$, choosing pivots from the current outputs of these tests.
Call the resulting column operator $D$. Its lift has scalar
$M t+\lambda z$ on $(z,t)$, with nonzero integer $M$.
For either test, and through any fixed budget $n^{2-\delta'}$
with $\delta'>0$, these operations on inverse columns use
coefficient norm $n^{o(1)}$ and add at most $bn|g|$ letters
to the maximum of the input and reference budgets. This follows
by the estimate $2KB^2$ after [(L7)](thm-light-exclusion.md), with $K=n^{o(1)}$ from
[(Q3)](thm-cycle-densities.md). All bounds still apply through a fixed number of repetitions
separated by words of length at most $O(n^{2-\delta'})$.

Under (Q7) the absolute sum of the entries on $X_i$ in
**each column** of $D$ is at most
$n^{a_i-\eta+o(1)}$ for $i\in J_0$, decreasing $\eta$ to
at most $a_*$ if necessary. Indeed a coordinate unit column
has initial sum at most one on that cycle and each reference
has the stated bound, also after projecting through earlier
pivots. At a pivot the absolute sum increases by at most the
old sum times $n^{o(1)}$ plus the reference sum times the
old absolute sum on the pivot cycle. The latter multiplier
is $n^{o(1)}$ by induction on the same rule for cycles in
$H$, starting with [(Q3)](thm-cycle-densities.md) on references and one on unit columns.

Use $v$ from [(Q6)](thm-cycle-densities.md) for $z=\mathbf1_C$ and
$0<\theta<\min(\eta/2,1)$. For $T=D M_v$ on inputs supported
on $L$ the sum of absolute entries in the block from $X_j$
to $X_i$ is at most
$$
             l_j n^{a_i-a_j-\eta+\theta+o(1)} .
$$
Give a column $b'$ on $L$ the norm
$\sum_{j\in J_0}n^{-a_j}\|b'|_{X_j}\|_1$. For an independent
averaging exponent $s$, the expected norm after $T M_{g^s}$
is at most $n^{-\eta+\theta+o(1)}$ times the original norm,
by summing that block estimate. The exponent differences cancel
in the weighted norm. The identity on $L$ has sum of column
norms at most $n$, and a nonzero integer matrix has sum at
least $n^{-1}$ since $a_j\le1$. Thus any fixed number
$r>2/(\eta-\theta)$ of factors suffices for an identically
zero product with a common choice of rotations. Compose on
the right with $D$ and use the lift as in [(K10)](thm-two-directed-cycles.md). Its integer
scalar on $(u_w,1)$ has a nonzero constant term $M^{r+1}$
and differs from zero by at most
$n^{-\min(\xi,\theta)+o(1)}$ for $|w|\le n$ by [(N1)](thm-moving-levels.md).
This is the incidence contradiction.

Under (Q8) take $z=y|_L$, extended by zero to $C$.
We have $|z|\le n^{1/2-\eta+o(1)}$ by [(Q2)](thm-cycle-densities.md).
With $0<\theta<\min(2\eta,1)$, [(Q6)](thm-cycle-densities.md) gives
$$
                   zv(L)\le n^{-2\eta+\theta+o(1)} .
$$
Thus $zM_v D u_w$ has polynomially small magnitude for every
$|w|\le n$, since $\|D u_w\|_\infty\le n^{o(1)}$. Apply $yv$
to the lifted columns with $t_w=M+\lambda u_w$.
By [(N1)](thm-moving-levels.md), for some $\delta''>0$,
$$
      \left|\sum_{i\in I_0}(\rho_i/m)\,\mathbf1_{X_i} M_v D u_w
                                        -t_w\right|\le n^{-\delta''},
$$
where $\rho_i$ is the density of $y$ on $X_i$. All coefficients
of the unknown ratios and all right hand sides are integers
of magnitude $n^{o(1)}$ by [(Q3)](thm-cycle-densities.md) and the expression bound.
The minor argument of [(P6)](thm-three-directed-cycles.md) with at most $b+1$ rows makes this
system exactly consistent. Subtracting $\lambda$ again
contradicts the [incidence lemma](lem-incidence.md). $\square$
