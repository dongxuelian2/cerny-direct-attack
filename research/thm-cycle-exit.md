---
id: T-CYCLE-EXIT
status: proved
statement: "In a synchronizing DFA with P_h=C_{2k+1} plus isolates, k≥2, all (n−k−1)-sets satisfy c(S)≤h+k+3."
requires: [L-CYCLE-PRESERVATION]
---

# Consequences for a short-pair graph that is an odd cycle

[Route](main-odd-cycles.md) · Uses [L-CYCLE-PRESERVATION](lem-cycle-preservation.md)

<a id="problem4-odd-cycle-sharp-compression"></a>

Let k≥2, m=k+1, and suppose a synchronizing automaton has
P_h=C_(2k+1) plus isolated vertices J. Every (n−m)-subset S satisfies

$$
 \boxed{c(S)\le h+k+3=h+m+2.}\tag{OC1}
$$

If c(S)>h+k+3, all images through depth k+3 are uncompressed and
P_h-independent, so belong to F. Before compression the image families
R_i grow strictly: a plateau would be an invariant family of sets of size
at least two, impossible in a synchronizing automaton. Thus R_(k+2) has at
least k+3 distinct members. Every letter maps them back into F, so the sharp
threshold makes every letter a permutation, again impossible. If S is not
initially independent, compression already takes at most h. This proves
(OC1) without strong connectivity or initial-image reachability assumptions.

If a nonempty protected A⊆S meets the cycle, the stronger local bound is

$$
 \boxed{\operatorname{ac}(S,A)\le h+k=h+m-1.}\tag{OC2}
$$

Indeed, if ac>h+k, all images through depth k are independent and contain
any fixed a∈A∩C. Only k members of F contain a, whereas R_k has at least
k+1 members. This is a contradiction. Thus in a longer safe instance the
protected set must lie entirely among the isolated vertices.

If J is nonempty, the automaton is strongly connected, and every letter
has rank at least n−1, there is a further improvement:

$$
 \boxed{c(S)\le h+k+2=h+m+1.}\tag{OC3}
$$

Otherwise all images through depth k+2 belong to F, while R_(k+1) contains
at least k+2 distinct members. Each permutation letter must preserve J by
the preceding observation. Every singular letter has defect one; the sharp
threshold forces exactly k+2 preserved members, and (OC-E) again forces
J-invariance. The nonempty proper set J would then be invariant under all
letters, contradicting strong connectivity. This proves (OC3). The rank
hypothesis is part of this statement; (OC-E) and the defect-two example
explain why this proof does not cover larger letter defects.

For m≥5, (OC1) improves the earlier odd-cycle bound h+2m−2 by m−4.
In particular, for m=5 and target ac≥15 it excludes P_7=C9 (plus isolated
vertices), and also excludes that shape at earlier layers. It does not
exclude other graphs with cover number five or prove F=14 at q=15.
The general cover-number bound below remains valid; its non-cycle
rank-(2m−2) case is not removed by this improvement.

**Independent controls.** `check_odd_cycle_span.py` rebuilds the cycle families
for C3 through C17, verifies their rational row ranks, checks all 120469
omitted-vertex sets of sizes 1,…,k+1, and verifies 480 adjacent-unit equality
examples with zero, one, or three isolates. It also enumerates all 50064
transformations in the four domains C3, C3+1, C5, C5+1; the maxima for singular
maps are respectively 3,3,4,4. The native unrestricted-map control independently
checks all 46656 maps on C5+1 and all 16777216 maps on C7+1, including arbitrary
kernels and arbitrary images of the isolate. The singular maxima are 4 and 5;
there are respectively 45936 and 16736896 singular maps. The equality cases also satisfy
the kernel and crossing assertions (OC-E). Among maps with cycle-edge kernels
and preservation count k+2, the stable-kernel-compatible crossing counts are
60 at C5 with defect two, and 308/672 at C7 with defect two/three. These are
complete finite counts, not a classification for arbitrary k. The explicit
defect-two family is independently checked for C5 through C17 with one and
three isolates, giving 14 positive controls of its preservation count, rank,
stable kernel, and periodic crossing. No maps are omitted
by a rank or kernel prefilter. Worker domains are disjoint first-output residue
classes. These finite controls support the implementation; the uniform bounds
and sharpness follow from the proofs above, not from extrapolation.

```sh
python3 run.py script scripts/problem4/check_odd_cycle_span.py
python3 run.py script scripts/problem4/audit_cycle_seven_six_images.cpp --all-maps 4
```

## Verification sources

- [check_odd_cycle_span.py](../scripts/problem4/check_odd_cycle_span.py)
- [audit_cycle_seven_six_images.cpp](../scripts/problem4/audit_cycle_seven_six_images.cpp)
