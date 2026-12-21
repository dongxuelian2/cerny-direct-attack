---
id: T-LARGE-ATOMS
status: proved
statement: "Under Theorem XXXVIII with I={i:ξ_i=1,a_i=0}, J its complement, L the union over J, γ=lim log(1+y(L))/log n and α_L=max(0,max_{j∈J}(ξ_j−a_j)), a target U missing all ξ_j<1 with I-count rows through n independent or of rank one forces γ+α_L≥1."
requires: [T-LONG-PERIODS, T-WEIGHTED-CANCELLATION]
---

# Counting large atoms by reading a whole period

[Route](main-phases.md) · Uses [T-LONG-PERIODS](thm-long-periods.md), [T-WEIGHTED-CANCELLATION](thm-weighted-cancellation.md)

<a id="global-sparse-large-atoms"></a>

**Theorem XXXIX.** Use the setting and notation of Theorem
XXXVIII. Write $H=\bigcup_{i\in I}X_i$, $L=C\setminus H$.
Define two exponents, extracting the indicated limit,
$$
  \gamma=\lim\frac{\log(1+y(L))}{\log n},\qquad
  \alpha_L=\max\big(\{0\}\cup\{\xi_j-a_j:j\in J\}\big).
$$
We have $0\le\gamma\le\alpha_L<1$. Choose any one target
$U=U_F$ with $U\cap X_j=\varnothing$ whenever $\xi_j<1$.
Such targets exist by disjointness and the size of $\mathcal F$.
Write $u_w=\mathbf1_{w^{-1}U}|_C$ and
$c_i(w)=\mathbf1_{X_i}u_w$. If the rows $(c_i(w))_{|w|\le n}$
for $i\in I$ are independent or have rank one, then
$$
                         \gamma+\alpha_L\ge1 .                       \tag{R26}
$$

In particular (R26) holds whenever $|I|=2$. With four cycles
we must have exactly two indices in $I$ and two in $J$, both
of the latter with $a_j>0$. Their two exponents $a_j$ have
sum at least one. At least one of them satisfies
$\xi_j-a_j\ge1/2$. These conclusions use [(Q4)](thm-cycle-densities.md), [(R20)](thm-long-periods.md) and (R26).
The distinction between the actual mass and the upper bound
on attainable mass will be useful when the two differ.

## Two consequences of the density estimates

*Proof.* Write $B=1+y(L)$. For every fixed subquadratic
window and any word $s$ in it,
$$
           ys(L)\le n^{\alpha_L+o(1)},\qquad
    |\{x\in X_i:xs\in L\}|\le n^{\alpha_L+o(1)}
                                      \quad(i\in I).                \tag{R27}
$$
The first bound follows from [(Q2)](thm-cycle-densities.md), also giving the bounds
on the two exponents. For the second, attain the first
maximum in [(Q2)](thm-cycle-densities.md) on $X_i$ and average on the cycles before
applying $s$. This supplies uniform density at least
$n^{-\eta}$ there. The resulting mass on $L$ is at most
$n^{\alpha_L+\eta+o(1)}$ by the upper bounds in [(Q2)](thm-cycle-densities.md).
Let $\eta$ decrease to zero.

Suppose $\gamma+\alpha_L<1$ and fix
$\alpha_L<t<1-\gamma$. For every nonnegative row $r$ on
$C$ there is a word $s$ preserving $C$, of length at most
$2 n^{1+t}$, with
$$
                    rs(L)\le |r|n^{\alpha_L-t+o(1)} .              \tag{R28}
$$
Use [(Q1)](lem-suffix-domination.md) with $T=\lfloor n^t\rfloor$ and append $g^n$,
as in [(Q6)](thm-cycle-densities.md). Zero rows require no comparison.

If the count rows are independent, apply [(Q6)](thm-cycle-densities.md) directly to
$y|_L$ with $0<\theta<1-\gamma-\alpha_L$. The remaining
mass on $L$ is at most $n^{\gamma+\alpha_L-1+\theta+o(1)}$.
Apply the second proof in [Theorem XXXIII](thm-weighted-cancellation.md) with these indices
$I,J$ and this bound. All inputs from $H$ have subpower counts
by [(Q3)](thm-cycle-densities.md), and the pivots fit in $n^{1+o(1)}$ letters. Thus the
same argument using [(R19)](thm-small-gcd-power.md) and the minors in [(P6)](thm-three-directed-cycles.md) applies.

## The integral reading for proportional counts

Suppose the count rank is one. Fix $i_0\in I$ and abbreviate
$c=c_{i_0}$ and $h=l_{i_0}$. Then for every word
$$
                     c_i(w)=(l_i/h)c(w)\qquad (i\in I).             \tag{R29}
$$
Indeed the column span contains the length vector by the
[incidence lemma](lem-incidence.md) and the relation extends by stabilization of
the full inverse columns through length $n$. The quantity
$q=c(\varnothing)$ is positive. In fact $z=y|_L$ satisfies
$$
                  z u_\varnothing\le Bn^{-1+o(1)}
$$
by the choice of $U$, uniform densities, and the subpower size
of $U\cap C$. The reading on $H$ at the empty word is
$m-z u_\varnothing>0$ by [(R19)](thm-small-gcd-power.md), using $y(U)=m$.
All $c_i(\varnothing)$ on $I$ are positive integers at most
$n^{o(1)}$. Thus the periods in $I$ have a common multiple
$P=n^{1+o(1)}$, for instance $h\prod_{i\in I}c_i(\varnothing)$.

