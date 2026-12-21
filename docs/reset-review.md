# Reviewing the earlier cubic coefficients

[Subcubic handoff](../HANDOFF.md) · [Later improvements](../research/main-kernel.md) · [Coefficient roadmap](../research/main-reset.md)

## The reachable-pair improvement

[Corollary 13, (R8)](../research/thm-reachable-coefficient.md) improves the unconditional upper bound to
$$
\limsup_{n\to\infty} R_n/n^3
\le \frac{17128546621619}{144000000000000}<0.119.
$$
The [manuscript](../papers/reset-bound/main.tex) records [the earlier (M8) bound](../research/thm-mixing-coefficient.md), $5786025327509/48000000000000=0.12054219432310416\ldots<0.12055$. Each number is the largest upper enclosure for a partition of parameter space. Attainment is an open question.

The two former local proposals have results with precise hypotheses.

- **Vertex versus edge incidence.** [Rectangular mixing](../research/thm-rectangular-mixing.md) permits permuted columns without column transitivity, provided the required uniform row estimates and column masses hold. For an $H_t$-independent set of density $s$, use the common neighbours of ordered $H_\lambda$ edges as columns. The columns meeting the set have mass $2s$ and zero incidence with it. A positive lower column density $\beta$ forces $3s+\beta\le m$ on the retained family. [The tuple theorem](../research/thm-tuple-neighbours.md) gives the positive-part bound $(m-(j+1)s)_+$ with an arbitrary fixed error, uniformly per first vertex outside its stated exceptional count. [Batch costs](../research/thm-batch-thresholds.md) use one word merging the tuple.
- **Unreachable pairs.** [The cut estimate](../research/thm-reachable-cut.md) separates small and large external images. If $h$ bounds the normalized internal fast degree, put $r=m-h$, $a=\min(c,r)$ and $B=K-c(r-c)_+$ for normalized slow cut $K$. A short image with external fraction $x$ satisfies $x(a-x)\le B+o(1)$. The two ranges for $B<a^2/4$ allow a saving of $(a-h)_+^2/8$ in the reachable-pair bound. [Growth of the closure](../research/thm-reachable-growth.md) adds a second estimate. Both enter (R8).

## Proof dependencies for a targeted review

1. [Skew recovery (S1)](../research/lem-skew-recovery.md) → [finite-time closure (S4)](../research/thm-fast-closure.md) → [compression profile (S6)](../research/thm-compression-profile.md). For the forms $z_i^\top v_j-z_j^\top v_i$ on $M$ points, write $r=M-d$. The relation space has dimension $\binom r2$. A skew obstruction $W$ of rank $2l$ supported on the missing graph $B$ satisfies $PWP^\top=0$ for a left-kernel basis $P$. Compare the normalized parameter count $\min(|E(B)|,2l\Delta(B))-1$ with the isotropic loss $lr-\binom{l+1}{2}$ for $l<r$, and $\binom r2$ otherwise. Check the generic minor and the distinction between input multiplicities and distinct neighbours. Here $P$ is a matrix. The short-image window in (S4) has length $\lceil n^{5/4}\rceil$.
2. [Mixing (M1)–(M4)](../research/thm-stable-mixing.md). For $g=uv$, $|u|\le n-1$, the uniform row error is $\max_{p\in A}\sum_{q\in A}|H_t(p,q)-H_t(pg,qg)|=o(n)$. Maximize $p(x+y)-e(U,V)/n^2$ and minimize $x$ then $y$. Use the two **one-sided** degree estimates near the threshold. After extracting finitely many separated translates, sort vertex degree vectors, pass to their limiting values and round. Every short return must permute the rounded coordinates exactly, even for returns varying with $n$. Taking a representative per block and applying row-space stabilization rules out the resulting nontrivial partition.
3. [Rooted thinning (M5)–(M7)](../research/lem-rooted-thinning.md). Fix $d,f$ before defining the supremal compression time $T$ above density $m/3$. Put $k=c^2/2$. For $k<\lambda<t<T$, triangle sparsity yields an edge merged by $u$ within $\lambda n^2$ whose endpoints have $o(n)$ common neighbours at time $t$. The merged root remains sparse under the residual time budget. From $Y_i=Qz_i$, choose a maximum-degree vertex $y_i$ and a word $r_i$ of length $\le n-1$ carrying the root into its preimage under $z_i$. Then $z_{i+1}=vu r_i z_i$ retains $y_i$ and drops almost all its neighbours. The fixed prefix costs add at each iteration.
4. [Integrate (M8)](../research/thm-mixing-coefficient.md) → [cut separation](../research/thm-reachable-cut.md) and [growth](../research/thm-reachable-growth.md) → [integrate (R8)](../research/thm-reachable-coefficient.md). A positive gap between successive minimum times to reach coranks $i,i+1$ costs at most the first compression time of an optimal image. Use bounded reverse Fatou, the prefix estimate above $m/2$ and (S6) below. Cap at $T$ for $s>m/3$, and at $jk$ if $s>B_j$. The nine increments of [the earlier analytic argument](../research/thm-skew-coefficient.md) are independent of these refinements. That proof forces $c<10^{-4}$ in the near-eighth regime and derives $d_9>0.524$ against $d_9\le0.506$.

