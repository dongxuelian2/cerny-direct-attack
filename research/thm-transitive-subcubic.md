---
id: T-TRANSITIVE-SUBCUBIC
status: proved
statement: "In any synchronizing n-state DFA (n≥2) whose permutation letters act transitively with directed state diameter h, let D be the maximum length of a shortest pair merger under the full alphabet. Then rt≤(n−1)D and, for D≥8h, rt=O(n⁴ h^(5/2) log(n)/D²). Hence rt=O(n² h^(5/6) (log n)^(1/3))=O(n^(17/6) (log n)^(1/3)), uniformly over all alphabets and singular ranks."
requires: [D-ACTIONS, T-PAIR-RETURN-COVER, L-PERMUTATION-BANDS, L-ROW-INTERVALS, L-PERMUTATION-EXTENSION]
---

# Subcubic reset for transitive permutation letters

[Map](main-deletion.md) · Uses [D-ACTIONS](def-actions.md),
[T-PAIR-RETURN-COVER](thm-pair-return-cover.md),
[L-PERMUTATION-BANDS](lem-permutation-bands.md),
[L-ROW-INTERVALS](lem-row-intervals.md) and
[L-PERMUTATION-EXTENSION](lem-permutation-extension.md)

The permutation letters alone can take any state to any other in at
most $h$ letters. We use the most expensive pair merger to decide
between two constructions of a reset. Cheap pair mergers suffice
directly. A long sequence of distinct merging lengths forces a
lower bound on displacement per letter. This supplies short strict
extensions under arbitrary singular letters.

## A rate for every real row

Assume $D\ge8h$ and put

$$
 K=\lfloor D/(8h)\rfloor,\qquad q=\lceil 8712 n/K\rceil.
$$

For a centered real row $y$ of Euclidean norm one set

$$
 A=\max_{g:\,1\le |g|\le h}
      \frac{\|yM_g-y\|^2}{|g|},
$$

where $g$ ranges over words in the permutation letters. We show

$$
 A\ \ge\ \frac{1}{64n q^2\sqrt h}.                         \tag{1}
$$

The maximum squared displacement through length $h$ is at most $hA$.
Use the distance bands lemma followed by the interval lemma. We
obtain a row $z$ with at most $66\cdot132n/K\le q$ distinct entries
and

$$
 E:=\|y-z\|^2\le4096(n/K)hA\le qhA.                        \tag{2}
$$

The range from the least to the greatest entry of $y$ has length
at least $1/\sqrt n$ by centering and normalization. Divide this
range into $2q$ equal intervals of length $\ell$. At least $q$ have
no entry of $z$ in their interiors. In each of these take the open
middle half. An entry of $y$ in any such half contributes at least
$\ell^2/16$ to $E$. Some middle half $(a,b)$ therefore contains
a number $m$ of entries of $y$ satisfying

$$
 m\le 16E/(q\ell^2)\le 64nqE.
$$

A shortest directed permutation path from $\{x:y(x)\le a\}$ to
$\{x:y(x)\ge b\}$ has length at most $h$ and at most $m+1$.
Indeed the internal states are distinct and in neither endpoint
set. Its word $g$ gives displacement at least $b-a=\ell/2$ in
the terminal coordinate alone. Thus

$$
 A\ge\frac{\ell^2}{4(m+1)}
 \ge\frac{1}{16n q^2(1+64n q^2 hA)}.
$$

Writing $v=n q^2 A$, we get $v(1+64hv)\ge1/16$.
At $v=1/(64\sqrt h)$ the left side is at most $1/32$. This
proves (1) uniformly in $y$. All paths in this step are directed
words over the given letters.

## Two reset bounds on the same automaton

By homogeneity (1) gives the second hypothesis of the extension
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
