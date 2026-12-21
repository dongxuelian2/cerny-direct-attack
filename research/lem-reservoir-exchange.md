---
id: L-RESERVOIR-EXCHANGE
status: proved
statement: "In the first-appearance reduction the reservoir Q∖W can be replaced by u≥max(m,2) states preserving delay ≥L and the required strong connectivity, synchronization and reachability. For arbitrary initial sets two reservoir states suffice."
requires: [L-ARRIVAL-SUPPORT]
---

# Bypassing simultaneous exchanges

[Route](main-arrivals.md) · Uses [L-ARRIVAL-SUPPORT](lem-arrival-support.md)

Let $k=|W|$. Keep $W$ and use a new set $R'$ of
$u\ge\max(m,2)$ points. The initial set becomes $(S\cap W)\cup R'$.
Copy the table on $W$ and use (FA4) on $R'$ with the same times on
$W$. For a letter $f$ retain the original arrows inside $W$.
Let $Z$ be the set of targets in $W$ supplied from $R$, $j=|Z|$.
Exactly $j$ inputs leave $R$. The $|R|-j$ staying inputs have
distinct outputs in $R$ disjoint from all outputs of $W$. Thus
there are $j$ remaining slots in $R$. Each slot carries the class
of inputs in $W$ mapping to it, possibly empty.

Choose any partial matching between these $j$ slots and the $j$
targets in $Z$. Redirect the entire class of each matched slot
straight to its partner, even for an empty class (in that case the
target disappears from the image). Let $l$ slots and $l$ targets
remain unmatched. Require $l\le u$. Send $l$ inputs of $R'$ bijectively
to these targets, send the other $u-l$ inputs injectively inside
$R'$, and assign the $l$ unmatched slots bijectively to the remaining
outputs there. Include every such choice and all permutations of $R'$.

**Safety of redirection.** Every collision in $W$ inputs is inherited
from $f$. For an output in $Z$ and an unchanged internal arrow
$y\to yf$, the old input in $R$ supplying that output proves
$$
                 p(z,yf)\le a(y)+1\le p(x,y)+1
$$
for any new supplier $x$ of $z$. Two distinct targets in $Z$ have
time at most one, by their two old suppliers in $S$. A target in
$Z$ paired with a reservoir output has time $a(z)\le1$. An unchanged
internal output $yf$ paired with a reservoir output has time
$a(yf)\le a(y)+1$. Two distinct reservoir outputs have time zero.
These cases and the unchanged internal pairs prove (FA3). All new
reservoir inputs have singleton fibres.

**Paths.** When the original reservoir is nonempty, any individual
arrow type can be retained. Strong connectivity transfers by
identifying the reservoir to one vertex in the state graph and using
the permutations to join successive paths. For synchronization,
represent a new pair by an old pair, keeping identities in $W$.
If $|R|=1$ and both new inputs lie in $R'$, first move one out
while the other stays, by leaving one target unmatched at an exit
letter. Follow an old merging word. At a step involving two
trajectories, reserve their used slots and exit targets as unmatched.
If their respective counts are $b,e$, leave
$l=\max(b,e)$ unmatched on each side. Both counts are at most $j$.
If $t$ trajectories must stay in the reservoir, then $l+t\le2\le u$.
Realize those arrows and the required equality or distinction of
their outputs. The reservoir identities can be chosen afresh at the
next step. This realizes every merger, hence synchronization.

**Reaching a prescribed image.** Along an old word from $Q$ to $S$
match the occupied points of $W$ and number $h$ missing from $R$.
Every prefix misses at most $m$ points. Call a target in $Z$ occupied
if its old supplier is present, and a slot hit if its class contains
a present input. Let $e,b$ be their respective counts. In the old
trajectory the next missing count inside $R$ is
$$
                             h'=h+e-b.
$$
Match occupied targets to hit slots and unoccupied targets to unhit
slots as far as possible. Exactly $l=|e-b|$ remain on each side.
If $e>b$, supply all remaining exits from present inputs, possible
since $l=h'-h\le m-h\le u-h$. If $b>e$, supply them from missing
inputs, possible since $l=h-h'\le h$. Internal occupancy agrees,
and the new reservoir has exactly $h'$ vacancies. The last image
is the required set. This argument tracks every prefix even for
arbitrarily long reaching words.

For $n\ge N$ we have $|R|,N-k\ge\max(m,2)$ with the general choice
of $N$ in (FA1). The smaller choice for arbitrary initial sets gives
at least two points and uses just the pair argument. Apply the construction
in both directions between $n$ and $N$. The required long instances
exist by the binary lower bounds ($3m$ for $m\le3$, $3m-1$ for
$m\ge4$, at these sizes). This proves the first line of (FA1).
