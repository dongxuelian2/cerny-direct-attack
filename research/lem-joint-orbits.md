---
id: L-JOINT-ORBITS
status: proved
statement: "For fixed normalized H,mark and B, two second fibres are equivalent under the stabilizer iff their counts in each of the four outside-mark H/B membership atoms agree."
requires: [L-SECOND-FIBRE, L-SIX-SLICES]
---

# Joint entrance-fiber orbit admission at (13,9,1)

[Route](main-entrances.md) · Uses [L-SECOND-FIBRE](lem-second-fibre.md), [L-SIX-SLICES](lem-six-slices.md)

**Scope.** This local argument records an intermediate restriction. The full $(13,9,1)$ calculation is in [the entrance audit](thm-eleven-audit.md). For all codimension-four parameters see [the final bound](thm-four-exact.md).

<a id="problem4-joint-fiber-orbits"></a>
<a id="problem4-joint-fiber-orbits--joint-entrance-fiber-orbit-admission-at-1391"></a>

9 October 2026. Necessary case inventory only. No upper certificate or
new exact value is asserted, and this note is outside the paper release.

For a putative twelve-step witness, use the normalized three-point
cover H={0,1,2} of P5 and protected point a=3. The first entrance B is
one of the six representatives in [Six normalized entrance-fiber cases at (13,9,1)](lem-six-slices.md#problem4-six-entrance-fiber-slices).
The second entrance C is outside a, neither contains nor is contained
in B, and satisfies |B union C|<=5. If |B|=1 then |C|<=3;
otherwise |C|<=4.

An additional direct consequence is

  |C minus H|<=1.

Indeed C is a clique in P2 (in P1 when |B|=1), and H covers P5. Two
points of C outside H would give an uncovered edge. This uses cover
size, not an unproved cardinality bound on P2.

<a id="problem4-joint-fiber-orbits--group-action-and-complete-inventory"></a>
## Group action and complete inventory

Once H,a,B are fixed, the remaining permitted relabelings act as the
full symmetric group independently on the four cells

  H intersect B, H minus B, (Q minus (H union {a})) intersect B,
  Q minus (H union {a} union B).

Thus the orbit of C is determined exactly by its four membership
counts. Equal counts permit a permutation taking one C to the other
inside each cell, and any permitted permutation preserves the counts.
The canonical representative takes the first required points of each
ordered cell. No restriction is placed on S beyond relabeling it along
with the automaton and the two fibers.

| Canonical B | Joint orbits | Labelled C for this fixed B |
|---|---:|---:|
| {4} | 6 | 63 |
| {0} | 5 | 39 |
| {0,4} | 12 | 73 |
| {0,1} | 6 | 57 |
| {0,1,4} | 11 | 71 |
| {0,1,2} | 3 | 63 |

There are 43 admitted joint orbits; 20 have intersecting B,C. Reinstating
all 70 first-fiber sets gives 4,806 labelled ordered pairs (B,C).
At this geometric-admission stage every orbit is retained. The bound
|B union C|<=5 and nonnesting also
permit a nine-element S containing a and meeting B,C once: choose one
point from each nonempty difference, and six points outside their union
and a. There are at least seven such outside points. Consequently this
inventory has not silently omitted a case by fixing S in advance.

enumerate_joint_fiber_orbits.py enumerates C for each representative B.
check_joint_fiber_orbits.py independently enumerates all labelled B,C
pairs and checks orbit sizes against the products of binomial cell
counts. This audit supports the group argument, not absence of an
automaton in any admitted orbit.

<a id="problem4-joint-fiber-orbits--adversarial-overlap-control"></a>
## Adversarial overlap control

Take six states, a=0, B={1,2}, C={2,3}, with rows

  [1,0,0,4,5,3], [0,3,1,2,4,3].

The actual image of the first letter is S={0,1,3,4,5}. The automaton is
binary, strongly connected and synchronizing. The preimages of a are
B and {a}; the preimages of B are {a} and C; both fibers meet S once.
Yet B and C overlap. Ordinary BFS verifies these requirements and
ac(S,{a})=1. This is not an equality example. It refutes only the
attempt to exclude overlaps from these entrance identities and
structural requirements alone. The full equality hypothesis must not
be dropped in any further proposed exclusion.

## Verification sources

- [enumerate_joint_fiber_orbits.py](../scripts/problem4/enumerate_joint_fiber_orbits.py)
- [check_joint_fiber_orbits.py](../scripts/problem4/check_joint_fiber_orbits.py)
