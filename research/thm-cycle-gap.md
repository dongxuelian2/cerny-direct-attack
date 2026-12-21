---
id: T-CYCLE-GAP
status: proved
statement: "With fixed permutation cycle count k and cubic delay, the selected fibres share a positive integer cycle weight d and thresholds M/b≥n^ε(k) with ε(k)>0. Every inverse image U=w⁻¹F for |w|≤n^(3/2) has size >M or size ≤b with dN b_U=dN b_F."
requires: [L-SLOW-FIBRES, L-CYCLE-COUNT]
---

# Exact conservation and a gap in inverse sizes

[Route](main-cycles.md) · Uses [L-SLOW-FIBRES](lem-slow-fibres.md), [L-CYCLE-COUNT](lem-cycle-count.md)

**Subsequent work.** See [results for long periods](main-phases.md) and [the draft for arbitrary fixed cycle count](main-records.md). The obstruction below uses the earlier permutation setting.

<a id="cycle-gap"></a>

Return to a permutation letter with a fixed number $k$ of cycles.
Assume the directed graph on the cycles is strongly connected using
some subalphabet of maximum indegree $n^{o(1)}$. The other letters
have unrestricted indegree.

**Inverse theorem.** Under the cubic hypothesis of Section 6 there are
a single positive integer row $d$ on the cycles and thresholds $b,M$
with $M/b\ge n^{\epsilon_k}$ for some $\epsilon_k>0$ such that for
every selected $F$ and every $|w|\le n^{3/2}$, $U=w^{-1}F$ satisfies
one of the alternatives
$$
   \bigl(|U|\le b\ \text{ and }\ dN b_U=dN b_F\bigr)
                  \qquad\text{or}\qquad |U|>M .                   \tag{13}
$$
Every selected fibre reaches the large alternative by length $n$.
Every word of **arbitrary length** over letters of indegree at most
$M/b$ has rank at least $|\mathcal F|$ and maximum indegree at most $b$.

*Proof.* Put
$$
 t_j=\frac{(k+1)^{j-k}}{8k},\qquad M_j=n^{t_j},\qquad
 h_j=\lfloor n^{3/2}\rfloor+2jn,\qquad 0\le j\le k .
$$
Let $W_j$ span the columns $V_F(w)$ for all selected fibres with
$|w|\le h_j$ and $|w^{-1}F|\le M_j$. These spaces are nested.
A strictly positive vector in any one would give, by (6), a combination
with every coordinate at least one and sum of absolute
coefficients at most $k\,k!M_k^{k-1}$ for large $n$. Apply $P$ to the
corresponding state columns and pair with $x$ as in (7).
The result is at least one. By (11) its absolute value is at most
$2L\sqrt{h_k+n}\,k\,k!M_k^{k-1}/n=o(1)$. Here the common input
for all fibres is essential.

There are $k$ inclusions and every dimension is at most $k-1$.
Choose $j<k$ with $W_j=W_{j+1}=W$. If $W$ contains a nonzero
nonnegative vector, apply Case II of Section 4 to a basis from $W_j$,
keeping the starting fibre of each column in both terms of its
difference. Choose the entering letter from the given subalphabet.
The new column has length at most $h_j+n+1\le h_{j+1}$ and inverse
size at most $n^{o(1)} M_j\le M_{j+1}$. It must belong to $W_{j+1}$,
contradicting its choice outside $W$.

Case I now gives a positive integer annihilator $d$ by (8) with
$d_i\le k!M_j^{k-1}$. Take $b=Ak!M_j^{k-1}$ and $M=M_{j+1}$.
Every inverse set in the stated window of size at most $M$ satisfies
the equality in (13), which bounds its size by $b$. Since
$t_{j+1}=(k+1)t_j$, we can take $\epsilon_k=t_0$ for large $n$.

For each $F$, Section 2 gives a word through length $n$ violating the
equality, hence attaining size greater than $M$. At a first such jump
in size, $w=fv$ has $|v^{-1}F|\le b$ and some target in $v^{-1}F$
has more than $M/b$ preimages under $f$.

Let $\Sigma_0$ consist of all letters of indegree at most $M/b$.
Induction on suffix length in (13) keeps each inverse set small
through length $n$ over $\Sigma_0$. The unprojected difference span
over this alphabet stabilizes by length $n$ as in Section 2. Thus $dN$
annihilates all its differences at every length. Each word image meets
every selected fibre since $dN b_F>0$, proving the rank bound.
The cycle rotations and the given connecting letters belong to
$\Sigma_0$ for large $n$. Hence any target can be routed into a selected
fibre by a suffix over $\Sigma_0$. The exact equality bounds the
resulting inverse size by $b$, proving the indegree bound. $\square$

## Global progress audit

1. **What changes.** The concentration of preimages and the imbalance
   of flows across cycle cuts give two different ways to test cubic
   delay. The rank lemma handles the costs of both tests in one estimate.
2. **Proof dependencies.** Sections 1–2 give the common argument.
   Sections 3, 4 and 5 give separate sufficient conditions. Section 6
   applies to all strongly connected synchronizing automata. Section 7
   adds the cycle and connectivity hypotheses and uses both cases of
   Section 4. The open target is a uniform $o(n^3)$ reset bound.
3. **Remaining obstacle.** For one word at most $n/M$ disjoint fibres
   have inverse size greater than $M$, but different fibres may require
   different words. Can the exact law in (13) constrain all the first
   jumps together? For unbounded cycle count the coefficient cost in
   (9) also grows rapidly. A sufficient general target in (12) is a
   nonnegative column of norm one with $o(\sqrt n)$ total coefficient
   cost through length $O(n)$ for every such family.
