# Intersection, Johnson and two-point core controls

[Running guide](RUNNING.md) · [Research map](../main.md)

The [common-intersection capacity](../research/lem-intersection-capacity.md#problem4-common-intersection-capacity)
control in check_doubleton_remainder.cpp exhausts all 74 labelled graphs through
four vertices and all 16,608 graph/map inputs. It checks 85,572 safe row families
with nonempty intersection, including 8,556 with full support, and retains
unsafe-row and omitted-defect negative controls. Before the first/last-layer
budget, all 1,440 admissible map/R2 combinations containing B preserve I;
72 violate the old budget. The old 1,368 budget-filtered controls and the
one-isolate empty-I boundary remain present.
The [prefix exit-capacity](../research/lem-prefix-capacity.md#problem4-prefix-exit-capacity) control in
commonhole_exit.cpp uses ordinary subset BFS on actual Cerny automata of orders
two through five. It checks 229,320 (S,d,E,word) inputs, enumerating every same-size
family E containing the actual R_d and words through length three. Of these,
183,456 use words of length two/three, 70,920 have positive prefix depth, and
5,814 attain the bound. Separate negative controls check the slow-row threshold
and charging aa as two original letters. The existing common-hole, doubleton,
and triangular-exchange local controls remain necessary application checks;
these runs add no core or named-domain coverage.

The [connectivity propagation](../research/lem-johnson-component.md#problem4-johnson-component-prefix)
checks extend check_triangle_one_deletion.cpp on all 66,281 binary automata of
orders two through four. All 124,494 connected positive-depth uncompressed
prefixes have connected next prefixes; 84,126 of these grow strictly. The same
automata supply 3,916,812 (automaton,S,C,word) inputs for the
[single-target rule](../research/lem-prefix-target.md#problem4-prefix-single-target), with C ranging
over every same-size row family containing R_(2|word|), for words of length one
or two. The 554,648 one-letter and 1,306,024 two-letter singleton intersections
all fix their actual anchors. Nonsynchronizing inputs are included because
these two prefix statements do not require synchronization. The existing
depth-zero propagation negative and a C3 example with only R1 in C check the
two depth requirements.
check_doubleton_remainder.cpp also checks the capacity-equality complement on
all 3,412 maps of orders two through five and 97,504 nonempty proper supports:
15,674 saturated cases, including 11,698 with nonzero defect. Wrong global
defect and strict-capacity negatives check the global defect and equality hypotheses.
check_doubleton_anchors.cpp retains its 972 prefix candidates and identifies
87 candidates that cannot supply B in R2 from R1 when X_a is absent in R2
and B absent in R1, even using the entire compatible letter pool. The existing
three cross-letter gf controls still verify the two-original-letter kernel conflict.
The [two-target fold](../research/lem-row-separation.md#problem4-row-fibre-separation) control extends
the same complete binary-automaton domain: 18,432 actual R2 folds, with 5,520
P2-independent protected unions (1,248 on prefixes of more than two rows).
All 2,376 comparisons with a letter fixing A also fix B. Actual four-state
counterexamples retain the depth-two and two-original-letter requirements.
The doubleton control separately compares the two row images under gf:
15,192 comparisons identify the protected rows, and the other 97,392 preserve
the two-row block itself, including all 95,664 comparisons without any witness
kernel conflict. The triangular ordinary-letter controls now also check the
forced row identification before the second kernel guard, both with and
without the rank restriction; the two independent guard negatives remain.

The [triangular mixed-return proof](../research/thm-triangle-capacity.md#problem4-triangle-exchange-one-deletion)
now uses the actual two-row R1 and an entrance letter. Its control enumerates
all 139,968 six-core inputs for one through three isolates and every permutation
of those isolates, retaining 2,196 ordinary-map/direction choices and constructing
all 46 entrance maps. Of 32,292 compatible joint prefix comparisons, 15,444 move
A0; all compress the protected maximum independent set M by fg, gf, or fgg,
in 14,040 / 468 / 936 cases. The ordinary maps have no defect or pair-layer
budget filter. The previous one-letter two-kernel-guard controls remain valid
but are no longer prerequisites for the upper proof. An actual prefix of sizes
2/3/4 protects all G nonedges for two letters and is first rejected by fgg;
another defect-two moving map preserves the full nonedge pair orbit with the
entrance but has no compatible two-row R1. These check the three-letter cost
and actual-first-layer hypotheses separately.

The generalized row-fibre argument requires only an independent subset of the
row union larger than either row. The complete binary-automaton fold control
also checks this rank condition: it finds the same 5,520 applicable cases as
the full-union condition through four states, with no extra proper-subset
folds in that small actual-automaton domain.

The [common-hole single-A proof](../research/thm-star-three-rows.md#problem4-common-hole-one-deletion-A)
now requires an actual third-layer supplier C_j t=B_x. In commonhole_exit.cpp,
the existing zero/one-isolate, all-hole, four/five-row, and two-initial-row map
domains retain the original-letter defect-two condition, but no first/last-layer
or P2 saturation filter is used in the new supplier check. Ordinary subset BFS
on 1,401,372 small alphabets compresses M in two letters in 1,115,822 cases,
three in 282,226 cases, and four in 3,324 cases. The paper proof works for
arbitrary isolates with explicit bounds of five and three original letters;
the observed finite four-letter maximum is not claimed as that general bound.
The old layer-budget and private-pair controls remain as separate historical
checks; neither is a dependency of this branch's new closing argument.

The [doubleton flower support proof](../research/thm-missing-edge.md#problem4-doubleton-eighth-entry)
replaces its five-pair shortest-path closing argument with a proper two-point
support. check_doubleton_flower.cpp constructs all 46 entrances for one through
three isolates and every isolate permutation. It rejects 92 wrong complement
images by ff and checks 438,750 ordinary comparisons without rank or kernel
filters. Of these, 70,200 preserve {b,r}; all other 368,550 merge an original
G nonedge under the three-original-letter word fgf. The old P1/P2 and five-pair
controls remain independent historical checks.

The common-hole two-letter barrier remains a scope control. Two explicit
seven-state maps produce an actual 2/3/4-row prefix while keeping a 17-pair
family containing every G nonedge forward closed under all words. The private
pairs pj and pr never merge, so this nonsynchronizing model is not a prescribed-P7
automaton. Its four immediate kernel pairs also violate the old layer budget.
The new closing argument uses the finite geodesics of actual G edges.

The [private-leaf anchor corollary](../research/lem-leaf-anchor.md#problem4-private-leaf-anchor-closure)
applies the existing pair-geodesic rule to all three private edges. In CHT3,
the actual initial row Ci forces every private leaf other than wi to map into
the leaves/isolates; pi is already immediate and needs no leaf condition.
All private distances are at most three, contradicting the distance-h private
edge in a maximum-set exit. This removes the Af-to-Bi supplier, four-edge P2
saturation, the prohibition on kernels incident to ur, and the two-pair distance
classification from the main proof. The original k=3, h>=7 scope is retained.

commonhole_exit.cpp checks all 490 local maps over zero/one isolates with the
derived M-image forms, one-letter G-nonedge protection, F-row safety and actual
prefix identities. All 162 G-valued successors of the other private edges stay
private. No rank, layer-budget or pair-distance filter is used. The control
retains 40 old triangle-swap cases and 260 maps with kernels incident to ur;
the old four-edge/two-pair controls remain separate historical domains.

The [pair-geodesic rule](../research/lem-pair-geodesic.md#problem4-pair-geodesic-closure) itself now
only requires closure for successors inside P_(h-1). Distance-h boundary
escapes cannot be a shortest-path descent. This absorbs the separate two-pair
argument for CHT2; the former G-closed condition remains a sufficient special
case. The same 2,168 actual Cerny horizon/family cases for orders two through
five admit 68 strict-interior-closed families, including all 55 former positive
cases and 13 additional cases. Every observed distance meets the family-size
bound. C3 retains both a genuine missing-fast-pair negative and a boundary-only
escape positive. The D-family center-entry case retains its necessary global
budget but directly invokes the existing joint-word first/last-layer count.

The shared [protected-reset support rule](../research/lem-reset-support.md#problem4-reset-support-propagation)
records the literal two-letter gf and three-letter fgf costs used by both
doubleton branches. The [U-entry proof](../research/lem-double-entry.md#problem4-doubleton-double-entry)
first completes the original four safe rows to the four/five-row family using
the unique maximum set. In the five-row family, four petals force defect at
least three. In the four-row family, the actual reset excludes B from R2 and closes {b,r}; gg
rejects the last possible exit into an isolate hole. The whole-core upper
proof therefore no longer uses the joint first/last-layer budget. Its numerical
bound remains an auxiliary statement with the original hypotheses.

check_doubleton_anchors.cpp also revisits the same 35,294,830 literal maps
without pre-excluding U entries. One-letter G-nonedge protection, source-row
safety and defect at most two leave 7,470 maps, including 324 U entries (none
in the five-row family). The 972 strict
prefix candidates yield 1,512 U-entry witnesses; 1,368 fail ff. Of the remaining
41,836 cross-letter comparisons, 12,328 preserve {b,r}; fgf, gf and gg merge an
original G nonedge in 12,956, 16,432 and 120 cases. No layer-budget filter is
used. Three explicit row-safe maps also generate an actual 2/3/4-row prefix
but merge the protected zb under gg, checking the final hole-exit case.

The strengthened [doubleton anchor proof](../research/lem-double-anchors.md#problem4-doubleton-actual-anchors)
also runs the same complete 35,294,830-map domain with only Jf contained in M,
allowing simultaneous entries into a and b. Its 9,708 local maps include 1,120
double entries, of which 480 have defect two. The same 972 nested prefix
candidates supply 1,200 double-entry witness selections, including 180 of
defect two. Every applicable double entry supplies both actual anchors and
the two-target fold. Of 316,488 gf comparisons, 39,688 identify the protected
rows; the other 276,800 preserve their two-row block. No single-entry, defect,
or first/last-layer budget filter is applied in this relaxed control. An
explicit seven-state defect-two double entry and a second letter pass the
one-step prefix conditions, but gf merges the G nonedge zb. This retains the
two-original-letter protection requirement and checks that the relaxed domain
has genuine new cases. The historical single-entry and matched-kernel controls
remain separate; the matched-kernel fixed-point argument is no longer a
dependency of the whole-core upper proof. These are finite local application
controls, not realizations of prescribed short-pair layers or added coverage.

The historical `upper` task remains available for independent computational
checks; its action/distance enumerations are no longer prerequisites for the
codimension-three upper proof.