By (R29) the contribution from $H$ to $y u_w$ equals
$(m-z u_\varnothing)c(w)/q$. Consequently
$$
 d(w):=q-c(w)=\frac q m z u_w+O(n^{-1+t+o(1)})
                      \qquad(|w|\le C_0 n^{1+t}) .                 \tag{R30}
$$
Here $C_0$ can be any fixed constant. Indeed $t>\gamma$,
so both the empty-word error and the discrepancy in [(R19)](thm-small-gcd-power.md)
fit in this estimate. The number $d(w)$ is a nonnegative
integer throughout this window. Whenever $s$ preserves $C$,
we use $zM_s u_w$ for $z u_{sw}$.

Choose constants
$$
                      \gamma<d_2<d_1<1-t .
$$
For every prefix $v$ preserving $C$ in a fixed multiple of
this window, the number of entries of $zM_v$ on $H$ greater
than $n^{-d_1}$ is at most
$$
                               Bn^{o(1)} .                         \tag{R31}
$$
To prove this, average the readings $zM_v M_{g^j}u_\varnothing$
over the sum $j$ of independent uniform residues for **all**
cycles. Their mean is at most $Bn^{-1+o(1)}$ by the choice
of $U$. Whenever such a reading includes a specified large
entry it has $d(vg^j)>0$ by (R30), so the reading is at least
$n^{-o(1)}$. The probability of including any large entry is
therefore at most $Bn^{-1+o(1)}$. Each large entry on $H$ is
included with probability at least $1/n$ by (R29). Each
reading includes at most $n^{o(1)}$ such entries. Counting
their expected number proves (R31). This avoids the factor
$n^{d_1}$ in the bound obtained from total mass alone.

## Keeping the large entries on the long cycles

We construct a prefix $v$ of length $O(n^{1+t})$ and a row
$Z$ supported on $H$, $0\le Z\le zM_v$, such that
$$
                 0\le zM_v u_w-Zu_w\le n^{-d_1+o(1)}
                    \qquad (|w|\le 2P|g|+2n) .                    \tag{R32}
$$
At the start take the empty prefix and the whole row $z$ as
unprocessed mass on $L$. At each step keep a row on $H$
of entries greater than $n^{-d_1}$ and a row $r$ of unprocessed
mass on $L$. Other mass has been discarded. Choose $s$ by
(R28) for $\mathbb E_j rM_{g^j}$, with $j$ distributed as in
(R31). Thus the expected unprocessed mass remaining on $L$
after $g^js$ is at most $|r|n^{\alpha_L-t+o(1)}$.

For this fixed $s$, the probability that any kept entry lands
in $L$ is at most
$$
         B n^{o(1)}\, n^{\alpha_L-1+o(1)}=o(1)
$$
by (R31) on the full current row, (R27) and $l_i=n^{1-o(1)}$
on $I$. Choose $j$ keeping all those entries in $H$ and with
at most twice the expected remaining mass on $L$. Append
$g^js$ to the prefix. Combine the arrivals on $H$, discarding
entries at most $n^{-d_1}$ there. Each discard step costs
at most $n^{-d_1+o(1)}$ on **every** subsequent test in (R32)
by [(Q3)](thm-cycle-densities.md) applied to the entire remaining suffix. The estimate
counts inputs at the time of discard, so it allows arbitrary
later mergers. After any fixed number of steps greater than
$(\gamma+d_1)/(t-\alpha_L)$ the mass still unprocessed is at
most $n^{-d_1+o(1)}$. Discard this row as well. This proves
(R32), taking $C_0$ in (R30) large enough for the fixed
number of steps.

## Summing the discrete readings

For $|w|\le n$, $0\le j<P$, (R30) and (R32) give
$$
          d(vg^j w)=\frac q m Z M_{g^j}u_w+O(n^{-d_1+o(1)}).
$$
There are at most $Bn^{o(1)}$ nonzero integers on the left
for each $w$, since the sum of the nonnegative readings
$Z M_{g^j}u_w$ over the period is at most
$\sum_{i\in I}Z(X_i)(P/l_i)c_i(w)\le Bn^{o(1)}$.
Delete from $Z$ all entries at most $n^{-d_2}$ to get $Z'$.
Its reading vanishes wherever the integer is zero. Elsewhere
the error per reading after deletion is at most $n^{-d_2+o(1)}$
by [(Q3)](thm-cycle-densities.md). We obtain
$$
 \begin{split}
  D(w)&=\sum_{j=0}^{P-1}d(vg^j w)\\
      &=\frac{q}{m}\sum_{i\in I} Z'(X_i)(P/l_i)c_i(w)
                               +O(n^{\gamma-d_2+o(1)}).
 \end{split}                                                        \tag{R33}
$$
By (R29) the sum on the right is proportional to $c(w)$.
The integer $qD(w)-c(w)D(\varnothing)$ is therefore
polynomially small and vanishes. Hence $D(w)$ is a linear
functional of $u_w$. Its defining expression on the left
is $Pq$ minus a fixed linear functional of $u_w$.
This contradicts the [incidence lemma](lem-incidence.md). $\square$
