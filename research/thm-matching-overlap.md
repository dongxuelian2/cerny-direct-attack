---
id: T-MATCHING-OVERLAP
status: proved
statement: "For m≥4 in a strongly connected synchronizing DFA, if m disjoint pairs are absent through depth m and c(S)≥2m+2, at least two appear by depth 2m. If ≥m−1 of the m pairs lie in P_h, h≥1, then c(S)≤2m+h."
requires: [L-MATCHING-GAIN]
---

# A second matched pair must appear

[Route](main-arrivals.md) · Uses [L-MATCHING-GAIN](lem-matching-gain.md)

<a id="problem4-matching-overlap"></a>

**Theorem.** Let $m\ge4$ in a strongly connected synchronizing
automaton. Suppose $m$ disjoint pairs $\mathcal M$ have yet to
co-occur at time $m$. If $c(S)\ge2m+2$, **at least two** of those
pairs have appeared by time $2m$. In particular for every $h\ge1$
$$
        |\mathcal M\cap P_h|\ge m-1
                 \quad\Longrightarrow\quad c(S)\le2m+h.          \tag{MA3}
$$
With $h=m-1$ this gives $3m-1$. Thus if $c(S)\ge3m$, for
**every** matching of size $m-1$ in $P_{m-1}$ all pairs of
unmatched vertices have already co-occurred by time $m$. Indeed
any missing pair would complete the matching to $\mathcal M$.
The proof uses actual images of two starting sets of different sizes.

Assume $c(S)\ge 2m+2$ and suppose to the contrary that at most
one pair $e$ appears by $2m$.
By (MA1) it appears at $m+1$, and there exists a compatible
$(s+1)$-set $T$ at that depth. Put $k=m-1$. Write $\mathcal L$
for the remaining $k$ pairs. A transversal for either matching
includes every singleton block. An $\mathcal L$-transversal thus
contains both points of $e$. We have
$$
                   c(T)\ge 2m+2-(m+1)=k+2
$$
by pair compatibility. For every $|w|\le k$, $Tw$ is an
$\mathcal L$-transversal, since all its pairs co-occur by
$m+1+k=2m$. The affine dimension of the family of compatible
$(s+1)$-sets through depth $m+1$ is therefore zero. Indeed
propagate this whole family through $k$ steps, retaining the
earlier rows. Each step must increase the dimension by at least
one, as a plateau would put a reset image in the transversal
equations. The final dimension is at most $k$. Thus $T$ is
unique. In particular $F_e$ is empty by (MA1).

