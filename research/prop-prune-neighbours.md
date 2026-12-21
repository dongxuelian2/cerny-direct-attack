---
id: P-PRUNE-NEIGHBOURS
status: proved
statement: "For Y=Qz⊆A, |z|/n²→l, fixed j≥1, regular h>0 and l+h<κ_{j+1}−κ_j, every y∈Y survives in a subimage retaining only o(n) of its H_h-neighbours, uniformly, by prepending ≤(κ_j+ε)n² letters for any fixed ε>0."
requires: [L-TUPLE-GAPS, T-STABLE-MIXING]
---

# Removing the neighbours of a prescribed point

[Route](main-kernel.md) · Uses [L-TUPLE-GAPS](lem-tuple-gaps.md), [T-STABLE-MIXING](thm-stable-mixing.md)

Fix a minimizing word $V$ of length $o(n^3)$ with rank
$(\alpha+o(1))n$. Its nonempty fibres on $A$ form a partition
$\mathcal P$ of $A$ into $(\alpha+o(1))n$ cells by minimality.
For **every** word image $Y=Qz\subseteq A$ with $|z|=o(n^3)$,
$$
   \#\{P\in\mathcal P:Y\cap P=\varnothing\}
       =|AV|-|YV|=o(n).                                               \tag{T3}
$$
The estimates are uniform over any specified subcubic budget, by
applying minimality to a maximizing choice.

**Proposition V.** Suppose $Y=Qz\subseteq A$, $|z|/n^2\to l$,
$|Y|/n\to b$ and $h>0$ is regular. If
$l+h<\kappa_{j+1}-\kappa_j$, then for each $y\in Y$ one can prepend
a word of length at most $(\kappa_j+\epsilon)n^2$ to $z$, for any
fixed $\epsilon>0$, so that the new image contains $y$ and at most
$o(n)$ of its neighbours in $H_h$. The error is uniform in $y$.

Let $C_Y$ consist of the points in cells meeting $Y$ exactly once,
taking just the point in $Y$ from each such cell. If $l+h<D_*$,
then
$$
 \begin{split}
 |C_Y|&\ge(2\alpha-b-o(1))n,\\
 \max_{y\in Y}|N_{H_h}(y)\cap C_Y|&=o(n).
 \end{split}                                                         \tag{T4}
$$
Consequently
$$
 \begin{gathered}
   b<2\alpha,\quad f(h)>0
           \quad\Longrightarrow\quad 2\alpha+f(h)\le m,\\
   bP_m(b,f(h))\le
       \min\{b,2(b-\alpha)\}\liminf_n\Delta(H_h[Y])/n
                          \qquad(b>0).                               \tag{T5}
 \end{gathered}
$$

*Proof.* Choose regular $\lambda>\kappa_j$, $t<\kappa_{j+1}$
with $\lambda<\kappa_j+\epsilon$ and $\lambda+l+h<t$.
There are $\Omega(n^j)$ tuples in $\mathcal M_j(\lambda)$ and
$o(n^{j+1})$ in $\mathcal M_{j+1}(t)$. Pick a tuple of the former
kind admitting $o(n)$ extensions of the latter kind. Let $u$ merge
this tuple into $p$ within $\lambda n^2$ letters. For each $y$
choose $r$ with $|r|<n$ and $prz=y$. The image
$$
                          Qvurz\subseteq Qz
$$
retains $y$. Every retained neighbour contributes a distinct extra
entry of $A$ by lifting through $urz$. Following $urz$ by a merger
of that neighbour with $y$ gives an extension within $tn^2$ letters.
This proves the first assertion, including $j=1$.

For (T4), choose $j$ realizing a gap strictly above $l+h$.
The original image hits $(\alpha+o(1))n$ cells by (T3), giving
the singleton count. Each new image still hits all but $o(n)$
cells. Since it lies inside $Y$, at most $o(n)$ singleton points
can be missing. This proves the degree estimate. Apply [(M2)](thm-stable-mixing.md) to
$C_Y,Y$ with $p$ tending to zero for the first implication of
(T5), passing to a limit of $|C_Y|/n$ if needed. For the second,
the points of $C_Y$ contribute $o(n^2)$ to the degree sum by
symmetry. Use [(M2)](thm-stable-mixing.md) on $Y,Y$ with the optimizing parameter of
[(M4)](thm-stable-mixing.md). $\square$

Two consequences are useful. If $\alpha>m/2$, use $Y=A$ in
(T5). Every regular $h<D_*$ has $f(h)=0$. Thus
$$
      D_*=\kappa,\qquad \kappa_j\le(j-1)\kappa
                                 \quad(\alpha>m/2).                  \tag{T6}
$$
If $0<\alpha\le m/2$ and $b<2\alpha$, then
$$
                         D_*\le l+G_c(\alpha).                        \tag{T7}
$$
Indeed if $D_*>l$, take regular $h$ increasing to $D_*-l$.
Equations [(T2)](lem-tuple-gaps.md) and (T5) give $h\le J_c(m-2\alpha)$.

## How the minimizing partition is used

Fix a subcubic word $V$ attaining $\alpha$ and partition $A$ by
its fibres. Every subcubic image contained in $A$ hits all but
$o(n)$ cells, by appending $V$. This holds for each choice of word
within a common subcubic budget.

[Proposition V](prop-prune-neighbours.md) uses a gap after the
$j$-th threshold to choose a simultaneous $j$-tuple with $o(n)$
extensions. Its merger, a short route and an existing suffix of
cost $l n^2$ preserve any prescribed point of the current image
while removing almost all its neighbours at time $h$, whenever
$l+h<\kappa_{j+1}-\kappa_j$. A cell hit only once must keep its
point apart from $o(n)$ exceptions. Thus on an image of density
$b<2\alpha$, a positive $f(h)$ in this range satisfies
$2\alpha+f(h)\le m$. In particular $\alpha>m/2$ gives
$D_*=\kappa$, and otherwise $D_*\le l+G_c(\alpha)$ when $b<2\alpha$.

[Lemma VI and Theorem VII](lem-kernel-averaging.md#global-kernel-averaging) turn
the small cells into a lower bound on degree distributions.
Minimize a squared norm over averages of translates of a continuous
function of a degree. A midpoint argument gives approximate
invariance in mean square. The polynomial kernels $K_r K_r^*$
turn this into uniform invariance, so the average is asymptotically
constant. A cell all of whose points have high degree forces at
least one high-degree point in each translated image. Count the
complement by a union bound on the points of small cells.
For $m/3<\alpha\le m/2$, put $\rho=(3\alpha-m)/m$. Every subcubic
image $Y\subseteq A$ then has
$$
       e(Y,Y)/n^2\ge \rho^2 f^2-o(1),\qquad
       \Delta(H_h[Y])/n\ge \rho f^2/m-o(1).
$$
