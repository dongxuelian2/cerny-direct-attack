---
id: L-FIRST-RECORDS
status: draft
statement: "Under a counterexample to (Z3), with (Z6)–(Z9), a common marking word v₀ gives at most n^(p₀+o(ν)) records read per test through N₀, and one law on |v|≤2N has E‖c(v₀vw)‖₁≤n^(θ+ν/20) for each |w|≤N₀."
requires: [L-QUANTITATIVE-FIBRE, L-SUFFIX-DOMINATION, D-COUNT-EXPONENT]
---

# The common word and its records

[Route](main-records.md) · Uses [L-QUANTITATIVE-FIBRE](lem-quantitative-fibre.md), [L-SUFFIX-DOMINATION](lem-suffix-domination.md), [D-COUNT-EXPONENT](def-count-exponent.md)

<a id="global-record-transport"></a>

*Proof of [Theorem XLII](thm-integer-cone.md).* Suppose [(Z3)](thm-integer-cone.md) fails along a sequence.
All estimates below are uniform along that sequence. We have
$\log(1/\nu)=o(\log\log n)$, so each fixed polynomial in
$1/\nu,k,C_k$ is $n^{o(\nu)}$. This observation will also
bound the number of concatenations. Set
$S=n^3/\operatorname{rt}\le n^{\nu/100}$ and use [(K1)](lem-quantitative-fibre.md) to obtain a row $x$ of mass
$n$ and a proper nonempty target $F$. Put $m=x(F)$,
$u_w=M_w\mathbf1_F^{\mathsf T}$ and $c_i(w)=b_i u_w$.
For $N_0=\lceil n^{2-\nu}\rceil$ we have
$$
 \tfrac12\le m\le 8S,\qquad
 |x u_w-m|\le 200 S^{3/2}\sqrt{|w|}/n
                                      \qquad(|w|\le 5N_0).         \tag{Z6}
$$
Indeed $5N_0$ fits in [(K1)](lem-quantitative-fibre.md), and one can route an atom of mass
at least one to $F$ in fewer than $n$ letters.

Set $W_i=\max_{|w|\le N_0}c_i(w)$. Among the $k+1$ disjoint
intervals
$$
          (n^{A^j\nu},n^{A^{j+1}\nu}]
                                   \qquad (0\le j\le k)
$$
one contains no $W_i$. Write $p_0=A^j\nu$, $b=A p_0$ for
the chosen exponents and put
$$
 \begin{gathered}
    I=\{i:W_i\le n^{p_0}\},\quad J=\{i:W_i>n^b\},
    \quad H=\bigcup_{i\in I}\operatorname{supp}(b_i),\quad L=Q\setminus H,\\
    \theta=Bp_0,\qquad N=\lceil n^{2-\theta}\rceil .
 \end{gathered}                                                     \tag{Z7}
$$
We have $b\le\eta/4$, $\nu\le p_0\ll\theta<b$ with the
ratios specified above. For all $|w|\le N_0$,
$$
                    |H\cap w^{-1}F|\le k n^{p_0} .                 \tag{Z8}
$$
This uses integrality of the $b_i$, including when their
supports overlap.

For every $|s|\le N$ write $xM_sP=\sum_i\lambda_i b_i$
with $\lambda_i\ge0$. Pair with a maximizing test for $W_i$.
By (Z6) we have $\lambda_i W_i\le n^{\nu/50}$ for large $n$.
Thus
$$
            (xM_sP)(L)\le n^{1-b+\nu/20}.                          \tag{Z9}
$$
Indeed the rows from $I$ vanish on $L$, and each other row
has mass at most $n^{1+\nu/100}$. In particular $H$ is nonempty.

For any set of currently unmarked starting points, use their
current positions with multiplicities as a row $r$. Apply
[(Q1)](lem-suffix-domination.md) with initial rows $x,r$, $T=\lfloor n^{1-\theta}\rfloor$,
and append the independent law $P$ to both words. By (Z9)
some resulting suffix, of length at most $2N$, leaves at most
$$
                (2|r|/T)n^{1-b+\nu/20}\le |r|n^{-b/2}
$$
in $L$. Start at the empty word, mark the points of $H$,
and append such a suffix at each step, marking every remaining
starting point now in $H$. After at most $\lceil 3/b\rceil$
steps the number unmarked is less than one. Write $v_0$ for
this common word.

At each marking time and each occupied position in $H$, make
one record consisting of the position, time and column $p$
whose $i$-th entry is the sum of $b_i(q)$ over the starting
points $q$ newly marked there. Carry this record to its
position at the end of $v_0$. A test $u_{vw}$ reads each
record whose final position goes to $F$ under $vw$. Then
$$
          c(v_0vw)=\sum_{\text{records read}}p,\qquad
          \#\{\text{records read}\}\le n^{p_0+o(\nu)}               \tag{Z10}
$$
whenever $|v_0vw|\le N_0$. The first identity accounts for
every starting point once. The second follows from (Z8) at
each marking time applied with the remaining part of $v_0$
followed by $vw$. The count includes records that later have
the same position.

## A law controlling the original counts

Let $r=(\sum_i b_i)M_{v_0}$, of mass at most $kn^{1+\nu/100}$.
Use [(Q1)](lem-suffix-domination.md) once more with $x,r$ and the same $T$, appending the
law $P$ independently. Denote the resulting suffix by $v$, so
$|v|\le2N$ and its last factor has law $P$ independently of
the preceding part. By (Z6), for every $|w|\le N_0$,
$$
              \mathbb E\,\|c(v_0vw)\|_1
                   \le (2|r|/T)n^{\nu/50}
                   \le n^{\theta+\nu/20}.                          \tag{Z11}
$$
This law and all the records are fixed throughout the proof.

**Finite control.** [Coverage and reproduced counts](calc-count-transport.md) · [check_count_transport.py](../scripts/direct_attack/check_count_transport.py)
