---
id: P-CLEAN-REFERENCES
status: proved
statement: "Under strongly connected rt≥n^(3−o(1)), a word of length ≤n^(1−η) with fixed k main cycles and ≤n^(1−η) other cyclic points, and (AB6) through n^(2−ζ) for fixed 0<ζ<η/2, the main count vectors missing all exceptional cycles through n^(2−ζ′) have rank <k for fixed ζ′>ζ."
requires: [T-EXCEPTIONAL-CYCLES, T-LIGHT-EXCLUSION]
---

# Several main cycles and a rank test on references

[Route](main-records.md) · Uses [T-EXCEPTIONAL-CYCLES](thm-exceptional-cycles.md), [T-LIGHT-EXCLUSION](thm-light-exclusion.md)

<a id="global-clean-pivots"></a>

**Proposition LI.** Consider a strongly connected sequence with
$\operatorname{rt}\ge n^{3-o(1)}$. Fix $k$ and $\eta>0$ and
suppose a word $g$ of length at most $n^{1-\eta}$ has cyclic
points $C=H_1\cup\cdots\cup H_k\cup L$, where the $H_i$ are
cycles and $|L|\le n^{1-\eta}$. Use any common $x$ and family
$\mathcal F$ of good fibres from [(K1)](lem-quantitative-fibre.md), and put
$u_{w,F}=b_{w^{-1}F}|_C$. Assume for some fixed $0<\zeta<\eta/2$
that
$$
       \max_{i,F,\ |w|\le n^{2-\zeta}}\mathbf1_{H_i}u_{w,F}
                                 \le n^{o(1)}.                      \tag{AB6}
$$
For example, (AB6) holds if the average of $x$ on reaching
the cycles as in [Theorem L](thm-exceptional-cycles.md) has density at least $n^{-o(1)}$
on each $H_i$. For any fixed $\zeta'>\zeta$, the vectors
$$
     \big(\mathbf1_{H_i}u_{w,F}\big)_{i=1}^k,\quad
     |w|\le n^{2-\zeta'},\quad F\in\mathcal F,\qquad
                          u_{w,F}|_L=0                              \tag{AB7}
$$
have rank strictly below $k$ for large $n$. Thus full rank
in (AB7) excludes such a sequence. All the periods in this
statement may have common factors.

*Proof.* Average $x$ on $C$ as in [(AB2)](thm-exceptional-cycles.md) and call the result
$y$. Each $y u_{w,F}$ differs from $m_F=x(F)$ by
$n^{-\zeta/2+o(1)}$ through $n^{2-\zeta}$ by [(K1)](lem-quantitative-fibre.md). Suppose
on a subsequence the rank is $k$, and fix $k$ independent
references from (AB7). Apply the successive convolution
eliminations [(L7)](thm-light-exclusion.md) to the columns on $C$. Carry a formal
coordinate $e_F$ for each target $F$ in place of the scalar
one, applying the very same linear combinations to the
coordinates. At each step take a pivot from the current
outputs on the chosen references. On the other cycles the
count rows undergo elimination with a nonzero integer pivot,
so independence supplies all $k$ pivots. Every reference and
every subsequent pivot vanishes on $L$, since the rotations
preserve $L$.

Write $D$ for the resulting operator on the incidence column.
The lifted action has the form
$$
       (u,t)\longmapsto(Du,\ \Delta t+\Lambda u),\qquad
       D=\begin{pmatrix}0&0\\0&D_L\end{pmatrix},\qquad
       \Delta\in\mathbb Z\setminus\{0\}.
$$
The integer $\Delta$ is the product of the pivots. The matrix
$D_L$ is a signed integral combination of permutations with
sum of absolute coefficients $n^{o(1)}$. Indeed at each step
the shift polynomial is specified by a pivot whose absolute
sum on its cycle is $n^{o(1)}$. As after [(L7)](thm-light-exclusion.md) the coefficient
norm in a test expression increases from $K$ to at most
$2n^{o(1)}K^2$ when both inputs have norm at most $K$,
by (AB6). Here and in a fixed number of subsequent repetitions
all expressions remain of subpower norm. The shifts cost at
most $kn|g|$ per application of $D$.

Now take $T=\lfloor n^{1-\eta/2}\rfloor$ in [(AB4)](thm-exceptional-cycles.md). Its factor
is at most $n^{-\eta/2+o(1)}$, using the absolute coefficient
sum of $D_L$ and the bound $9S$ on each output mass.
Consequently [(AB5)](thm-exceptional-cycles.md) holds with $r=\lceil4/\eta\rceil$ on
this space. The initial reference lengths, the $O(rkn|g|)$
shifts and the $O(r n^{2-\eta/2})$ other letters fit within
$n^{2-\zeta}$. On $(u_{w,F},e_F)$ for $|w|\le n$, the lifted
output has first coordinate zero and second coordinate
$\Delta^{r+1}e_F+\Lambda' u_{w,F}$. Fix $F$ among the references.
All target coordinates used are among those $k$ references.
Pairing the output with the list of their masses gives
$$
           |\Delta^{r+1}m_F+\lambda u_{w,F}|
                                \le n^{-\zeta/2+o(1)} .
$$
Here the scalar product of $\Lambda' u_{w,F}$ with
the list of masses is the row $\lambda u_{w,F}$. The matrix
of the remaining target coordinates on these tests is integral
with at most $k$ rows and absolute entries $n^{o(1)}$ or less.
Each of
its columns after inclusion of $\Delta^{r+1}e_F$ pairs with
the mass vector to within $n^{-\zeta/2+o(1)}$ of zero.
If $e_F$ belonged to the span of these columns, integral
minors in fixed dimension would express it with coefficients
$n^{o(1)}$, contradicting $m_F\ge1-o(1)$. Therefore a linear
functional on the target space vanishes on all these columns
and is one at $e_F$. Applying it gives an exact nonzero
constant reading of the inverse columns of $F$, contrary
to the [incidence lemma](lem-incidence.md). $\square$

**Finite control.** [Coverage and reproduced counts](calc-count-transport.md) · [check_count_transport.py](../scripts/direct_attack/check_count_transport.py)
