---
id: T-TWO-REMAINING-OUTPUTS
status: proved
statement: "In a strongly connected synchronizing n-state DFA let t be a word, P a nonempty union of at most three fibres of t, q∈P. Assume pw≠zw for all p∈Pt, z∈Qt∖{p} and |w|≤B. For a∈Q and h≥1 companions b with μ(a,b)>H, put L=10000h^(5/3)(2n+|t|). If L+|t|≤H≤B, some word w of length ≤L sends a to q and every companion outside P."
requires: [T-ONE-REMAINING-OUTPUT, L-ALIGN-TESTS, L-HALF-COVER-COST]
---

# Selecting one input with two companion outputs available

[Route](main-pair-orbits.md) · Uses [T-ONE-REMAINING-OUTPUT](thm-one-remaining-output.md), [L-ALIGN-TESTS](lem-align-tests.md) and [L-HALF-COVER-COST](lem-half-cover-cost.md)

After the distinguished input goes to $q$, at most two
outputs in $Pt$ remain available to its companions. All
outputs of $Pt$ have the stated separation on $Qt$.
For a word $t$ with $1\le |Qt\cap F|\le3$, take
$P=t^{-1}F$. The theorem concerns this inverse set and
requires protection of the outputs $Qt\cap F$.

## A weighted condition preserved by two prefixes

*Proof.* Write $\ell=2n+|t|$. Suppose the conclusion fails.
At a current first state $x$ with length allowance $R$ we
will use a nonnegative half-integral row $z$ with entries at
most one, supported on companions. The condition is
$$
      zM_w b_P\ge1
                     \qquad(|w|\le R,\ xw=q).                     \tag{4}
$$
Initially $x=a$, $R=\lfloor L\rfloor$ and the indicator of
the companions satisfies (4).

First make the support together with $x$ independent by
the preliminary routing in [T-ONE-REMAINING-OUTPUT](thm-one-remaining-output.md).
Route each successive companion position to a preimage of
one fixed point $p\in Pt$, then apply $t$. This costs at
most $h\ell$. Coinciding companions need only one indicator
at their common position, since (4) for an indicator means
at least one hit. After subtracting the cost from $R$ we
have independence through $R+|t|$, by the separation
hypotheses. From here on keep this independence and debit
the maximum length used at each step from $R$.

Suppose the support is nonempty. The potential of
[L-HALF-COVER-COST](lem-half-cover-cost.md), with $N=h$,
starts at most $3h/2$ and will decrease. Consequently
$|z|\le3h/2$ and the support has size at most $3h$.
Use [the two prefixes](thm-one-remaining-output.md) on the
support and $x$, with protected point $p$ and word $t$.
They have length at most $\ell$, agree on their first
image, and only one of the two support images contains $p$.
Their two rows satisfy (4) at this new first state with
allowance $R-\ell$. They individually retain their counts
of entries one and one half, by independence.

Use [L-ALIGN-TESTS](lem-align-tests.md) with these two
colours and initial mark $p$. This costs at most
$(m-1)(n+|t|)$ letters, where $m\ge1$ is the number of
positions on which the final representatives differ.
Their union with the new first state is independent
through the remaining allowance plus $|t|$. Both rows
still satisfy (4), by the exact equality of the residual
test readings. The whole step has cost at most $m\ell$.

For every remaining test in (4), at most two positions
of this union of companion supports can go to $P$. Indeed
append $t$ to the test word. All occupied positions still
have distinct images including $qt$ from the first state.
The two half-integral rows therefore cover the same tested
singleton or pair. Use the rounding in
[L-HALF-COVER-COST](lem-half-cover-cost.md) decreasing the
potential by at least $m/(2000h^{2/3})$. The resulting
row satisfies (4) and its support is still independent
together with the first state.

## Length accounting

After any completed steps the sum of their $m$ values
is at most $3000 h^{5/3}$, since the potential started at
most $3h/2$. Including preliminary routing, the spent
length is at most $(h+3000h^{5/3})\ell$. This leaves room
for a further prefix pair and for the full alignment of
two sets of at most $3h$ elements each, including the
terminal $t$ in the separation budget. In particular
$R\ge n$ at every completed stage. A route from $x$ to
$q$ then rules out the empty support in (4). Thus a
further step is always possible, contradicting the bound
on the sum of the positive integers $m$. $\square$

The representatives and roundings are used under the
assumption that every word fails. They need not be realized
as an image of the original set. The final assertion is
about a single word applied to the original inputs.
Without protection of the specified outputs the
[quadratic bound](thm-prescribed-coordinate.md) still applies
under its separate hypothesis of a protected point.
