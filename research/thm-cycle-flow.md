---
id: T-CYCLE-FLOW
status: proved
statement: "For fixed k≥2 cycles of one permutation letter in a strongly connected synchronizing complete DFA, if one letter distribution gives flow ≥κ>0 across every proper nonempty cycle cut and reverse flow ≤C times forward flow, then rt=O_{k,κ,C}(n^(3−1/(12(k−1)²))(log n)^(1/3))."
requires: [L-FIBRE-PRICE, L-CYCLE-COUNT]
---

# Bounding all inverse sizes by transporting mass

[Route](main-cycles.md) · Uses [L-FIBRE-PRICE](lem-fibre-price.md), [L-CYCLE-COUNT](lem-cycle-count.md)

<a id="cycle-flow"></a>

Assume $k\ge2$ is fixed. For a distribution $\mu$ on letters write
$$
 E_{ij}=\mathbb E_{f\sim\mu}|\{q\in C_i:qf\in C_j\}|,\qquad
 E(I,J)=\sum_{i\in I,\ j\in J}E_{ij}.
$$
Suppose one such distribution satisfies, for every nonempty proper
set of indices $I$ with complement $J$,
$$
          E(I,J)\ge\kappa,\qquad E(J,I)\le C E(I,J)               \tag{10}
$$
for constants $\kappa>0$, $C\ge1$. If the permutation letters generate
a transitive group, choose one permutation letter for every ordered pair
of distinct cycles joined by a permutation letter. The directed graph
is strongly connected, and each permutation balances every cut. Uniform
choice from the list gives $\kappa=1/(k(k-1))$ and $C=1$.
More generally (10) allows singular letters in the mixture.

**Example.** Rotate two disjoint $m$-cycles together, $m\ge2$. A letter
$f$ sends the entire second cycle to position zero of the first. A letter
$g$ sends position one of the first cycle to position zero of the second.
Both fix every other input. The automaton is strongly connected. After
$f$, conjugates of $gf$ by rotations collapse successive adjacent pairs
on the first cycle, giving synchronization. Here $D=m+1$, yet choosing
$f$ with probability $1/(m+1)$ and $g$ with probability $m/(m+1)$ gives
flow $m/(m+1)$ in each direction. The cycle sizes cancel against the
choice probabilities.

For comparison, [Zhu's quadratic bound](https://arxiv.org/abs/2407.08135)
assumes a transitive permutation group and rank at least $n-1$ for every
letter. Here the flow hypothesis and the bounded cycle count of one permutation
allow arbitrary ranks for the remaining letters.

**Long test.** Put $\beta=1/(4(k-1)^2)$, $\theta=n^{-1+\beta}$ and
$R=\mathbb E_{f\sim\mu}M_f P$. For any input of mass $n$ form
$$
        y=\theta\sum_{h\ge0}(1-\theta)^h xP R^h .
$$
This row has mass $n$ and constant densities $r_i$ on the cycles.
Order them so $r_1\ge\cdots\ge r_k$, whence $r_1\ge1$.
For $I=\{1,\ldots,i\}$, its complement $J$ and $U_J=\bigcup_{j\in J}C_j$,
count the mass entering and leaving $U_J$. Since
$y=\theta xP+(1-\theta)yR$,
$$
 r_i E(I,J)-r_{i+1} E(J,I)
 \le (yR-y)(U_J)
 \le \frac{\theta}{1-\theta}\, n r_{i+1}.
$$
Thus $r_i\le(C+2n^\beta/\kappa)r_{i+1}$ for large $n$, giving
$$
          r_k\ge c n^{-\beta(k-1)},\qquad c=(C+2/\kappa)^{-(k-1)} .
$$
Truncate at $m=\lceil4\theta^{-1}\log n\rceil$ and place the remaining
probability on $xP$. The lost mass is at most $n(1-\theta)^{m+1}\le n^{-3}$.
Every entry of the resulting row $\widetilde y$ is at least
$(c/2)n^{-\beta(k-1)}$ for large $n$. The mixture uses words of length
at most $n+2nm$.

Take a fibre with $|F|,x(F)\le8s$. If every discrepancy through
$H_2=2n+2nm$ is less than one, then for each $|w|\le n$,
$$
       \widetilde y(w^{-1}F)\le8s+1,\qquad
       |w^{-1}F|\le B_*=(18/c)s\,n^{\beta(k-1)}.
$$

**Short test.** We can now use any basis of the count differences
through length $n$. Its span contains $(c_i)_i$ and all entries have
magnitude at most $B_*$. By (6)–(7) it suffices to use $P$ once to
detect a discrepancy at least $\zeta_1=(2k\,k! B_*^{k-1})^{-1}$
through $H_1=2n$. The long mixture served to bound the entries in this
determinant. The words certifying the small discrepancy stay short.

**Combining the tests.** Every eligible fibre passes the short test or
has discrepancy at least $\zeta_2=1$ through $H_2$. Since
$2\beta(k-1)^2=1/2$, the first term of (1) is
$$
 O_{k,\kappa,C}\left(ns^2
          \max\{n^{3/2}s^{2(k-1)},\, n^{2-\beta}\log n\}\right).
$$
Put $S=(n^\beta/\log n)^{1/3}$ and $r=\lceil n/S\rceil$ for large $n$.
Then $s\le S$. The long test costs $O(n^3/S)$ and the short test costs
$O(n^{5/2}S^{2k})=O(n^3/S)$ since $(2k+1)\beta/3\le1/2$.
The pair bound costs another $O(n^3/S)$. This proves the third row of
the table.

**Consequence for cubic delay.** The proof still gives a power saving
if $\kappa^{-1},C\le n^{o(1)}$, as $c^{-1}=n^{o(1)}$ then changes the
cost by a subpower factor. In a sequence with $\operatorname{rt}\ge\delta n^3$
for fixed $\delta>0$ and fixed $k\ge2$, select one letter for each
directed edge between distinct cycles and use the uniform distribution.
Every cut has flow at least $1/(k(k-1))$ in both directions.
For every such selection some cut must have a ratio of opposite flows
at least $n^\epsilon$ for some fixed $\epsilon>0$ and all large $n$.
Otherwise a subsequence with maximum ratio $n^{o(1)}$ contradicts the
bound just proved. The cut may depend on the selection.
