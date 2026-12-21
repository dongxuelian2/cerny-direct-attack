---
id: L-SLOW-FIBRES
status: proved
statement: "Under rt≥δn³ for fixed δ>0, a common mass-n row and a word of length ≤δn³/4 give ≥δn/2 bounded fibres F of bounded mass ≥1/2 with discrepancy O_δ(√|w|/n) simultaneously for all |w|≤τ_δ n² for some τ_δ>0."
requires: [L-FIBRE-PRICE]
---

# What cubic delay forces on a common family of fibres

[Route](main-cycles.md) · Uses [L-FIBRE-PRICE](lem-fibre-price.md)

<a id="cycle-inverse"></a>

**Extraction for arbitrary alphabets.** Suppose
$\operatorname{rt}\ge\delta n^3$ for fixed $0<\delta\le1$ and large $n$.
In this paragraph the automaton can have any cycle structure.
There are constants $A,L,\tau>0$ depending only on $\delta$, a nonnegative row
$x\ge0$ of mass $n$, a word $u$ of length at most $\delta n^3/4$, and
a set $S\subseteq Qu$ of size at least $\delta n/2$ such that every
$F_q=u^{-1}\{q\}$ for $q\in S$ satisfies
$$
  |F_q|\le A,\qquad 1/2\le x(F_q)\le A,\qquad
  |xw(F_q)-x(F_q)|\le L\sqrt{|w|}/n\quad (|w|\le\tau n^2).           \tag{11}
$$
The same $x$ and $S$ work for all these words. Moreover
$|Sw|=|S|$ and $\|xw\|_\infty\le A+1$ in this window.

*Proof.* Use the optimization of Section 1 with
$s=1/\delta$, $\lambda=4/(\delta n^2)$, $L=200\delta^{-3/2}$,
$\gamma=L/n$, $H=\lfloor n^2/L^2\rfloor$ and $A=8s$.
Every active word has rank at least $\delta n$, since a smaller rank
would allow completion by pair mergers within total cost less than
$\delta n^3$. By (5) the expected number of fibres with mass at most
$A$ and $m_H(x,F)\ge\gamma$ is at most
$3240n/(\delta^2 L^2)<\delta n/4$.
Choose an active $u$ attaining at most this bound. The size and mass
cutoffs discard at most another $\delta n/4$ fibres in total, leaving
at least $\delta n/2$ fibres with the discrepancy bound through $H$.

An input of mass at least one reaches each selected fibre in at most
$n-1$ steps. Thus each fibre has initial mass at least $1-L/\sqrt n$.
Conversely, after $w$ route any one state into a selected fibre in at
most $n-1$ steps. For $|w|+n\le H$ the mass there is at most $A+1$.
Finally merging two selected outputs costs at least
$g=2f(1/2)-f(1)>0$ in (2) by decreasing marginal increments of $f$.
Further merges can only decrease $\Phi$. Take
$\tau=\min\{1/(4L^2),\delta g/8\}$ to obtain all assertions. $\square$

**A test independent of $x$.** For the selected family $\mathcal F$,
take any nonnegative column
$$
 b=\sum_j\alpha_j(M_{v_j}-M_{w_j})b_{F_j},
 \qquad F_j\in\mathcal F,\quad |v_j|,|w_j|\le h,\quad h+n\le\tau n^2 .
$$
Route an input of mass at least one to a largest coordinate of $b$ by
a common prefix of length at most $n-1$. Applying (11) to both terms
in each difference gives
$$
         \|b\|_\infty\le\frac{2L\sqrt{h+n}}{n}\sum_j|\alpha_j|.      \tag{12}
$$
At $h=O(n)$ a nonzero nonnegative integer column therefore costs
$\Omega_\delta(\sqrt n)$ in total absolute coefficients.
