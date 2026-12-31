---
id: L-PERMUTATION-RATE
status: proved
statement: "Let permutation letters act transitively on X of size n≥2 with directed diameter h. Given a symmetric integer array μ on X with μ(xa,ya)≥μ(x,y)−1 for each letter a, take K≥1 values with gaps at least 8h and put q=⌈8712n/K⌉. Every real row y on X has a permutation word g with 1≤|g|≤h and ‖yM_g−y‖²≥|g|(max y−min y)²/(64 q²√h), hence at least |g|‖y‖²/(64n q²√h) for centered y."
requires: [D-ACTIONS, L-PERMUTATION-BANDS, L-ROW-INTERVALS]
---

# A displacement rate from separated merging lengths

[Map](main-deletion.md) · Uses [D-ACTIONS](def-actions.md),
[L-PERMUTATION-BANDS](lem-permutation-bands.md) and
[L-ROW-INTERVALS](lem-row-intervals.md)

Use $n=|X|$ and $q=\lceil 8712 n/K\rceil$. All permutations and
norms in this proof are restricted to $X$. In a synchronizing DFA
the merging length array satisfies the hypothesis by appending a
merger after the given letter. The merger may leave $X$.

For a real row $y$ with range $\max y-\min y=1/\sqrt n$ set

$$
 A=\max_{g:\,1\le |g|\le h}
      \frac{\|yM_g-y\|^2}{|g|},
$$

where $g$ ranges over words in the chosen subalphabet. We show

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
$1/\sqrt n$ by normalization. Divide this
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
proves (1) uniformly under the range normalization. All paths in
this step are directed words over the given letters. Rescaling gives
the stated bound for arbitrary nonconstant rows. For a constant row
take any one subalphabet letter. For a centered row the range is
at least $\|y\|/\sqrt n$. The stronger range form also applies to
[rows left after removing coordinates](lem-permutation-sweep.md).

This argument applies to the [whole state set](thm-transitive-subcubic.md)
and to [one large orbit](thm-permutation-orbit.md).
