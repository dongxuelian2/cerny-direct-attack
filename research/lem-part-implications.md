---
id: L-PART-IMPLICATIONS
status: proved
statement: "Let rooted B permute m≥2 parts transitively on n states with sink K. A section of cost L chooses one point per part so every two are simultaneously the sole points of their parts in Kt for some B-word t through L. If some B-word through g≥1 collapses one K-fibre and Ku meets each part in ≤2 points for a B-word u of length ℓ then there is a section in Ku of cost 2(g+n−1)+ℓ. Given any section of cost L in a synchronizing extension, allow B-letters and all words through L+3(n−1) sending the two input K-fibres into single K-fibres separately. Every pair of labels can then reach equality."
requires: [D-DELETION-KERNELS, T-KERNEL-RETURNS]
---

# Implications on at most two representatives per part

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md)
and [T-KERNEL-RETURNS](thm-kernel-returns.md)

Write $\pi:Q\to X$ for the part map, $|X|=m$, and
$K_i=K\cap\pi^{-1}(i)$. Each $K_i$ is nonempty by transitivity
and closure of $K$. Every word over $B$ permutes the labels.
Its image on $K$ therefore still meets every part.

A step at $ij$ with a word $v$ is allowed when $K_i v\subseteq
K_p$ and $K_j v\subseteq K_q$ for some $p,q$. The next pair is
$pq$, allowing $p=q$. Only the two input fibres have to pass
this test. In particular a word chosen for one pair can split
other parts.

## Choosing representatives using only the restriction

Put $T=g+n-1$. Give each $i$ the domain $U_i=Ku\cap K_i$, of
size one or two. For distinct $i,j$, forbid $x\in U_i,y\in U_j$
if **no** $B$-word $v$ of length at most $2T+\ell$ satisfies

$$
 Kv\cap K_i=\{x\},\qquad Kv\cap K_j=\{y\}.
$$

We prove that a simultaneous choice avoiding all prohibitions
exists. The words realizing the different pairs may differ.

## One fixed suffix propagates every implication

For **each** $z\in K$ there is a $B$-word of length at most
$T$ taking some entire $K$-fibre to $z$. Use the given
collapse and then a path inside $K$. For any $x\in U_i$ take
a predecessor of $x$ in $K$ under $u$ and apply this construction
before $u$. We obtain a word $t$ ending in $u$, of length at
most $T+\ell$, with
$$
 Kt\cap K_i=\{x\}.
$$
The equality uses the bijection of part labels. Say that $t$
forces this choice.

For this **same** $t$, whenever it forces $x'$ at $i'$ and
$x',y$ is forbidden at $i',j$, we must have $y\notin Kt\cap K_j$.
Otherwise use a prefix of length at most $T$ forcing a predecessor
of $y$ under $t$. The old forced choice survives because prefixing
by a $B$-word can only shrink $Kt$, still meeting every part.
The combined word of length at most $2T+\ell$ realizes the
forbidden pair, a contradiction.

Thus $t$ forces the other choice at $j$ if its domain has size
two. If $y$ was the unique choice, the contradiction is immediate.
In following an implication chain, each test uses the original
$t$ and a separate hypothetical prefix. The length never increases
with the number of implications.

## Simultaneous choices

Start by assigning all the singleton domains. They are forced
by every suffix just constructed, so they have no conflict. When
a choice is assigned, propagate every prohibition involving that
choice by forcing the alternative at the other end. Close under
this rule. Equivalently a forbidden pair $x,y$ gives implications
from $x$ to the alternative to $y$ and from $y$ to the alternative
to $x$ when those alternatives exist.

Suppose a consistent closed assignment has been made on some
parts. Choose either value at an unassigned part. All consequences
of this new choice alone hold for a single forcing word $t$, so
they are consistent. They cannot require changing a previously
assigned value. In fact if an implication path ends at the opposite
of an old choice, reverse the path and take alternatives at every
step. This forces the opposite of the new choice from the old
assignment, contrary to closure. An implication to a forbidden
singleton is already impossible by the forcing argument. Combining
the two closed assignments is therefore consistent and closed.
Continue to get one representative $x_i$ for every label.

## From a section to paths on pairs

Use any section $x_i\in K_i$ of cost $L$. This means that
every two of its choices can be forced together by a $B$-word
through $L$. The next argument only needs this property and
synchronization of the full alphabet. Allow steps through
$L+3(n-1)$. For the section just constructed this is at most
$5n+2g+\ell$. Suppose the graph
$H$ of pairs unable to reach equality has an edge. Each permutation
of $X$ induced by a letter of $B$ takes its edges to edges, so
is an automorphism by finiteness. Thus every $B$-word preserves
nonedges as well, including equality. Every allowed step at an
edge must end at an edge.

For $ij\in E(H)$ take a short word realizing $x_i,x_j$. It sends
two entire $K$-fibres to these points. Their input labels also
form an edge of $H$. Append **any** full-alphabet word $f$ through
length $n-1$. Route the resulting two points into $K$ by a
$B$-suffix of length at most $2(n-1)$, one at a time using
closure. This is an allowed step since its length is at most
$L+(n-1)+2(n-1)$.
The final labels form an edge. Hence already
$\{\pi(x_i f),\pi(x_j f)\}\in E(H)$ by the automorphism property.

Adjoin to the original DFA the auxiliary retraction $w$ sending
every point of part $i$ to $x_i$. The enlarged automaton still
synchronizes. Its short returns on $Qw$, with prefix length
through $n-m+1$, must synchronize by the return theorem.

For every original word $f$ through length $n-1$, the map
$i\mapsto\pi(x_i f)$ preserves $H$ by the choice of representatives.
Even if the prefix of a short return uses the auxiliary letter,
split at its occurrences. The return acts on the labels by a
product of these maps, since each original segment has length
at most $n-m+1\le n-1$. All short returns thus preserve the
nonempty loopless graph $H$, a contradiction.

Only the allowed steps enter the [quantitative bound](thm-rooted-double.md).
The auxiliary retraction tests consistency and incurs no charge
in an original word.
