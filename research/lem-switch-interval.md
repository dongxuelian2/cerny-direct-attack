---
id: L-SWITCH-INTERVAL
status: proved
statement: "In a strongly connected synchronizing n-state DFA let p∈Qv stay separate on Qv through B. Let H be a nonempty set and W disjoint from H, with {x},H,W pairwise disjoint and their union independent through L=(1+|W|)(2n+|v|)≤B. There are words s₁,s₀ ending in v of length ≤L with xs₁=xs₀, p∈Hs₁ and p∉(H∪W)s₀."
requires: [T-ONE-REMAINING-OUTPUT]
---

# Switching across a prescribed interval of weights

[Route](main-pair-orbits.md) · Uses [T-ONE-REMAINING-OUTPUT](thm-one-remaining-output.md)

When one point of the first set must hit $p$, the other
branch may be required to avoid a larger set. The cost
depends only on the additional points.

*Proof.* Put $\ell=2n+|v|$. Suppose no such pair exists.
There is a Boolean function $f$ on $Q$ satisfying
$$
       \mathbf1_{\{p\in Hs\}}
          \ \le\ f(xs)\ \le\ \mathbf1_{\{p\in(H\cup W)s\}}
                         \qquad (s\text{ ending in }v,\ |s|\le L).
                                                                    \tag{1}
$$
Indeed set $f$ equal to one on first images for which the
left side is ever one, and zero elsewhere.

If $W$ is empty the two bounds agree, contradicting
[the two-prefix lemma](thm-one-remaining-output.md).
Otherwise use that lemma on $x,W$ to get $u_1,u_0$ of
length at most $\ell$, ending in $v$, with the same first
image $x'$ and $p\in Wu_1\setminus Wu_0$.

Use the image of the first branch, removing $p$ from $Wu_1$.
Keep $Hu_1$ and adjoin $p$ to it just when $p\in Hu_0$.
These new sets and $x'$ are disjoint, preserve independence
through $L-\ell$, and the new first set is nonempty.
We claim (1) persists for them through $L-\ell$ with the
same $f$. Consider a remaining test $s$. If $ps\ne p$,
the removed point has no effect and we can use $u_1s$.
If $ps=p$, no different member of $Qv$ goes to $p$ under
$s$. In the second branch $p\notin Wu_0$, so (1) for
$u_0s$ forces $f(x's)=\mathbf1_{\{p\in Hu_0\}}$. This
is exactly the common value of the new bounds. Thus (1)
persists. Each step decreases $|W|$ by one at cost $\ell$,
giving the contradiction. $\square$

## A weighted consequence

Give an independent set of companions nonnegative weights
of total mass $M$ and maximum $b>0$. For $0<\eta\le b/4$
there is an interval $[a,a+\eta]\subseteq[b/4,3b/4]$
containing at most $16M\eta/b^2$ weights. Indeed integrate
the count over $a\in[b/4,b/2]$, noting that at most $4M/b$
weights are eligible. Take $H$ for weights above the interval
and $W$ for weights inside. Two readings at $p$ with the same
first image differ by at least $\eta$ using length at most
$$
                      (1+16M\eta/b^2)(2n+|v|)
$$
whenever the independence and protection horizons cover this
length. The two words can depend on the weights. This result
alone supplies one discrepancy, without a bound on how many
discrepancies a common pair of words can realize.
