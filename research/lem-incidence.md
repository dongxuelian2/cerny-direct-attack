---
id: L-INCIDENCE
status: proved
statement: "In a strongly connected synchronizing DFA, n≥2, ∅≠F⊊Q, ∅≠X⊆Q and h≥n, the real equations y(X∩w⁻¹F)=1 for |w|≤h are inconsistent. A minimum certificate of r columns has r≤|X|+1, rank r−1, connected intersection graph and no singly occurring point."
requires: [D-ACTIONS]
---

# Inverse sets on an arbitrary word image

[Route](main-incidence.md) · Uses [D-ACTIONS](def-actions.md)

<a id="global-inverse-circuits"></a>

This section relates the global reset problem to *exact* systems
of equations on small sets. We use right actions on a strongly
connected synchronizing automaton on $n\ge2$ states. Fix a nonempty
proper set $F\subset Q$ and write $b_U$ for the indicator column
of $U$. For an image $X=Qz$ and an integer $h\ge0$ put
$$
 \mathcal H_h(X,F)=\{X\cap w^{-1}F: |w|\le h\}.
$$
Repeated sets count once. Our equations, over the reals, are
$$
                 y(U)=1\qquad(U\in\mathcal H_h(X,F)),               \tag{I1}
$$
where $y$ is a row on $X$. A *certificate* is a list of distinct
members $U_i$ and nonzero coefficients $a_i$ satisfying
$$
          \sum_i a_i b_{U_i}=0,\qquad \sum_i a_i\ne0.                \tag{I2}
$$
Its size is the number of members. The indicators in (I2) may be
extended by zero to $Q$.

**Incidence lemma.** For every nonempty $X\subseteq Q$ and $h\ge n$,
(I1) is inconsistent. A smallest certificate has size $r\le |X|+1$.
Its columns have rank $r-1$. Its incidence graph on the columns,
joining intersecting sets, is connected, and each point of the union
occurs at least twice. The empty column alone has certificate size one.

*Proof.* Extend a proposed solution by zero off $X$. The spans of
$(M_w-I)b_F$ for $|w|\le i$, with $M_w$ the transition matrix,
start at dimension zero. An equality at consecutive indices implies
invariance by
$(M_{aw}-I)b_F=M_a(M_w-I)b_F+(M_a-I)b_F$ for each letter $a$.
Thus the span through $n$ contains all differences. The row would
give count one at every length. Routing a reset state outside $F$
gives zero. Linear duality gives (I2). For a shortest list any
second independent relation would allow cancellation of a coefficient
while retaining a nonzero coefficient sum, by first subtracting a
multiple of (I2) to give the second relation sum zero. This proves
the rank bound. Relations split over disjoint components, and a
coordinate occurring once forces its coefficient to vanish. $\square$
