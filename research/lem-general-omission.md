---
id: L-GENERAL-OMISSION
status: proved
statement: "For m≥1 in the general DFA convention requiring some marked state omissible from Q, the modified pair-table test uses N=binom(m+2,2) states for q≥2N−2 and at most q+min(r,q+m) otherwise."
requires: [T-PAIR-FLAGS]
---

# The general automaton in Lemma 3

[Route](main-arrivals.md) · Uses [T-PAIR-FLAGS](thm-pair-flags.md)

<a id="problem4-general-avoidable-formula"></a>

Use the survey convention that at least one member of $A$ can be
omitted from **$Q$**. Here neither strong connectivity nor
synchronization nor reachability of $S$ is required. Denote this
maximum by $G(q,r;m)$, where $n=q+r$. The following substitutions in
(FA5) give the same complexity bounds for this version. In this
subsection take $N=K+1=B$ and $T=N+B-2$. Only the first loss
of one reservoir point needs to be simulated.

* At $q<T$ use $b=\min(r,q+m)$ protected points and $q+b$ states.
  Replace the graph conditions by a path from the full set to a
  subset omitting some member of the protected set. Invariance of
  an actual affine hull would contradict this path.
* At $q\ge T$ use $N$ states and pure pair tables. Distinguish
  $z\in S$ and require a path from the full set to a subset missing
  $z$. Define $a(z)=0$, $a(x)=p(z,x)$ for $x\ne z$. Include in
  the maximal alphabet just the maps satisfying (FA3) and
  $a(xf)\le a(x)+1$ for all $x$. No affine flag is needed.
  By relabeling one can fix $z$ as the first state.
* Both sums still stop at $B$. For $m=0$ the value is one.

**Why Frankl–Pin still suffices.** Restrict to $U=S\Sigma^*$,
the union of images of $S$. A mark $z$ avoidable from $Q$ remains
avoidable from $U$. Suppose $ac(S,A)>m$. Every $x\in U$ appears
within $m$ steps, hence co-occurs with $z$. If $S$ were
incompressible, no pair involving $z$ in $U$ could merge. Take any
minimum-rank word on $U$. Its kernel has singleton block $\{z\}$.
Every minimum image must meet that block, since applying the word
to such an image preserves its size and hits every block. Every
image of $U$ contains a minimum image (prepend a minimum-rank word).
This contradicts avoidability. Thus either $ac\le m$ or $S$ is
compressible, when the shortest-compression set-pair proof gives
$c(S)\le B$. This uses the full-set meaning of avoidability.

**Size changes.** Write $d=|Q\setminus U|\le m$. Restore these
points after a construction on $U$ by giving each the outgoing
arrows of one retained point and keeping all targets inside.
Every nonempty full image then equals the corresponding full
image of the restricted machine. For small $q$, apply the
protected-block argument on $U$ as in (FA1) for a delay at least
$m+2$. From the full set the same correspondence holds until the
first missing protected point, even after compression. For
$q=m+1$ the lower construction meets the survey upper bound.
For larger $q$ the lower constructions supply $m+2$. Adding fixed
protected points gives the reverse inequality.

For large $q$ take an extremal delay $L\ge m+2$. Form (FA4) on
$U$ with defect $m-d$. Every protected point lies in $R$ because
every charged point is missing in an image of depth at most $m$.
In particular some full image of $U$ loses a point of $R$.
Change the size of $U$ to $N-d$. Indeed $k\le B_{m-d}-1$
where $B_i=\binom{i+2}{2}$, so $N-d-k\ge1$. The safety argument
for partial matchings holds for every $u\ge1$ when $l\le u$.
Follow an old word up to the first loss of a reservoir point from
the full image. While the reservoir stays full, $e=j=b$ at every
step. Match every slot to an exit target, preserving the internal
image exactly. At the first loss there is an unhit slot. Leave it
and one target unmatched, matching the remainder arbitrarily.
The unmatched slot now gives a missing point in the new reservoir.
Choose it as $z$ and restore the $d$ outside points. Set pair times
involving restored points to $L$. The copied table satisfies the
extra arrival inequality by the original shortest paths on $U$,
with new reservoir times zero and restored-point times $L$.
Redirections go to points of arrival time at most one.
The sparse row bound against $S$ still holds because only the
original exceptional positions in $S\cap W$ can remain.

Conversely take any feasible large-$q$ table. Add the path of
transpositions starting at $z$ as in (FA1). Set the time of a
new point against an old point $x$ to $a(x)$ and between two
distinct new points to zero. The extra inequality handles old
letters and the definition of $a$ handles swaps. Thus (FA3)
and the same missing-point delay hold. After avoiding $z$ from
the full old set, successive swaps carry that vacancy to a
protected point. This proves attainment. Feasibility at the
extremal delay implies feasibility below it by truncating the
tables (including $a$), completing the proof of the sum formula.
