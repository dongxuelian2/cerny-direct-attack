---
id: L-RECORD-ITERATION
status: draft
statement: "For (Z10)–(Z13), one common nonnegative coefficient update bounds error by n^(θ+ν/20−s)(e+n^(p₀+o(ν))D) through R−|v₀|−2N. In a putative failure of (Z3), iteration gives error ≤n^(−k−4) through n, contradicting incidence."
requires: [L-FIRST-RECORDS, L-FIT-COUNTS, L-INCIDENCE]
---

# One improvement step

[Route](main-records.md) · Uses [L-FIRST-RECORDS](lem-first-records.md), [L-FIT-COUNTS](lem-fit-counts.md), [L-INCIDENCE](lem-incidence.md)

<a id="global-record-iteration"></a>

Suppose $\beta\ge0$ satisfies
$$
                 |\beta\cdot c(w)-1|\le e
                              \qquad (|w|\le R),\quad R\le N_0 .     \tag{Z12}
$$
Suppose also that on the tests of this window with
$\|c(w)\|_1\le n^s$ there is an exact nonnegative solution
$\beta^*$ such that
$$
                      \sum_i|\beta_i^*-\beta_i|c_i(w)\le D .         \tag{Z13}
$$
Make a row $r'$ at the end of $v_0$ by assigning to each
record $p$ the mass
$$
   \begin{cases}
       \beta^*\cdot p,& |(\beta^*-\beta)\cdot p|\le D,\\
       \beta\cdot p,&\text{otherwise}.
   \end{cases}
$$
Sum the assigned masses at common positions. If $|v_0vw|\le R$
and $\|c(v_0vw)\|_1\le n^s$, every record read is corrected,
since $0\le p\le c(v_0vw)$ and (Z13) holds. Thus $r'M_v u_w=1$
exactly. For all other tests within the length bound the error
is at most $e+n^{p_0+o(\nu)}D$ by [(Z10)](lem-first-records.md).

Take the row $\mathbb E\,r'M_v$. Its last independent factor
puts it in the cone of the $b_i$, so choose nonnegative
coefficients $\beta'$ for it. Markov's inequality in [(Z11)](lem-first-records.md)
gives
$$
   |\beta'\cdot c(w)-1|
         \le n^{\theta+\nu/20-s}\big(e+n^{p_0+o(\nu)}D\big)
                 \qquad (|w|\le R-|v_0|-2N).                       \tag{Z14}
$$
The assignment to a record uses just its own column and the
two solutions, and precedes the choice of $v$. Thus (Z14)
uses one row for every $w$.

## Starting the iteration

Let $r_*=1+\lceil(k+4)/\theta\rceil$ and
$R_0=n+r_*(|v_0|+2N)$. We have $R_0\le N_0$ for large $n$,
since $r_*,1/b=n^{o(\nu)}$ and $\theta\ge B\nu$.
Use as $\beta$ coefficients of $xP/m$. Equation [(Z6)](lem-first-records.md) gives
(Z12) on $R_0$ with $e=n^{-\theta/3}$, because
$R_0+ n^{2-\eta/2}\le n^{2-\theta+o(\nu)}$.

On the tests with $\|c(w)\|_1\le n^{b/2}$ the terms from $J$
contribute at most $n^{-b/2+\nu/20}$ by the coefficient
estimate before [(Z9)](lem-first-records.md), including the division by $m$.
Apply [Lemma XLIII](lem-fit-counts.md) on the remaining coordinates $I$ with
$K=n^{p_0}$ and error $n^{-\theta/4}$. The hypothesis holds
since $\theta=100(k+1)p_0$. Set the exact solution to zero
on $J$. By [(Z4)](lem-fit-counts.md), the bound $c_i(w)\le n^{p_0}$ on $I$ and
the estimate on $J$, (Z13) holds with $D=n^{-\theta/5}$.
Equation (Z14) with $s=b/2$ now gives error at most $n^{-b/3}$.

## All later steps

Suppose $e=n^{-\delta}$ with $\delta\ge b/3$. Use the thresholds
$$
 s_j=\frac{b}{4B^{k+2-j}}\quad(0\le j\le k+2),\qquad
 s_0=B^3p_0/4,\qquad s_{k+2}=b/4 .
$$
The spans of the augmented vectors $(c(w),1)$ in the current
window with $\|c(w)\|_1\le n^{s_j}$ increase with $j$. There
are $k+2$ inclusions in dimension $k+1$. Choose an equality
at consecutive exponents $a,s$ with $s=Ba$. Use [Lemma XLIII](lem-fit-counts.md)
on the smaller family with $K=n^a$, valid since
$2ka\le 2ks/B$ and $\delta\ge b/3$. By [(Z5)](lem-fit-counts.md) this solves the
larger family exactly and gives
$$
                         D\le e\,n^{2ka+o(\nu)}.
$$
Hence (Z14) gives error at most $e n^{-s/2}\le e n^{-\theta}$.
Indeed $\theta+\nu/20+p_0+2ka+o(\nu)\le s/2$ by [(Z1)](def-count-exponent.md) and
$s\ge B s_0$. The spans and the adjustment can be chosen anew
at each round.

After $r_*$ rounds the errors are at most $n^{-k-4}$ on all
$|w|\le n$. The integer count matrix has at most $k$ rows and
entries at most $n^{1+\nu/100}$. Any minor witnessing an increase
of rank on adjoining the row of ones is bounded in absolute
value by
$$
                  (k+1)!\,n^{k(1+\nu/100)} n^{-k-4}<1
$$
by subtracting the approximate solution. Therefore a row on
$Q$ reads one exactly on all those inverse columns. This
contradicts the [incidence lemma](lem-incidence.md) and proves [Theorem XLII](thm-integer-cone.md).
$\square$

**Finite control.** [Coverage and reproduced counts](calc-count-transport.md) · [check_count_transport.py](../scripts/direct_attack/check_count_transport.py)
