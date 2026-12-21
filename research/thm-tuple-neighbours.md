---
id: T-TUPLE-NEIGHBOURS
status: proved
statement: "For fixed j and regular 0<λ≤t on stable A, let S be H_t-independent of density s>0. Uniformly per first vertex, all but o(n^(j−1)) j-tuples mergeable by λn² (or ordered H_λ cliques) have ≤((m−(j+1)s)₊+ε)n common H_t neighbours for any fixed ε>0."
requires: [T-RECTANGULAR-MIXING, T-STABLE-MIXING]
---

# Common neighbours of tuples and the cost of merging a batch

[Route](main-reset.md) · Uses [T-RECTANGULAR-MIXING](thm-rectangular-mixing.md), [T-STABLE-MIXING](thm-stable-mixing.md)

<a id="global-common-neighbours"></a>

For fixed $j\ge1$ let $\mathcal M_j(u)$ consist of the ordered
tuples of $j$ distinct points of $A$ sent to a single state by
**one** word of length at most $\lfloor un^2\rfloor$. Extract
monotone limits of $|\mathcal M_j(u)|/n^j$ simultaneously for all
fixed $j$, at their continuity points. We also keep $f$ from (M1).
Call a positive time regular if it is a continuity point for these
countably many profiles. The regular times are dense.

**Theorem 16.** Suppose $S\subseteq A$ is independent in $H_t$,
$|S|/n\to s>0$, and $0<\lambda\le t$ are regular. Let $\mathcal B$
be either $\mathcal M_j(\lambda)$ or the ordered $j$-cliques of
$H_\lambda$. Write
$$
 C(X)=\bigcap_{x\in X}N_{H_t}(x)\qquad(X\in\mathcal B).
$$
For every fixed $\epsilon>0$ and every $z\in A$, at most
$o(n^{j-1})$ tuples in $\mathcal B$ starting at $z$ satisfy
$$
             |C(X)|/n>(m-(j+1)s)_++\epsilon .                       \tag{R14}
$$
The estimate is uniform in $z$. Whenever $\mathcal B$ has positive
lower density, $js\le m$. In particular for $j=2$ and $f(\lambda)>0$,
if every edge of $H_\lambda$ has at least $(\beta-o(1))n$ common
neighbours in $H_t$ with $\beta>0$, then $3s+\beta\le m$.

*Proof.* We give the transport details since the column space can
have several types of edges. The tuples in $\mathcal B$ starting
at two different points have counts differing by $o(n^{j-1})$.
For cliques this is the rooted count in Lemma 9. For simultaneous
mergers, first extract an additional monotone limit of the maximum
root count divided by $n^{j-1}$. At any continuity point of that
limit, route a given root to a maximizing root at the earlier time
with $n+|v|$ letters subtracted. All but $o(n^{j-1})$ of the tuples
there lift with the prescribed first entry, since the return misses
$o(n)$ points. Thus all root counts are asymptotically equal there.
Their normalized average is the normalized total count divided by
$m+o(1)$. Squeezing between such times on either side of $\lambda$
proves uniformity at $\lambda$ and at shifts by $o(n^2)$ letters,
by continuity of the total density. The argument works on every
subsequence.

Given $g$, discard $o(n)$ inputs to make it injective, keeping a
prescribed root. For this root, membership of tuples in $\mathcal B$
changes on $o(n^{j-1})$ tuples among the retained inputs. For
simultaneous mergers use the preceding lift from the earlier time
and equality of counts, and for cliques use (M1). Also (M1) at $t$
gives $|\,|C(Xg)|-|C(X)|\,|=o(n)$ uniformly, by adding the $j$
row errors and allowing for the missed points. Uniform root counts
and the fact that each tuple meets $S$ at most once give $js\le m$
when the density is positive.

If (R14) fails on a subsequence, routing the exceptional root to
every other root gives positive total density even with $\epsilon$
replaced by $\epsilon/2$. Pass to a subsequence on which the
normalized number of tuples with $|C(X)|/n\ge a$ converges at
continuity points in $a$. Choose such a point
$$
       (m-(j+1)s)_+<\beta<(m-(j+1)s)_++\epsilon/2
$$
and take these tuples at $a=\beta$ as columns $I$. Their root counts
are again uniform up to $o(n^{j-1})$. Indeed, apply the same
maximum-root argument, routing to a maximizing root with threshold
increased by $o(1)$ to absorb the common-neighbour error, then
squeeze using continuity at $\beta$. Column permutations as in
(R12) exist. On an injective restriction of $g$, keep the map
$X\mapsto Xg$ wherever both tuples are columns. The discarded
fraction is $o(1)$ by the tuple estimates and continuity at $\beta$.
Complete the injection arbitrarily to a permutation. For
$W(z,X)=\mathbf1_{\{z\in C(X)\}}$, row $z$ has $o(n^j)$ errors,
since each of the $o(n)$ changed entries in (M1) affects at most
$jn^{j-1}$ tuples. The positive density of $I$ proves (R12).

The columns meeting $S$ have limiting mass $js$, by the uniform
root counts, permutation symmetry of the entries and independence.
Their incidence with rows $S$ is zero, since the diagonal of $H_t$
is zero. Now (R13) with $p\downarrow0$ gives
$(j+1)s+\beta\le m$, a contradiction. $\square$
