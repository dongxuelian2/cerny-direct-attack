---
id: T-OPTIMAL-SPINE
status: proved
statement: "For r≥2, n≥r+2 every optimal contiguous-anchor quotient path realizes an actual dyadic genealogy spine and contains no ineffective fold."
requires: [L-LATEST-SCHEDULE, T-ANCHOR-DISTANCE]
---

# A forced actual genealogy spine, and no wasted b in any optimum

[Route](main-anchors.md) · Uses [L-LATEST-SCHEDULE](lem-latest-schedule.md), [T-ANCHOR-DISTANCE](thm-anchor-distance.md)

<a id="anchors-genealogy-normal-form--a-forced-actual-genealogy-spine-and-no-wasted-b-in-any-optimum"></a>

In fact the dyadic indices form an actual parent-child spine, not just
an arithmetic one. Here is the counting equality argument needed for that
stronger conclusion. Label all relaxed release entries by the particle
they release: root is entry1, the n-1 child of split i is entry2i, and its
0 child is entry2i+1. These entries have strictly increasing relaxed times.
If an event k attains s_k=q_k, then by that time no release entry with
index>k can have supplied a consumed particle. The first k split events
have consumed k distinct entries, so they must have consumed exactly
entries1,...,k. Entry k cannot have been consumed before event k, since
its actual availability is at least q_k=s_k and earlier event clocks
are smaller. Hence event k consumes **entry k itself**, exactly on time.

For k=2^d, 1<=d<=L, optimality forces

    s_k=d*r=s_(k/2)+r=q_k.

Thus split k is the n-1 child of split k/2, with the r waiting bound
tight. In the forward particle process, a particle traveling from its
merge creation at0 to its next merge at n-1 in exactly r clock letters
must use only a letters: it has to traverse the r directed steps of the
contracted window cycle, and an ineffective b either leaves it fixed or
returns it from n-1 to0, neither helping that shortest journey. Therefore
every clock letter in the reverse intervals [s_(2^(d-1)),s_(2^d)] is a.
These intervals cover [0,s_p].

Every gap in the rigid tail [s_p,s_K] has exactly two clock letters.
Two effective forward merges can be separated by exactly two letters only
when both are a: starting from bits10, b followed by a leaves the first
bit0; a followed by ineffective b yields either00 or10; two ineffective
b leave10. None permits the next merge. Only aa can.

Since s_1=0 and s_K=T, there are no additional letters before/after these
covered intervals. Consequently **every shortest quotient path has
exactly n-1 b letters, all effective, and every other letter is a**.
The b-free clock equals the rotation clock on every optimum. For L=0
(r=2) the entire event interval is already the rigid two-step tail.

This is a paper theorem, not presently a Lean claim. It addresses paths
with arbitrary representative changes and does not assume the explicit
upper construction. The equality counting argument is stronger than just
the numerical recurrence and is essential for the actual spine claim.

<a id="anchors-genealogy-normal-form--forced-literal-prefix-and-small-r-uniqueness"></a>
## Forced literal prefix and small-r uniqueness

In forward order the rigid tail supplies the first K-p+1 effective merges,
all separated by exactly aa. Every optimal letter word therefore starts

    (baa)^(n-1-p) b,    p=2^floor(log2(r-1)).

Its remaining suffix has exactly p-1 b letters and Lr a letters, independent
of n. This is a literal word restriction on **every** optimum, stronger
than merely the existence of a padded witness. It does not assert that
the state reached after any selected prefix cycles is necessarily full,
or that the complete optimal language is capacity-independent.

For r=2,3,4 there are no unforced event indices, hence the optimal **letter
word** is unique (representatives/state paths can still vary):

    r=2: (baa)^(n-2) b,            n>=4;
    r=3: (baa)^(n-3) b a^3 b,     n>=5;
    r=4: (baa)^(n-3) b a^4 b,     n>=6.

These words agree with the uniform witnesses and have the main theorem's
lengths. For larger r there may be multiple optimal clock vectors; the
greatest one remains canonical. Capacity-independence of the full optimal
word language is **false**, first at r5: [Distance stabilization does not stabilize the optimal word language](fail-language-padding.md#anchors-optimal-language-boundary)
proves a strict enlargement at capacity3. It cannot be inferred from
equality of distances.

This explains the dyadic regimes structurally: optimality saturates a
doubling-information spine and then a dense event tail. The hidden-capacity
proof is still essential; the relaxed greatest schedule does not alone
justify a realizable path. Priority for this isolated scheduling system
remains OPEN relative to postal/lopsided-tree scheduling literature.
