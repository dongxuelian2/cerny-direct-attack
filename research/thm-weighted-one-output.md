---
id: T-WEIGHTED-ONE-OUTPUT
status: proved
statement: "In a strongly connected synchronizing n-state DFA of diameter Δ let p∈Qv stay separate from Qv∖{p} through B. Fix a,q∈Q, M≥0, F⊆Q and t with |Ft∖{qt}|≤1. If L=Δ+(⌊2M⌋+1)(2n+|v|+Δ+|t|) and L+|t|≤H≤B, a law on words |w|≤L sending a to q satisfies Pr(bw∈F)<1/M simultaneously for every b with μ(a,b)>H when M>0. For each nonnegative row of mass ≤M supported on these companions, a single such word sends mass <1 to F."
requires: [T-ONE-REMAINING-OUTPUT]
---

# A common law for all separated companions at one output

[Route](main-pair-orbits.md) · Uses [T-ONE-REMAINING-OUTPUT](thm-one-remaining-output.md)

The number of positions carrying mass need not be bounded by
$M$. A small atom can join many others to form a substantial
contribution. We charge these mergers separately.

*Proof.* First fix the row. Write $x$ for the current first
state, $z$ for the current companion row and $s$ for the length
already spent. The first state and every occupied position stay
separate through $H-s$. We allow a step to discard some mass if
any successful suffix for the reduced problem can be converted
into one for the old problem at the stated cost. Call a position
heavy if its mass is at least one. Use the nonnegative potential
$$
    \Psi(z)=\#\{b:z_b\ge1\}+2\sum_{0<z_b<1}z_b\le 2M .
$$
Moving a row by a word never increases this potential. It falls
by at least one if two heavy positions merge or if a heavy
position is formed entirely from light positions. Indeed these
statements hold separately on each fibre of the word.

If there are no heavy positions, route $x$ to $q$ in at most
$\Delta$ letters. If the mass reaching $F$ is below one, stop
with that route. Otherwise append $t$ to it. No occupied position
can reach $qt$ by the separation budget. Thus the mass that
reached $F$ goes to a single point, making a heavy position
entirely from light inputs. Use this word as the next prefix.

Otherwise let $S$ consist of the heavy positions and set
$\ell=2n+|v|$. If a word of length at most $\ell$ merges two
members of $S$, use that word. If none does, $S\cup\{x\}$ is
independent through $\ell$. The two-prefix argument of
[T-ONE-REMAINING-OUTPUT](thm-one-remaining-output.md) gives
$s_1,s_0$ of length at most $\ell$ ending in $v$, with
$$
                  xs_1=xs_0,\qquad p\in Ss_1\setminus Ss_0 .
$$
If $(zM_{s_0})_p\ge1$, choose $s_0$. The new heavy position at
$p$ came entirely from light inputs. In the other case choose
$s_1$ and delete the entire mass at $p$. This decreases the
potential by at least one. To lift a successful suffix $r$ for
this reduced row, use $s_1r$ if $pr\notin F$. If $pr\in F$,
use $s_0r$. Indeed $prt\ne qt$ by separation on the first
branch. Any companion on the second branch reaching $F$ under
$r$ must also reach $prt$ after $t$. Protection forces its
position just after $s_0$ to have been $p$. The mass there was
strictly below one.

There are at most $\lfloor2M\rfloor$ decreasing steps, each
costing at most $2n+|v|+\Delta+|t|$, and a final route. Even
with an extra step for testing, all prefixes fit in $L$, and
every comparison after $t$ fits in $H$. When lifting a suffix,
each alternative prefix fits the same step budget, so changing
a choice preserves all the separation estimates.

For the law take $M>0$. If there are no eligible companions,
use any route. Otherwise apply the row conclusion to $M$ times
an arbitrary probability distribution on them. In the finite
game with entries $\mathbf1_{bw\in F}$, every such distribution
admits a word with expected entry strictly below $1/M$. The
maximum over distributions of the minimum is attained, hence
also strictly below $1/M$. Minimax gives the claimed common
law. $\square$

In particular for $a=q$ these are loops at $q$. Even a companion
chosen before sampling the loop has the same bound, conditionally
on its current position and the remaining separation budget.
Laws for different terminal fibres need not coincide.
