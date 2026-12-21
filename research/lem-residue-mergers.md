---
id: L-RESIDUE-MERGERS
status: proved
statement: "In a strongly connected synchronizing n-state DFA let p∈Qv stay separate from Qv∖{p} through B. For a∈Q, q∈P⊆Q, |Pt|≤2 and integer m≥1 put l=2n+|v|+|t|, (m+1)l≤B. Give C⊆Q∖{a} labels in an abelian group, with μ(a,c)>B for all c∈C. If every |w|≤(m+1)l with aw=q has the sum of labels sent to P in D, where 0∉D, and b initial labels lie in D, then some |s|≤ml has |C|−|Cs|≥(m−b)/2."
requires: [T-ONE-REMAINING-OUTPUT]
---

# A compulsory residue forces actual mergers

[Route](main-pair-orbits.md) · Uses [T-ONE-REMAINING-OUTPUT](thm-one-remaining-output.md)

Only labels with a prescribed possible sum need to be removed.
If a new label of that kind appears, it costs a merger. The
prefix witnessing the rank loss is an actual word even though
the proof sometimes ignores one of its positions temporarily.

*Proof.* Use $m$ steps of length at most $l$ each. Maintain
a first state $x$ and a set of active positions with labels,
starting at $a,C$. When positions merge, add their labels.
Keep positions even when the sum is zero. At the start of step
$i+1$, $0\le i<m$, every suffix $r$ of length at most
$(m+1-i)l$ taking $x$ to $q$ sends an active sum in $D$ to $P$.
The first state stays separate from all positions through
$B-il$. Previously set-aside positions stay separate from
one another and from all active positions through that same
remaining budget.

If some word through $l$ merges two active positions, append
such a word and carry all active labels forward. The assertion
on suffixes persists by concatenation. A drop of $d$ in active
size from such a step creates at most $d$ new labels in $D$,
since each new occurrence requires a nonsingleton fibre.

Otherwise all active positions and $x$ are independent through
$l$. Let $S$ be the active positions with labels in $D$.
If $S$ were empty, route $x$ to $q$ in at most $n-1$ letters.
At most one active position could reach $P$, by independence
after appending $t$ and $|Pt|\le2$. The sum would be zero or
one label outside $D$, a contradiction.

Apply the [two-prefix argument](thm-one-remaining-output.md)
to $x,S$. It gives $s_1,s_0$ of length at most $2n+|v|$
ending in $v$ with
$$
                   xs_1=xs_0,\qquad p\in Ss_1\setminus Ss_0 .
$$
Append $s_1$ and set aside the position at $p$. Its label
lies in $D$ and it stays separate by protection. This step
decreases the number of active labels in $D$ by one.

To check the suffix assertion, take any $|r|\le(m-i)l$
with $xs_1r=q$. If $pr\notin P$ the assertion follows
from $s_1r$. The case $pr\in P$ is impossible. Indeed
$prt\ne qt$ by separation from the first state on the
$s_1$ branch. On the $s_0$ branch any active position
reaching $P$ after $r$ must reach $prt$ after $t$ since
it also stays separate from the first state and there
are at most two outputs. Protection then forces that
position just after $s_0$ to be $p$. There was at most
one such input by independence, and its label is outside
$D$. This contradicts the preceding assertion applied
to $s_0r$. Both checks use at most the remaining budget
including $t$. Labels set aside in earlier steps are absent
from the preceding assertion on **both** branches.

Thus all $m$ steps are possible. Write $d_*$ for the sum
of the drops in the merger steps. There were at most $d_*$
merger steps and at most $b+d_*$ steps setting a position
aside. Moreover, on the actual word $s$ consisting of the
appended choices, positions set aside remain separate.
Hence $|C|-|Cs|=d_*$ and $m\le b+2d_*$. $\square$

The group can be $\mathbb R/\mathbb Z$. In that case $D$
may be a short interval around the negative of a distinguished
nonintegral weight. The estimate involves only the number
of labels in that interval, even if many more labels can
later contribute to such a sum.
