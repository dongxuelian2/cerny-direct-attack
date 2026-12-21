---
id: L-HALF-INTEGERS
status: proved
statement: "Given finitely many z_i≥0 with sum of distances to integers ≤D, D≥1, one nonnegative half-integer rounding preserves every sum on at most two indices that is within 1/(1000D) of an integer, sending that sum to the integer."
requires: []
---

# Simultaneous rounding when a test reads at most two exceptional groups

[Route](main-rank-ratios.md)

<a id="global-two-group-rounding"></a>

The deletion argument in [(AC2)](thm-forward-erasure.md) handles a selector. For a
word retaining two outputs we instead combine exceptional
inputs until every further test reads at most two resulting
groups. A second threshold makes the rounding consistent
between tests. For a real number $z$ put
$\|z\|_{\mathbb R/\mathbb Z}=\min_{m\in\mathbb Z}|z-m|$.

**Lemma LXIV.** Let $D\ge1$ and let a finite list of nonnegative
numbers $z_i$ satisfy $\sum_i\|z_i\|_{\mathbb R/\mathbb Z}\le D$.
There is a single rounding $z_i\mapsto z'_i$ into nonnegative
half-integers with the following property. For every set $I$
of at most two indices and every integer $h$,
$$
       \left|\sum_{i\in I}z_i-h\right|\le 1/(1000D)
                   \quad\Longrightarrow\quad
                        \sum_{i\in I}z'_i=h .                       \tag{AF1}
$$

*Proof.* Put $\epsilon=1/(1000D)$. Of the numbers
$d_i=\|z_i\|_{\mathbb R/\mathbb Z}$ at most $10D$ are at least
$1/10$. Choose $t\in[1/8,1/5]$ at distance greater than
$\epsilon$ from all $d_i$. The excluded length in that
interval is at most $20D\epsilon<1/5-1/8$. For $d_i<t$
take the nearest integer, and otherwise take
$\lfloor z_i\rfloor+1/2$. This handles a singleton in (AF1).
For a pair satisfying the hypothesis, $|d_i-d_j|\le\epsilon$,
so both use the same rule. In the first case the sum of the
nearest integers is within $2t+\epsilon<1$ of $h$. In the second
case both fractional parts lie in $[t,1-t]$ and their sum can
be within $\epsilon$ of just the integer one. This proves (AF1).
$\square$

## What changes with two exceptional inputs

[Theorems LXIV–LXVI](#global-two-group-rounding)
use $D=\|y/\rho-\mathbf1_X\|_1$ enlarged to at least one.
If a short word $v$ leaves at most two outputs in $F$, combine
exceptional inputs until their positions survive every $wv$
with $|w|\le n$. With tolerance of order $1/D$ this costs
$O(D^2(n+|v|))$ letters. Each test then sees at most two group
weights, whose total distance to integers over all groups is
at most $D$. Choose one cut in $[1/8,1/5]$ away from those
distances. Round to the nearest integer below the cut and to
a half-integer above it. In a pair summing nearly to an integer
the two distances agree within the error, so these choices
give the required sum exactly. The full word budget is [(AF2)](thm-two-group-rounding.md).
The rank density at continuity points $1+\gamma<p<2$ is at
least $2\alpha$, at least $3\alpha$ for $p<3/2$, and at least
$4\alpha$ for $p<6/5$.

There is a concrete limit to purely numerical rounding with
three inputs. In a chain of depth $m$ require each sum on
$\{x_i,y_i\},\{x'_i,y_i\}$ and
$\{x_i,x'_i,y_{i+1}\}$ to be one, with pairs at $0\le i\le m$,
triples at $i<m$ and a final pair $\{x_m,x'_m\}$. This forces
$x_i=x'_i=2^{i-m-1}$. Two chains of depths $m,m+1$ sharing
$y_0$ are inconsistent, with a nonnegative solution to error
$2^{-m-2}$ and total distance to integers below six. Their
tests form an antichain of maximum point degree four. The
word action supplies the extra ingredient in the next argument.

**Finite control.** [Coverage and reproduced counts](calc-count-transport.md) · [check_count_transport.py](../scripts/direct_attack/check_count_transport.py)
