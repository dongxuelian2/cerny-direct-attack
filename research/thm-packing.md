---
id: T-PACKING
status: proved
statement: "Along any sequence of complete synchronizing automata with n→∞, cubic delay on a subsequence is equivalent on a subsequence to ≥an disjoint k-sets with ≤C|w|/n² blocks missed by Qw for every word w, for fixed k≥1,a>0,C<∞."
requires: [D-RESET-PROFILE]
---

# Cubic delay and inefficient disjoint packings

[Route](main-inverse.md) · Uses [D-RESET-PROFILE](def-reset-profile.md)

The target is $\operatorname{rt}=o(n^3)$ uniformly over complete synchronizing
automata with arbitrary finite alphabets. We use right actions, count original
letters, and write $w^{-1}F=\{p:pw\in F\}$. The empty word has length zero.

* [Theorem 1](#packing) gives an equivalent formulation of the global problem.
  It uses disjoint sets of **one fixed cardinality**, with no reachability
  condition on the family.
* [Theorem 2](thm-weighted-packing.md#weighted) gives a weighted equivalent. In a sequence with
  cubic delay, one row of masses works for an entire distribution of
  disjoint families. Every family has a long-lived set of representatives.
* [Theorem 3](thm-random-returns.md#returns) gives a sufficient condition in terms of random
  returns. Its permutation case gives $O(n^{14/5}(\log n)^{1/5})$ with
  arbitrary ranks for all other letters.
* [Examples and obstructions](lem-packing-tests.md#tests) explain the choices of variables.
  The [open step](goal-packing.md#target) is an inequality for all such automata.

It suffices to work with strongly connected automata. A reset state is
reachable from every state, so the condensation has one sink component.
As long as an image meets its complement, route one such point into the
component within $n-1$ letters. The number outside decreases. This costs
at most $n(n-1)$ in total. The restriction to the component synchronizes.
A uniform little-oh bound on its size gives the desired bound on $n$,
splitting bounded and growing component sizes.

<a id="packing"></a>
## 1. How many sets can one word avoid per letter?

Write $R$ for the shortest reset length. For a disjoint family
$\mathcal F$ of nonempty sets define
$$
 D_{\mathcal F}(w)=\#\{F\in\mathcal F:w^{-1}F=\varnothing\},\qquad
 B(\mathcal F)=\max_{|w|>0}\frac{D_{\mathcal F}(w)}{|w|}.
$$
One can take the maximum over shortest representatives of the finitely
many transformations with positive gain, assigning value zero if there
are none. A reset gives
$$
 R B(\mathcal F)\ge |\mathcal F|-1. \tag{1}
$$
The inverse sets are disjoint again after any common prefix, with empty
sets staying empty. The word order is important here.

**Theorem 1.** Along any sequence with $n\to\infty$, a subsequence has
$R=\Omega(n^3)$ if and only if on a subsequence there exist fixed
$k\ge1$, $a>0$, $C<\infty$ and disjoint $k$-sets numbering at least
$an$ such that
$$
 D_{\mathcal F}(w)\le C|w|/n^2\qquad\text{for every word }w. \tag{2}
$$
In the forward direction the sets can be taken as fibres of one word
$u$, with its image independent in the graph of pairs mergeable in
fewer than $n^2/C$ steps.

*Proof.* Suppose $R\ge\delta n^3$ with $0<\delta\le1$.
Minimize $\operatorname{rank}(u)+\lambda|u|$ with
$\lambda=2/(\delta n^2)$. Comparison with the empty word gives
$|u|\le\delta n^3/2$. A shortest merger of a pair visits each distinct
unordered pair at most once. Hence
$$
 R\le |u|+(\operatorname{rank}(u)-1)\binom n2,
$$
so $\operatorname{rank}(u)\ge\delta n$. For every subfamily of its
fibres, comparison with $wu$ gives
$D_{\mathcal F}(w)\le\operatorname{rank}(u)-\operatorname{rank}(wu)
\le\lambda|w|$. Comparison with $uw$ gives the independence assertion.
At least $\delta n/2$ fibres have size at most $\lceil2/\delta\rceil$.
Group by size and pass to a subsequence. The converse follows from (1).
$\square$

**Finite form.** For each $2\le r\le n$ fix $K=\lceil2n/r\rceil$.
Suppose every disjoint family of at least $r/(2K)$ sets of one size
$1\le k\le K$ has $B(\mathcal F)>\lambda$ for $\lambda>0$. Then
$$
 R\le n/\lambda+(r-2)\binom n2 .
$$
Indeed the minimizer above has rank below $r$ by the same pigeonhole
argument. The maximizing word may depend on the whole family.

**Cuts of the same word.** Write $u=abc$, $P=Qa$, and let $\mathcal C$
be the complete partition into fibres of $c$. Set
$H(T)=\#\{F\in\mathcal C:F\cap T\ne\varnothing\}$. Every replacement
word $w$ satisfies
$$
 H(Pw)-H(Pb)\ge\lambda(|b|-|w|). \tag{3}
$$
This is the comparison with $awc$. Deleting a nonempty segment must
strictly increase the number of occupied blocks. Inserting a word at
any cut costs at most $\lambda|w|$ occupied blocks. This includes the
two endpoint tests of Theorem 1. It retains the common prefix and suffix
in the [shortest-history inequalities](thm-history-feasibility.md#direct-attack-fh1-global-shortcut-labels).

**Changing the suffix.** Consider the weaker condition below.
$$
 |w|=o(n^3)\quad\Longrightarrow\quad D_{\mathcal F}(w)=o(n). \tag{4}
$$
This condition gives the same equivalence on subsequences. All asymptotic
assertions about words quantify over sequences of words.
Condition (2) gives (4). If the reset ratios had lower limit zero, take
reset words on a subsequence with ratios tending to zero and empty words
elsewhere, contradicting (4). The gain of passing to (4) is closure
under a change of suffix. Every subfamily of the nonempty $v^{-1}F$
for $|v|=o(n^3)$ satisfies (4), by applying the original bound to $wv$.
