---
id: L-PERMUTATION-BANDS
status: proved
statement: "Let permutation letters act transitively on X of size n≥2 with directed diameter h. Take a symmetric integer array μ on X with μ(xa,ya)≥μ(x,y)−1 for each letter a, and K≥1 values of μ with gaps ≥8h. For every row y on X, write Δ=max ‖yM_g−y‖² over permutation words through length h. There are radii r_x≥0 with ∑ r_x²≤64nΔ/K and ∑ 1/|{v∈X:|y(v)−y(x)|≤r_x}|≤132n/K."
requires: [D-ACTIONS]
---

# Two ways to transport a distance level

[Map](main-deletion.md) · Uses [D-ACTIONS](def-actions.md)

In a synchronizing DFA one may take the full merging lengths
$\mu$ with $\mu(x,x)=0$, since appending a merger proves the
one-step inequality. The [quotient application](thm-rooted-parts.md)
uses maxima of these lengths over parts. All calculations are on
$X$, with $n=|X|$. No action outside $X$ is imposed on the subalphabet.
The directed diameter $h$ uses only its permutation action on $X$ and
satisfies $1\le h\le n-1$. The conclusion relates two potential
obstructions to a short reset. Many different merging lengths force
a row moving very little under the short permutations to have many
coordinates close to each of its values, with a separate radius at
each state.

## Distance bands in each row

For every $u,z$ choose a permutation word $g_{uz}$ of length at most
$h$ taking $u$ to $z$. Define two permutations taking $u$ to $z$ by

$$
 P_{uz}=M_{g_{uz}},\qquad N_{uz}=M_{g_{zu}}^{-1}.
$$

Write $xP_{uz},xN_{uz}$ for the respective images of $x$. Iterating
the one-step inequality along the selected words gives

$$
 \mu(xP_{uz},z)\ge\mu(x,u)-h,\qquad
 \mu(xN_{uz},z)\le\mu(x,u)+h.                              \tag{1}
$$

In the second inequality the paid transport goes from $z$ to $u$.
No short word for its inverse is required.

Sort the $n$ entries of each row $\mu(u,\cdot)$ in increasing
order, counting ties. Corresponding entries of any two sorted rows
differ by at most $h$. Indeed the first bijection in (1) matches the
entries with decreases at most $h$, giving the same inequality after
sorting. Interchange $u,z$ for the other inequality.

Write $t_1<\dots<t_K$ for the chosen levels and put

$$
 m_i=\max_u|\{x:|\mu(x,u)-t_i|\le h\}|.
$$

Each $m_i\ge1$ by the choice of the levels. The sorted-row
comparison and symmetry of $\mu$
show that for **each** $x$ there are at least $m_i$ states $u$ with
$|\mu(x,u)-t_i|\le2h$. Choose a set $U_i(x)$ of exactly $m_i$ of
them. These sets are disjoint for fixed $x$. In particular $K\le n$.

## Counting disagreements

Fix $u,z,i$. Compare the truth values of

$$
 \mu(xP_{uz},z)\ge t_i,\qquad \mu(xN_{uz},z)\ge t_i
$$

as $x$ varies. Each test holds equally often, since both maps are
permutations. The number of disagreements of either orientation
therefore equals the number with the first false and the second true.
By (1) each of the latter has $|\mu(x,u)-t_i|\le h$. Thus at most
$2m_i$ disagreements occur in total. Write $d_i(x,u,z)$ for their
indicator, and define

$$
 a_x=\frac1n\sum_{z,u}\sum_{i=1}^K\frac{d_i(x,u,z)}{m_i},
 \qquad
 b_x=\frac1n\sum_{z,u}\sum_{F\in(P_{uz},N_{uz})}
                |y(xF)-y(x)|^2 .
$$

The last sum counts the two maps with multiplicity. A permutation
and its inverse give the same squared displacement. Consequently

$$
 \sum_x a_x\le 2nK,\qquad \sum_x b_x\le 2n\Delta.           \tag{2}
$$

Set $r_x^2=32b_x/K$ and $B_x=\{v:|y(v)-y(x)|\le r_x\}$.
This proves the estimate on the radii.

## Missing levels have a cost in both directions

Fix $x$. For each $z$ call $u$ bad if either $xP_{uz}$ or $xN_{uz}$
lies outside $B_x$. The mean number of bad $u$ over $z$ is at most
$K/32$, by the choice of $r_x$ (zero if $b_x=0$). Choose $z$ such
that

$$
 \#\{\text{bad }u\}\le K/8,\qquad
 \sum_u\sum_i d_i(x,u,z)/m_i\le 4a_x.                    \tag{3}
$$

Each bound fails for at most a quarter of the choices. Discard
indices $i$ for which fewer than $m_i/2$ members of $U_i(x)$ are
good. Disjointness discards at most $K/4$ indices.

Write $s=|B_x|$. If $s\ge K/4$ we already have $1/s\le4/K$.
Otherwise also discard indices whose $t_i$ lies within $3h$ of any
member of $V=\{\mu(v,z):v\in B_x\}$. This discards at most $s$
indices by the spacing. At least $K/2$ thresholds remain. Group
them by the open intervals of $\mathbb R\setminus V$ containing them.
There are at most $s+1$ groups.

For a remaining $i$ and a good $u\in U_i(x)$ both transported levels
lie in $V$. The first is at least $t_i-3h$ by (1), so it lies
strictly above $t_i$. The second is at most $t_i+3h$, so it lies
strictly below $t_i$. They therefore disagree at **every** threshold
in the same group $G$ as $i$. Using the disjoint input sets again,
then Cauchy–Schwarz twice, gives

$$
 4a_x
 \ge \tfrac12\sum_G\left(\sum_{i\in G}m_i\right)
                       \left(\sum_{j\in G}1/m_j\right)
 \ge \tfrac12\sum_G |G|^2
 \ge \frac{K^2}{8(s+1)}\ge\frac{K^2}{16s}.
$$

Thus $1/|B_x|\le4/K+64a_x/K^2$ in both cases. Sum using (2).
The reciprocal weights allow arbitrary variation of the $m_i$.
The [interval lemma](lem-row-intervals.md) turns the two summed
bounds into an approximation by a row with few distinct values.
For the full state set one can take $t_i=8hi$ through the maximum
merging length by [following a shortest merger](thm-pair-return-cover.md).
