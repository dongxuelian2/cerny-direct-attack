---
id: L-LINEAR-STABLE-IMAGE
status: proved
statement: "For the linear-length density b_* and m>0, a regular time with 0<f(t)<m implies 2α≤b_*. Always κ₂≤(1−b_*)²/2 when b_*<2m and κ₂≤1/2−m otherwise."
requires: [L-TUPLE-GAPS, P-INVERSE-MASS, T-SINGLE-JUMP, T-FAST-CLOSURE, T-STABLE-MIXING]
---

# A second stable image at linear word lengths

[Route](main-kernel.md) · Uses [L-TUPLE-GAPS](lem-tuple-gaps.md), [P-INVERSE-MASS](prop-inverse-mass.md), [T-SINGLE-JUMP](thm-single-jump.md), [T-FAST-CLOSURE](thm-fast-closure.md), [T-STABLE-MIXING](thm-stable-mixing.md)

<a id="global-linear-stable-image"></a>

Extract the limits $b_i$ of minimum rank divided by $n$ within
$in$ letters for every positive integer $i$. Put $b_*=\inf_i b_i$,
so $m\le b_*\le1$. If $0<f(t)<m$ for some regular time, then
$$
                         2\alpha\le b_* .                             \tag{T8}
$$
Indeed in case of strict reverse inequality, apply [Proposition I](prop-inverse-mass.md)
with $b_i<2(\alpha-\epsilon)$ for a fixed $i$. Its disjoint target
sets must all meet a minimum image for this $i$. At least one meets
it in a singleton, giving a selector of length at most $in$.
[Theorem IV](thm-single-jump.md) gives a contradiction.

There is also a bound on the first merger threshold,
$$
       \kappa\le
        \begin{cases}
          (1-b_*)^2/2 & b_*<2m,\\
          1/2-m       & b_*\ge2m .
        \end{cases}                                                  \tag{T9}
$$
Choose $i=i_n\to\infty$ slowly so that $P=i^2n=o(n^2)$ and the
minimum rank densities at $in$ and $(i^2+2i)n$ both tend to $b_*$.
Take $B=Qz$ minimizing at $in$. All words of length $\le P+|z|$
lose $o(n)$ points on $B$. The proofs of [(M1)](thm-stable-mixing.md) and [(M2)](thm-stable-mixing.md) apply on
$B$ with $z$ in place of $v$, since every fixed number of returns
fits in this window and the final span argument uses $|u|<n$.
[Theorem 3](thm-fast-closure.md) applies with this $P$, since its proof uses $P/n\to\infty$
and here the shifts by $P$ are $o(n^2)$. Extract the corresponding
degree profile $f_B$ and work at common regular times.
For $0<u<\kappa$, $Az\subseteq B$ has density $m$ and $o(n^2)$
edges at time $u$, by lifting to $A$ with a shift of $|z|$.
If $f_B(u)>0$, [(M2)](thm-stable-mixing.md) gives $2m+f_B(u)\le b_*$. Then [(T2)](lem-tuple-gaps.md) on
$B$ gives $u\le1/2-m$. If $f_B(u)=0$, the closure count gives
$u\le(1-b_*)^2/2$, which is at most $1/2-m$ when $b_*\ge2m$.
Take $u\uparrow\kappa$ to prove (T9).
