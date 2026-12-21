---
id: T-LINEAR-LAYOUT
status: proved
statement: "For any layout in C_n observing a full interior interval I, B_A(n)≥n−1+|I|. Hiding precisely {1,…,k−1,n−1}, 2≤k≤n−1, gives B_A(n)=2n−k−2."
requires: [L-HIDDEN-ORBITS]
---

# Placement can change the asymptotic order at the same anchor count

[Route](main-anchors.md) · Uses [L-HIDDEN-ORBITS](lem-hidden-orbits.md)

<a id="anchors-layout-and-information-theorems--placement-can-change-the-asymptotic-order-at-the-same-anchor-count"></a>

<a id="anchors-layout-and-information-theorems--a-linear-exact-family-and-an-observed-run-lower-bound"></a>
### A linear exact family and an observed-run lower bound

For any anchor layout containing an observed interior interval
I={u,u+1,...,v} subset {1,...,n-2},

    B_A(n) >= n-1+|I|.

Proof: truncate a synchronizing quotient path immediately after its last
effective b. Its goal is the singleton at0. The occupied count in I is
determined by the feature, is unchanged by every b, and decreases by at
most one per a (only site v can exit I). It starts at |I| and ends at0,
so at least |I| rotations are necessary in addition to n-1 effective b.
Truncating cannot increase length; hence the bound applies to all paths.

For 2<=k<=n-1, hide precisely

    H={1,...,k-1,n-1},    A={0,k,...,n-2}.

Then **PROVED**:

    B_A(n)=2n-k-2 = n+|A|-2.

The observed interval I={k,...,n-2} has size n-k-1 (possibly zero), giving
the lower bound. A matching quotient word is

    b^(k-1) (ab)^(n-k-1) b.

After the first k-1 effective b edges, anchors are unchanged and hidden
occupancy is1. Witness each edge by including n-1 among the required
hidden occupants; anchor0 stays occupied. For each following a, choose
the unique hidden particle at n-1. Anchor0 remains occupied, the current
observed suffix in I shifts right, loses its last particle into n-1, and
the0 particle enters hidden site1. Thus hidden occupancy becomes2 and
the I-count decreases by one. For the next effective b choose hidden
sites {1,n-1}; it returns hidden occupancy to1 and leaves anchors fixed.
After n-k-1 such pairs no I particle remains. The final effective b,
witnessed by the unique hidden occupant at n-1 and marked0, leaves the
singleton at0. All witnesses exist because k>=2. For k=n-1 this agrees
with the existing one-anchor-at0 formula; k=1 is deliberately excluded.

For every fixed k>=2, these n-k-anchor layouts therefore have order n.
Together with the contiguous hidden block and periodic hidden progression
below, the **same anchor count** realizes orders n, n log n, and n^2.