**The common restriction on the letters.** The ordinary $S$ rows
through depths $0,\ldots,m$ have affine dimensions $0,\ldots,m$
in the binary choices for $\mathcal M$. The
[common transversal lemma](lem-common-blocks.md#problem4-transversal-common-blocks)
applies. A letter preserving every transversal permutes the
blocks as whole blocks (look at the output block of each choice).
Every other letter has the same proper domain of preserved
transversals, given by one fixed bit, or by equality up to
complement of two bits. Call these letters splitting letters.
There is at least one. For each such letter some actual input
through depth $m$ fails its restriction by full affine dimension.
Its output has a duplicate in block $e$, since there is no
collision and all other pairs remain absent.

Every letter mapping $e$ into a single block maps it bijectively
onto $e$, because $Tf$ is an $\mathcal L$-transversal. No other
input can then map to $e$. Every state occurs in some $Tw$ by
$|w|\le k$, by a shortest path from $T$, and a collision with an
$e$ input at the next step contradicts $c(T)\ge k+2$.
Consequently every splitting letter splits $e$ itself.

The fixed-bit case is impossible. In that case the only split
block is $e$. For a splitting letter one of its inputs enters
$e$ and the other enters a block $D$ distinct from $e$. A whole
block supplies the other input to $e$ on a transversal, since
the disallowed choice duplicates $e$. Every state of that whole
block must go to the same endpoint of $e$, by the collision
argument with $Tw$ just given. All other blocks fill the
remaining slots by the preserved transversal condition.
Thus every $\mathcal L$-transversal maps to another one. This
holds also for letters preserving all $\mathcal M$-transversals,
and contradicts synchronization.

In the two-bit case the other split block is a common pair $B$.
All choices through depth $m-1$ respect the two-bit equation,
and both of its solutions occur: the affine dimension is $m-1$
and dropping this binary freedom would cost another dimension.
At depth $m$ a third joint choice occurs. It is the only new one,
because the two violating choices duplicate different blocks,
and only $e$ can be duplicated. Name the endpoints of $e$ by
$0,1$ and those of $B$ by $c_k,d_k$ so the observed choices are
$$
        (0,d_k),\quad (1,c_k),\quad (0,c_k),
$$
with the last one new. For every splitting letter $f$, the inputs
$0,c_k$ map to the two distinct endpoints of $e$, and $1,d_k$
map into a common other block $D_f$. All remaining input blocks
map as whole blocks bijectively onto the remaining output blocks
at the level of blocks. The two outputs in $D_f$ are distinct
by the collision argument using $Tw$. Hence $D_f$ is a pair.
On the first two joint choices the output bit in $e$ is a
permutation $\theta_f$ of the input bit. This description by a
permutation holds for every letter on the ordinary trajectory
up to and including output depth $m$.

**Distances from the larger set.** The point $d_k$ is absent
from every $Tw$ with $|w|\le k-1$, since the next splitting
letter would duplicate $D_f$. Its distance from $T$ is therefore
exactly $k$. There are just $k$ points outside $T$. Label them
$d_1,\ldots,d_k$ by their successive distances and write $c_i$
for the partner of $d_i$. This agrees with the notation for $B$.
For each $i$ take a suffix $v_i$ of length $k-i$ on a shortest
path from $d_i$ to $d_k$. Then
$$
                          v_i^{-1}(d_k)=\{d_i\}.                  \tag{MA4}
$$
Indeed a path of that length ending at $d_k$ stays outside $T$
at every step. Each letter is injective on the outside inputs
that stay outside: they start in different blocks and enter
different blocks by the preceding description. This proves (MA4).

For each ordinary row reached by depth $i$, appending $v_i$
ends by depth $k=m-1$, where the first two joint choices apply.
By (MA4) and the permutation action on the bit in $e$, there is
a bit $\sigma_i$ such that
$$
               d_i\text{ is present}\quad\Longleftrightarrow\quad
                      \text{the bit in }e\text{ is }\sigma_i
                \qquad\text{through depth }i.                    \tag{MA5}
$$
In particular $\sigma_k=0$. The rows through depth one consist
of the two complementary choices given by these rules, since
their affine dimension is one. Call them the two reference rows.
Through depth $m$, presence of $d_i$ still **implies** bit
$\sigma_i$. To see this, use the construction of
$T$ in (MA1). In that construction each other block has a
unique endpoint compatible with both endpoints of $e$ at depth
$m$, because $F_e$ is empty. That endpoint belongs to $T$, so
it is $c_i$. The reference rows already pair $d_i$ with bit
$\sigma_i$, leaving its other cross pair absent.

At depth $i+1$ some row has bit $\sigma_i$ but omits $d_i$.
Otherwise the $k-i+1$ independent equations (MA5) for indices
$i,\ldots,k$ would still hold through that depth, leaving affine
dimension at most $i$. Thus $c_i$ occurs with both bits by
depth $i+1$. For $i=1$ the new row is exactly the reference row
of bit $\sigma_1$ with just $d_1$ changed to $c_1$.

**A forced shift and the contradiction.** Choose a letter $f$
sending some member of $T$ to $d_1$, which exists by distance
one. Such a supplier cannot be any original singleton or a
$c_i$ with $i<k$, since these occur with both bits by depth $k$
and the next bit is permuted. It follows that either $f$ preserves
the blocks and sends $c_k$ to $d_1$, or $f$ splits $e,B$ with
$D_f$ the first pair and sends $1$ to $d_1$. In both cases
$d_k$ goes to $c_1$: in the preserving case use the reference
row containing $d_k$ and the opposite output bit, and in the
splitting case use distinctness.

For $j=2,\ldots,k$, the only possible suppliers of $d_j$ are
outside $T$, by distance. Such a supplier exists by applying
$f$ to the two reference rows and using (MA5) at depth two.
The available $d_i$ have $i<k$, and $i\ge j-1$ by distance.
Thus, starting with $j=k$ and going downwards, the action is
forced:
$$
                  d_i f=d_{i+1},\quad c_i f=c_{i+1}
                           \qquad(1\le i<k).
$$
The second identity uses the whole-block action and distance.
The two reference rows are permuted by $f$, as follows from
these arrows and the choice at the first pair. In detail,
$\sigma_{i+1}=\theta_f(\sigma_i)$ and
$\sigma_1=\theta_f(1)$, since $d_1$ comes from the reference
row of bit one. Consequently $\theta_f^k$ exchanges zero and
one, and $k$ is odd.

Start with the depth-two row differing in just the first pair.
Applying $f^{j-1}$ gives, by depth $j+1$, the reference row of
bit $\sigma_j$ with just $d_j$ changed to $c_j$, for every
$1\le j\le k$. Until the last such row the changed pair has
index less than $k$, so the action on $e,B$ is unchanged.
At $j=k$ this is the violating choice $(0,c_k)$.
Apply $f$ once more. If $f$ preserves blocks, the output has
bit one and $d_1$, since $\theta_f$ exchanges the bits. Thus
$d_1$ has now occurred with both bits by depth $m+1$.
If $f$ splits, the output contains both points of $e$ and also
$d_2$, because $\sigma_1=0$ and $k\ge3$. In either case there
is an index $l$ with $d_l$ compatible with both points of $e$
by depth $m+1$.

Finally $d_l$ already occurs together with every $c_j$ for
$j\ne l$ by depth $m$. For opposite bits use the reference row
of bit $\sigma_l$, and for equal bits use the row with just
$d_j$ changed to $c_j$ constructed above. The singletons occur
throughout those depths. Hence replacing $c_l$ by $d_l$ in $T$
gives a second compatible $(s+1)$-set by depth $m+1$, the
required contradiction. This proves the theorem. For (MA3)
observe that all pairs in $P_h$ must remain absent through
$2m$ if $c(S)>2m+h$.
