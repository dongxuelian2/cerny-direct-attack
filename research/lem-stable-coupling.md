---
id: L-STABLE-COUPLING
status: proved
statement: "In a strongly connected DFA of diameter Δ with A=Qa, r=|A|, ρ=n/r, mass-n x≥0 and integer T≥1, put b=max_{|v|≤TΔ}(r−|Ava|). Some convex combination y of xM_{ua}, |u|≤TΔ, satisfies ‖y−ρ1_A‖₁≤2n(1−1/n)^T+2ρb."
requires: [L-SUFFIX-DOMINATION]
---

# Approximating a uniform row on a stable image

[Route](main-selectors.md) · Uses [L-SUFFIX-DOMINATION](lem-suffix-domination.md)

<a id="global-common-row-coupling"></a>

Let $\Delta$ be the directed diameter of the state graph of a
strongly connected complete automaton. For two rows of mass $n$,
the geometric construction in [(Q1)](lem-suffix-domination.md) permits a comparison in both
directions in the norm of total mass. The words on the two sides
can have different laws. The following estimate includes the
cost of returning to a specified image.

**Lemma LIII.** Let $A=Qa$, $r=|A|$, $\rho=n/r$, and
$x\ge0$ have mass $n$. For any positive integer $T$ put
$$
       l=T\Delta,\qquad
       b=\max_{|v|\le l}\big(r-|Ava|\big).
$$
There is a row $y$ in the convex hull of the $x M_{ua}$,
$|u|\le l$, supported on $A$, with
$$
       \|y-\rho\mathbf1_A\|_1
          \le 2n(1-1/n)^T+2\rho b.                                 \tag{AD1}
$$

*Proof.* Use [(Q1)](lem-suffix-domination.md) with second row $\rho\mathbf1_A$, allowing
$T$ steps even for $T>n$ and using routes of length at most
$\Delta$. At every step the unused mass is $n$ times the
next parcel size, so the choice remains possible for all $T$.
Use the first factor in [(Q1)](lem-suffix-domination.md), from the geometric sum. After
appending $a$ this gives
$$
       y=\mathbb E xM_{ua}
          \ \ge\ (1-(1-1/n)^T)\,\mathbb E \rho\mathbf1_A M_{va}.
$$
The two rows before scaling have equal mass. Their distance
in $\ell^1$ is at most $2n(1-1/n)^T$. Each individual map
$va$ sends $A$ into $A$. The number of missing points equals
the total excess multiplicity on the occupied points, so
$\|\rho\mathbf1_A M_{va}-\rho\mathbf1_A\|_1\le2\rho b$.
This proves (AD1). $\square$

The exponential term is small compared with $n$ as soon as
$T/n\to\infty$. The second term only needs the lower bound on
the rank of the **single word** $ava$ for every allowed $v$.

**Finite control.** [Coverage and reproduced counts](calc-count-transport.md) · [check_count_transport.py](../scripts/direct_attack/check_count_transport.py)
