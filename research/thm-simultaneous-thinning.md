---
id: T-SIMULTANEOUS-THINNING
status: proved
statement: "In a strongly connected n-state DFA of diameter Δ let x≥0 have mass n and xM_w b_F≤M for every F in a family and |w|≤H. Take X=Qa, integers T,m,k≥1, l=|a|+TΔ, L=|a|+ml≤H and λ=|X|M/[kn(1−(1−1/n)^T)]. If λ<1 and binom(|X|,k)λ^m<1 then some |d|≤L has Qd⊆X and |Qd∩w⁻¹F|<k for all F and all |w|≤H−L."
requires: [L-SUFFIX-DOMINATION]
---

# Simultaneously bounding every inverse count on one image

[Route](main-selectors.md) · Uses [L-SUFFIX-DOMINATION](lem-suffix-domination.md)

A common law bounds the expectation for each test. To pass
to one image, monitor the survival of subsets of the initial
image under **prepending** words. The number of tests, which
can depend on the alphabet and the horizon, disappears from
the estimate.

*Proof.* Write $d_T=1-(1-1/n)^T$. Apply
[(Q1)](lem-suffix-domination.md) to $x,\mathbf1_X$ and let
$b$ be its random suffix. Use routes of length at most
$\Delta$. The geometric construction permits $T>n$ since the
unused mass is always $n$ times the next parcel size. Thus
$|b|\le T\Delta$ and
$$
         \mathbb E|X\cap (bu)^{-1}F|
                  \le \frac{|X|M}{n d_T}=k\lambda
                  \qquad (|u|\le H-T\Delta).
$$
Take independent copies $b_i$ and start with $c_0=a$.
Set $c_i=a b_i c_{i-1}$. The images $Q c_i$ are nested
inside $X$, and $|c_m|\le L$.

List the $k$-subsets $D$ of $X$ contained in some $w^{-1}F$
with $|w|\le H-L$. For each listed $D$ fix just one such
witness $w,F$. Condition on all choices through step $i-1$.
Survival of $D$ in $Q c_i=X b_i c_{i-1}$ requires at least
$k$ distinct inputs of $X$ in $(b_i c_{i-1}w)^{-1}F$.
Since $|c_{i-1}w|\le H-l$, the expectation bound applies
with $u=c_{i-1}w$. The conditional probability of survival
is at most $\lambda$, and is zero if $D$ was already lost.
Thus the probability of surviving all $m$ steps is at most
$\lambda^m$. A union bound over the listed subsets gives a
realization $d=c_m$ with none left. Any violation of the
claimed count would contain one of the listed subsets.
$\square$

The same reasoning works for several bounds $M_i$ and
thresholds $k_i$ on different families using a single row
$x$. It suffices that the sum of the corresponding probability
bounds be below one. One can also choose a deterministic
prefix at each step that leaves at most a fraction $\lambda$
of the currently surviving subsets for one family, by averaging.

In particular if $k$ is fixed, $|X|M/n\le k-\epsilon$ for
fixed $\epsilon>0$, and $(|a|+n\Delta)\log n=o(H)$, take
$T$ a sufficiently large constant times $n$ and $m$ a
sufficiently large constant times $\log n$. This gives the
strict integer bound on one image of length $o(H)$, with
$H-o(H)$ left for all subsequent tests. For $k=1$ it
would force the image to miss the entire family of inverse
sets. The family may include every singleton.
