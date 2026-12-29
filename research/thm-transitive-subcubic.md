---
id: T-TRANSITIVE-SUBCUBIC
status: proved
statement: "In any synchronizing n-state DFA (n≥2) whose permutation letters act transitively with directed state diameter h, let D be the maximum length of a shortest pair merger under the full alphabet. Then rt≤(n−1)D and, for D≥8h, rt=O(n⁴ h^(5/2) log(n)/D²). Hence rt=O(n² h^(5/6) (log n)^(1/3))=O(n^(17/6) (log n)^(1/3)), uniformly over all alphabets and singular ranks."
requires: [D-ACTIONS, T-PAIR-RETURN-COVER, L-PERMUTATION-RATE, L-PERMUTATION-EXTENSION]
---

# Subcubic reset for transitive permutation letters

[Map](main-deletion.md) · Uses [D-ACTIONS](def-actions.md),
[T-PAIR-RETURN-COVER](thm-pair-return-cover.md),
[L-PERMUTATION-RATE](lem-permutation-rate.md) and
[L-PERMUTATION-EXTENSION](lem-permutation-extension.md)

The permutation letters alone can take any state to any other in at
most $h$ letters. We use the most expensive pair merger to decide
between two constructions of a reset. Cheap pair mergers suffice
directly. A long sequence of distinct merging lengths forces a
lower bound on displacement per letter. This supplies short strict
extensions under arbitrary singular letters.

## Two reset bounds on the same automaton

Assume $D\ge8h$ and put
$K=\lfloor D/(8h)\rfloor$, $q=\lceil8712n/K\rceil$. Every
multiple $8hi$ for $1\le i\le K$ occurs as a merging length
on a shortest merger from a pair attaining $D$. Hence the
[rate lemma](lem-permutation-rate.md), via
[two transports per level](lem-permutation-bands.md) and
[interval selection](lem-row-intervals.md), gives the second
hypothesis of the extension
lemma with $L=h$ and $\lambda=1/(64nq^2\sqrt h)$. Every nonempty
proper subset has a larger preimage within

$$
 2n-2+h-1+\lceil1536 n q^2\sqrt h\ln n\rceil
$$

letters. Iterating from a singleton proves
$\operatorname{rt}=O(n^2 q^2\sqrt h\log n)$. Since $K\le n$ and
$K\ge D/(16h)$, this is $O(n^4 h^{5/2}\log(n)/D^2)$.

Independently $\operatorname{rt}\le(n-1)D$ by merging pairs. Taking
two copies of this inequality and one of the preceding bound gives

$$
 \operatorname{rt}^3=O(n^6 h^{5/2}\log n).
$$

If $D<8h$ then $\operatorname{rt}<8nh\le8n^2$ already. Since
$h\le n-1$, this proves the two uniform bounds. The constants
are absolute. Transitivity of the permutation letters is used
before any alphabet reduction. Deleting letters until the alphabet
is minimal could destroy it.

For comparison, [Zhu, Theorem 1.4](https://arxiv.org/abs/2407.08135)
proves a quadratic bound for transitive permutation letters when
all ranks are at least $n-1$. The [cut theorem](thm-permutation-cuts.md)
gives a stronger estimate here when short lists on few cells are
available. The present proof assumes neither a bound on the
defects nor a small number of cells.

For large $h$ compare the [local transport estimate](thm-local-returns.md)
$O(n^{11/4}(\log n)^{5/4})$. It uses a different displacement
bound with separate budgets for different neighbourhood sizes.