### Recurrence for checking the original envelope

For stable density $m=1-c>0$, put $z=(\sqrt{2u}-c)_+$. Use $Q_m(z)=z^2/m$ through $m/4$ and $(z-m/8)/2$ above it. The base estimates are
$$
\begin{aligned}
F_c(u)&=\max\{0,2u-c,(2u-2c^2)/(1+c),Q_m(z)\},\\
P_m(b,f)&=\max_{0\le p\le\min(b,f)}p(2b+f-m-p)/b,\qquad P_m(0,f)=0.
\end{aligned}
$$
For fixed integer $j\ge1$ with $jk<T$, set $B_0=m$ and iterate $B_{i+1}=B_i-P_m(B_i,F_c(T-jk))$ for $j$ steps. Rank at most $(B_j+o(1))n$ is attainable within $(jk+\varepsilon)n^2$ for every fixed $\varepsilon>0$. Transfer a finer subsequence back through the already fixed values of $d$ at continuity points. A growing $j$ needs a new uniform error estimate. Use the improved degree floor in [T-REACHABLE-COEFFICIENT](../research/thm-reachable-coefficient.md) for the later bound.

## Replication

Run with assertions from the repository root.

```sh
python3 run.py script scripts/direct_attack/check_skew_reset_bound.py
python3 run.py script scripts/direct_attack/check_mixing_bound.py
python3 run.py script scripts/direct_attack/check_subcubic_stable_images.py
```

The [nine-step check](../scripts/direct_attack/check_skew_reset_bound.py) uses rational comparisons. The [interval checker](../scripts/direct_attack/check_mixing_bound.py) covers $2000\times500$ closed rectangles in $(c,T)$ for each estimate with 2,400 right endpoints in the low-rank variable $x=1-2s/m$. On $[C,D]\times[a,b]$, round heights and lengths up and degree floors and removal amounts down. The $T$ cap applies for $x<1/3$. Boundary points have zero measure.

| Estimate | Largest numerator over $691200000000000000$ | Lower corner $(C,a)$ |
|---|---|---|
| M8 | 83318764716129600 | $(0.493,0.274)$ |
| R8 | 82217023783771200 | $(0.4965,0.268)$ |

The earlier audit also summed 17 rectangles directly with rationals, including the M8 maximum. Those local spot checks are historical. The scripts check arithmetic and [bounded examples](../scripts/direct_attack/check_subcubic_stable_images.py). The analytic hypotheses and limiting arguments are in the nodes. The coefficient proofs remain open to external review and formalization.

## Independent directions

- [Overflow and fibre masses](../research/thm-overflow.md) uses an active-word law for one optimized row. Under $R\ge\delta n^3$, $0<\delta<1/2$, set $\lambda=1/\binom n2$ and $a=\delta/2$. The row has mass at least $\delta n/2$ and $\sum_q((xw)_q-1)_+\le |w|/(2a\binom n2)$ for every word. Testing a reset gives the converse obstruction. [Cycle counts](../research/main-cycles.md) supply additional structure.
- [Diameter avoidance](../research/lem-diameter-avoidance.md) → [interval recursion](../research/thm-interval-avoidance.md). If some $s=O(n^{2-\delta})$ has $D(n^2)-D(s)\le n^{o(1)}$, each fixed-size set is avoidable in $o(n^2)$ and the reset bound is subcubic. Pairwise diameters allow different words for different pairs. A triangle inequality for merge time would require controlling where the third point moves.
- [Disjoint inverse sets](../research/main-inverse.md) bypass the individual compression problem. [The missing common-word step](../research/note-common-avoidance.md) and [relative transport](../research/goal-relative-transport.md) are concrete alternatives. Keep $o(n^2)$ and $o(n^3)$ word budgets separate.

## Background used in the original argument

The short-return, clique-intersection, closure, linear-functional and defect-summation arguments build on [Gu](https://doi.org/10.5281/zenodo.25196201) and the [source revision used](https://github.com/FireflySentinel/wp-open-math-problem-llm-experiment/blob/8de96b397df3a1233734d6718872470f262b1a76/cerny-conjecture/paper/cerny-below-one-eighth.tex). Other sources are [Shitov](https://arxiv.org/abs/1901.06542), [Szykuła](https://arxiv.org/abs/2608.24245), [Rodaro and Venturi](https://arxiv.org/abs/2612.02285) and the [quantitative Kemperman perspective](https://terrytao.wordpress.com/wp-content/uploads/2012/11/blog-book.pdf). See the [integration record](integration.md) for the source branches.
