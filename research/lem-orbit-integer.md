---
id: L-ORBIT-INTEGER
status: proved
statement: "In a synchronizing n-state DFA, n≥8, let P have m≥2 states, O=Q∖P of size r, and 1≤H<m with 4rH²≤m. For every X⊆O of size ≤H use words of length ≤b permuting P and fixing X pointwise. Assume that for each real row on P of Euclidean norm ≤2n some convex combination of products of these words of total length ≤L averages it on P to error ≤n⁻⁵. Put D=(rH+1)(L+2bn), b,H,L positive integers. If no fibre through D contains >H points of P, each S⊆P of size 1 to H has a preimage with more than |S| points of P through D. Unconditionally some fibre through HD contains >H points of P."
requires: [D-ACTIONS, L-PERMUTATION-EXTENSION]
---

# Integer weights on states outside a large set

[Map](main-deletion.md) · Uses [D-ACTIONS](def-actions.md) and
[the basis test of L-PERMUTATION-EXTENSION](lem-permutation-extension.md)

All lengths count original letters. The words supplying the
averages can depend on $X$ and on the row. Their restrictions
to $P$ are permutations. Off $P\cup X$ their action is arbitrary.
For $X=\varnothing$ write $B$ for the full list of available words
through $b$ permuting $P$. Use $[U]$ for an indicator row.

Suppose the fibre bound through $D$ holds and some set $S$ of
size $t$ in the indicated range fails the conclusion. Use the
following tests $(U,q)$
$$
 (\{x\},H)\quad(x\in Q),\qquad (S,t).
$$
For a nonnegative integer row $\alpha$ on $O$ put
$\rho=[P]+\alpha$, extending by zeros, and write
$\ell(\alpha)=\sum_{x\in O}\alpha(x)$. Call $\alpha$ feasible
through $d$ when
$$
 \rho M_h\mathbf1_U\le q\qquad (|h|\le d)
$$
for every test, using the full alphabet for $h$. The zero row is
feasible through $D$. Each feasible entry is at most $H$ by
the singleton tests, so $\ell(\alpha)\le rH$.

## Passing to another integer row

Suppose $\alpha$ is feasible through $d$ with $L+2bn\le d\le D$.
For **any** word $f$ through $n-1$ put
$$
 \beta=(\rho M_f)|_O,\qquad z=(\rho M_f)|_P .
$$
We have $\ell(\beta)\le rH$ by the singleton tests and
$$
 \|z\|\le\|z\|_1=m+\ell(\alpha)-\ell(\beta)\in[m-rH,m+rH].
$$
In particular $\|z\|\le 2n$. We claim that $\beta$ is feasible
through $d-L-2bn$.

If a test fails there for $h$, write
$T=P\cap h^{-1}U$ and $Y=O\cap h^{-1}U$. Then
$$
 |T|\le q,\qquad |T|+\beta\mathbf1_Y\ge q+1.
$$
The first inequality uses feasibility of zero. If $T$ is empty,
$fh$ already violates feasibility of $\alpha$. Otherwise choose
$X\subseteq Y$ with at most $q+1-|T|\le H$ points carrying at
least $q+1-|T|$ units of $\beta$. This is possible by integrality.

For any product $g$ through $L$ from the list for $X$, the test
at $fgh$ gives
$$
 z M_{g|_P}\mathbf1_T\le q-\beta\mathbf1_X\le |T|-1.
$$
Only the contribution from $X$ was retained outside $P$.
Averaging $z$ using that same list gives a left side at least
$$
 |T|(1-rH/m)-\sqrt n\,n^{-5}>|T|-1,
$$
by $4rH^2\le m$. This proves the claim. It is the step that
permits restarting with **unit** entries on $P$.

## Increasing the outside sum

Take a word $f$ through $n-1$ with $\rho M_f\mathbf1_S\ne t$.
Indeed a reset sends $\mathbf1_S-(t/\|\rho\|_1)\mathbf1$ to
a nonzero constant column. The spans of its translates grow
from dimension one until invariant, so a word through $n-1$
already gives a nonzero pairing with $\rho$.
By feasibility $z\mathbf1_S<t$.

If $\ell(\beta)<\ell(\alpha)$, the row $z$ has mass at least
$m+1$. Averaging with $X=\varnothing$ gives a pairing with
$\mathbf1_S$ at least $t+t/m-\sqrt n\,n^{-5}>t$.
One actual product after $f$ therefore violates feasibility.

If $\ell(\beta)=\ell(\alpha)$, the row $y=z-[P]|_P$ is centered
and integral, with $y\mathbf1_S\ne0$. On $P$ choose a basis $x_i$
of the span of translates of $\mathbf1_S$ under the permutations
from $B$. Use translates by products of at most $m-1$ members of
$B$, by growth of spans. For every product $g$ from $B$ through
$L$, each $y M_{g|_P}x_i$ is nonpositive by feasibility at $fg$
followed by the basis word. The length used is at most
$n-1+L+b(m-1)$. At least one value is nonzero, since the span
contains the translate by the inverse of $g|_P$. This inverse
exists in the finite group of restrictions. Hence
$$
 y M_{g|_P}\sum_i x_i\le-1.
$$
Apply the convex combination averaging $z$. It fixes the
constant row on $P$, so the absolute value after averaging
is at most $n^{-5}m^{3/2}<1$, a contradiction.

Thus $\ell(\beta)>\ell(\alpha)$. Starting at zero we may
repeat $rH+1$ times, spending $L+2bn$ per step. The resulting
sum exceeds $rH$, which is impossible. This proves extension.

Finally, if the fibre bound already fails through $D$, the
unconditional conclusion follows. Otherwise start at one state
in $P$ and prepend the extending words, retaining points of $P$
in each preimage. After at most $H$ steps a single fibre contains
more than $H$ such points. The word used has length at most $HD$.

The [application](thm-orbit-integer.md) supplies both rapid
averaging and the opposing fibre bound from a large reset time.
The proof never assumes reachability of $P$ from $O$.
