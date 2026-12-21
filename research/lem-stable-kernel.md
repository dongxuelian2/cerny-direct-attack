---
id: L-STABLE-KERNEL
status: proved
statement: "Under the periodic-isolate hypotheses the eventual collision graph H_f lies in P_{m−1}, with n−|C(f)|=τ(H_f)≤τ(P_{m−1}) for the periodic set C(f)."
requires: [L-PERIODIC-ISOLATES]
---

# Stable kernels in the core and nonperiodic states

[Route](main-entrances.md) · Uses [L-PERIODIC-ISOLATES](lem-periodic-isolates.md)

<a id="problem4-stable-kernel-core"></a>

**Necessary conditions stated analytically for general parameters.** We continue to assume (PI1). Each letter f contains at most m−1 non-periodic points; therefore, f^(m−1) has reached a stable rank: all points are now mapped onto cycles, and reading f again will not result in any new mergers. Let H_f represent the short-pair graph that can ultimately be merged by some power of f.
Therefore, each non-trivial connected component of H_f forms a clique that is also a complete kernel component, and moreover

$$
 H_f\subseteq P_{m-1},\qquad
 \boxed{n-|C(f)|=\tau(H_f)\le\tau(P_{m-1}).}\tag{PI5}
$$

In the first equation, all final mergers occur within step m−1. Each stable kernel block contains exactly one periodic point, and a block of size b contributes b−1 non-periodic points, which also require exactly b−1 points to cover its cycle edges.
Different blocks do not intersect with each other, hence their addition results in the equality holds. This bound is used in conjunction with the existing m−1 bound.
In the cores 10 and 12, the minimum vertex cover number in both cases is {0,3}, which means that each letter has at most two aperiodic points, and the stable rank is at least n−2. For the core 106, however, the corresponding number of boundaries remains three.

The stable kernel condition can also be precisely verified in the context of anonymous output. More generally, given a fixed graph G and its non-isolated support K, if all the final merge pairs resulting from some finite transformation f belong to G, then for any output permutation π that fixes K point by point, the stable kernel of fπ is identical to that of f; the same holds in the reverse direction. Therefore, the property that “all stable kernels belong to G ” is an invariant of the entire class of anonymous output rearrangements.

Proof: Every aperiodic point x will eventually merge with its unique periodically periodic point with the same phase, so both of them belong to K.
Choose a sufficiently large common multiple N for the cycle lengths, such that ρ=f^N represents an idempotent transformation when projected onto C(f).
It fixes C(f) point by point, maps K into K, and remains identity outside of K. As a result, ρ and π are exchanged.
Since ρ is a power of f, its exchange with f implies its exchange with g=fπ as well.
Given (PI3), C(g)=C(f), and for sufficiently large values of h, g^h(x)∈C(f), then

$$
 g^h(x)=\rho g^h(x)=g^h\rho(x).
$$

Since g acts as a permutation on C(f), the stable kernel of g is exactly equal to ker ρ, which is also the stable kernel of f.
The reverse invariance is established using π⁻¹. This proof does not claim that the security properties of general short mixed words or letter powers are preserved under anonymous rearrangements.

In the implementation, `--stable-kernel` automatically enforces the periodicity core constraint, and changes the upper bound on the size of the original non-periodic set to min(3,τ(P3)). For complete anonymous mappings, the kernel of f^k ( k≥n ) is calculated by repeated squaring, followed by pairwise checks of the inclusion relationship; anonymous mappings are not considered as representatives of general short words.

In the complete three-layer comparison of core 12, the initial filtering process retains 8 flags, 48 distance vectors, and 964 projections; the stable-core filtering still retains the first two items, but the number of projections is reduced to 745. Both initial screenings result in 73 selections and 13 canonical representatives, taking 149.764 and 97.602 seconds respectively. These times refer only to a single complete execution and cannot be used to claim an overall performance improvement. For the last initial prefix (64,128,256) of core 106, using the stable-core filtering method retains 1 flags, 6 distance vectors, and 84 projections, with the entire three-layer process taking 68.070 seconds. Core 12 was already excluded by the weaker relaxed domain; its stable-core version, after undergoing eleven layers of reinforcement, also resulted in a complete reset, with the details listed in [complete coverage](thm-thirteen-strip.md#problem4-q13-exact-eleven) for cross-referencing purposes only.
