---
id: L-PURE-TRANSFER
status: proved
statement: "At the reduced size N with a reservoir point and pure maximum L, adjoining q+r−N states along a transposition chain protects r marks through L−1 whenever q≥N+L−2."
requires: [L-ARRIVAL-SUPPORT, L-RESERVOIR-EXCHANGE]
---

# Transferring the pure maximum to protection

[Route](main-arrivals.md) · Uses [L-ARRIVAL-SUPPORT](lem-arrival-support.md), [L-RESERVOIR-EXCHANGE](lem-reservoir-exchange.md)

Take a maximizing machine at $N$, put $L=C(N,m)\le B$ by Frankl–Pin
and select $z_0\in R$. Extend every letter by the identity on
$z_1,\ldots,z_d$ where $d=q+r-N$. Add as separate letters the
adjacent transpositions along $z_0,\ldots,z_d$. Include every new
point in $S$ and protect the final $r$ new points. Under
$q\ge N+L-2$ their indices are at least $L-1$. The extended pair
table using (FA4) satisfies (FA3) since the new points are staying
inputs. A missing point must first appear at $z_0$ at positive time
before it can move one place per step along this path. Hence none of
the protected points can be missing before $L$. The old reaching word
still works when required. The graph is strongly connected. Two
points outside the old system can be merged by moving one to $z_0$,
applying an old word sending it away from $z_0$, and moving the other
to $z_0$. For a mixed pair first move its old point away from $z_0$
if needed. Old pairs merge by old words. The reverse bound follows
from $ac\le c$ and the first line of (FA1).

For the last line of (FA1) only $r>q+m$ needs proof. For a delay
$L\ge m+2$ every protected input has singleton fibre under each
letter, by reaching any partner within $m$ steps. Replace $A$ by
$b$ interchangeable points using the preceding exit construction
with $W=Q\setminus A$ and **empty matching**. This is possible
since $j\le q$ and both block sizes are at least $q+m$. Every safe
set contains the whole old block.
Its next image retains that block exactly when all external classes
entering it are hit. The external image is identical, so compression
and protection transfer together up to first success. For a pair, choose
the required inputs and keep the others free. If two staying inputs
are needed and $m=1$, the pair can simply stay fixed by a permutation.
For reaching, all $e$ occupied exits can be supplied since the new
block has at least $q$ present inputs and $j-e\le h$. The same
formula for $h'$ applies. The lower
constructions supply $L\ge m+2$ when $q\ge m+2$. For $q=m+1$
the known matching bound is $q$. This also proves enlargement of a
long instance to arbitrarily many protected points. Keeping any
nonempty subset of the enlarged block protected preserves the lower
bound, as used in (FA2). In this last enlargement the source block
can have any positive size. The new one can be taken larger than
$q+m$, so all prescribed exits fit. A pair of new block inputs can
first use one exit and one staying input if the original block
was a singleton.
