---
id: T-CAPACITY-INTERVALS
status: proved
statement: "Under strongly connected cubic delay take the rank and fibre capacity profiles R,B of T-CAPACITY-QUANTIZATION. For an open interval (a,b)⊆(1+γ,2) with B constant there, let D be the infimum of 1−r+p over rank continuity points 1+γ<p<2, with r the right endpoint of the rank interval at p. Then b−a≤2D. If some rank continuity point s inside has R(s)/α−R(s)/B(s)≤1, then b−a≤D."
requires: [T-CAPACITY-QUANTIZATION, T-THIRD-CAPACITY, T-RANK-WINDOW-COMPARISON, T-SIMULTANEOUS-THINNING, R-LINEAR-TWO-OUTPUTS]
---

# The length of a constant capacity interval

[Route](main-rank-ratios.md) · Uses [T-CAPACITY-QUANTIZATION](thm-capacity-quantization.md), [T-THIRD-CAPACITY](thm-third-capacity.md), [T-RANK-WINDOW-COMPARISON](thm-rank-window-comparison.md), [T-SIMULTANEOUS-THINNING](thm-simultaneous-thinning.md) and [R-LINEAR-TWO-OUTPUTS](cor-linear-two-outputs.md)

A constant capacity interval supplies a protected output near
its **left** endpoint that survives to nearly its **right**
endpoint. The choice can be independent of the target on
which integrality is tested.

## Saturating a fibre early

Fix $a<i<j<b$ and a rank continuity point $a<s_0<i$.
Write $B_0$ for the common value and $k=R(s_0)/B_0$, an
integer at least three. For $h=\lfloor n^j\rfloor$,
[T-CAPACITY-QUANTIZATION](thm-capacity-quantization.md)
gives $Y=Qd_0$ with $|d_0|\le n^{s_0+o(1)}$ and
$|Y|/n\to R(s_0)$ on which all fibres through $h$ read at
most $k$ inputs. Some word $w$ of length at most $n^i$
already has a fibre of size $k$ on $Y$. Otherwise
$\mathbf1_Y/(k-1)$ is feasible at $n^i$, contradicting
$C(\lfloor n^i\rfloor)/n\to B_0$.

Put $v=d_0w$ and let $p_*$ be the output of the $k$ inputs.
No further word through $h/2$ can merge $p_*$ with another
point of $Qv$. Such a merger would send at least $k+1$ points
of $Y$ to one output within $h$. Thus $v$ gives protection
through $h/2$ at cost $n^{i+o(1)}$.

## Applying two selection budgets

For any rank continuity point $1+\gamma<p<2$ take the
calibrated row $x$, a bounded target $F$ and the almost
integral row $y_p$ in the proof of
[T-RANK-WINDOW-COMPARISON](thm-rank-window-comparison.md)
at terminal exponent three. Choose the calibration exponent
$2-\epsilon$ above both $p$ and $j$. Then $y_p$ has at most
$n^{d(p)+o(1)}$ exceptional coordinates with
$d(p)=1-r+p$, and reads a bounded value
separated from zero up to uniform $o(1)$ through $h/2$.
If $j-i>2d(p)$ the quadratic conclusion of
[R-LINEAR-TWO-OUTPUTS](cor-linear-two-outputs.md) with empty
$u,t$ contradicts bounded $|F|$. Let $i$ decrease to $a$,
$j$ increase to $b$ and take the infimum over $p$.

For the stronger estimate fix the point $s$ in the statement,
taking $j>s$. We produce a word $u$ of length $o(h)$ with
$|Qu\cap F|\le2$. Put $K=R(s)/\alpha$ and $k'=R(s)/B_0$.
Start with a rank minimizer at $n^s$. Apply
[T-SIMULTANEOUS-THINNING](thm-simultaneous-thinning.md)
with the row $x$ for $F$ and threshold $K+1$, obtaining
an image on which every test of $F$ through $h$ reads at
most $K$ inputs. Starting from this image apply the same
theorem again, using a normalized maximizing row for
$C(h)$ and all singleton targets at threshold $k'+1$.
Both lengths are at most $n^{s+o(1)}$. The resulting
image $Y'$ still has density $R(s)$ by continuity, so both
thresholds have the required strict slack. It retains the
first count bound by inclusion. All its fibres through
$h/2$ have size at most $k'$.

Choose $s<i'<j$. As in the first part some word through
$n^{i'}$ already merges $k'$ inputs of $Y'$. From that
output route into $F$. Including the word producing $Y'$
gives $u$ with $|Qu\cap F|\le K-k'+1\le2$. The protected
word $v$ from the first part can still use $i$ arbitrarily
close to $a$. If $j-i>d(p)$, the linear conclusion of
[R-LINEAR-TWO-OUTPUTS](cor-linear-two-outputs.md) with this
$u$ and empty $t$ gives a contradiction. Taking the same
limits proves the result. $\square$
