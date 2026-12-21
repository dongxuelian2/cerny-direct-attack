---
id: Q-TRUNCATED-GROWTH
status: conjectured
statement: "In the arbitrary remaining-core model with M/gcd(M,L)≥3, each core U of size 1 to M−2 should have a core preimage V with |U|<|V|<M at cost ≤(M+1)(|V|−|U|)."
requires: [L-ROOT-GROWTH]
---

# Truncated growth needs a local obstruction to stagnation

[Route](main-roots.md) · Uses [L-ROOT-GROWTH](lem-root-growth.md)

**Scope.** This proposed local growth estimate is separate from the established [higher-order square bound](thm-high-order-core.md).

<a id="direct-attack-moving-root-truncated-budget--the-sufficient-local-conjecture-must-prevent-overshooting"></a>
## The sufficient local conjecture must prevent overshooting

For every U in C with 1<=|U|<=M-2 ask for an original word w with

    V=U w^-1 subset C,  |U|<|V|<=M-1,
    |w|<=(M+1)(|V|-|U|).                         (TB)

The general noncoset branch already gives this by a^2 b^j, growthONE.
The new cheap branch above handles further mixed cases. Whole-coset
patterns not covered by these remain OPEN at arbitrary M.

Assuming (TB), the square for this class follows from ONE compatible
chain. Seed {r}a^-1={0,L}, cost1. Force first a^2 b^L, costM-d+2,
growthONE because 2L is outside {0,L}. Apply (TB) until sizeM-1;
the remaining NET growth is M-4 and its cost <=(M+1)(M-4).
If the resulting suffix s has preimage C\{q}, choose
p with a(p)=2L and j=p-L mod M. The paid preparation
v=a b^j a b^d a has Qv=C\{L}, cost<=M+d+2.
With k=q-L mod M, the SAME original word v b^k s resets Q, at cost

    (M+d+2)+(M-1)+1+(M-d+2)+(M-4)(M+1)=M^2.

The untruncated variant allowing V=C is insufficient for this argument:
if the chain first reaches sizeM, no alignment is needed but its extra
one-point growth budget exceeds the omitted alignment by TWO. The
corresponding estimate is M^2+2. This is a gap in that proposed
implication, not a counterexample to either local conjecture or Cerny.
Earlier proved coset-map branches grow TWO with at least THREE absent
points, so they satisfy truncation and their square proofs are intact.

<a id="direct-attack-moving-root-truncated-budget--exact-obstruction-to-a-one-step-n-bound-with-root-excluded"></a>
## Exact obstruction to a ONE-step n-bound with root excluded

At M9,d6,L3,g3 use the literal mixed rows

    a=[9,8,2,9,4,5,6,7,1,0],
    b=[1,2,3,4,5,6,7,8,0,9],
    U={1,2,4,5,7,8}, mask438.

Minimum original costs to a core-staying inverse preimage of size7,8,9
are respectively11,11,15. Thus its minimum positive core extension is
11>n10: a universal ONE-step n-bound with this endpoint restriction is
**REFUTED**. The size8 witness

    a b a b^3 a b a b^2

has cost11, growthTWO, final core mask447, and satisfies (TB).
An unrestricted inverse extension has exact minimum9 and includes r
(mask877). Root membership is therefore a material condition. These
are independent Bellman certificates on ALL1024 subset vertices for
four goal sets, not a search cutoff or a Cerny counterexample.

<a id="direct-attack-moving-root-truncated-budget--verification-and-literature-boundary"></a>
## Verification and literature boundary

The separate checker covers ALL11568 remaining-core permutations and
noncoprime t>=3 parameter pairs at M6..9, ALL63456 proper whole-coset
patterns, and a literal compatible square reset for every input. It
checks67824 compatible factors, the forced first saving and preparation.
Its retained BFS witnesses are not claimed ratio-optimal. The auxiliary
complete canonical root-present cover has2955 rank-one original rows
at n3..7 and170913 proper subsets. Ten corruptions are rejected.

A distinct native complete-enumeration pressure reaches M10 with
172848 inputs/386016 whole-coset controls. It is **EXPLORATORY** until
independently audited, not included in the complete Python checker scope.

[Dubuc1998, Proposition4.6](https://www.numdam.org/article/ITA_1998__32_1-3_21_0.pdf)
proves n-extension for every extensible subset of an n-state circular
automaton. The primary paper was now accessible through Numdam. This
can be applied to a synchronizing CORE alphabet {a^2,b}, when that
alphabet really synchronizes. It gives a bound in macro letters. The
fixed original root, possible nonsynchronizing core alphabet and costTWO
of a^2 prevent silently using that result as an original-word square
proof here. No contradiction to Dubuc is asserted.

## Mixed-core truncation

<a id="direct-attack-research-continuation-143"></a>
<a id="direct-attack-research-continuation-143--continuation143-mixed-core-truncation-cheap-branches-and-an-exact-boundary"></a>
## Continuation143: mixed-core truncation, cheap branches, and an exact boundary

Continues after dd6fb5593e12883f217ac13622c5c9b1d3ab2730. General Cerny
OPEN; goal active. Frozen168ffff intact, all changes in direct_attack/.

PROVED paper: any rank-one-defect original a missing a core point and
doubling the point fixed by a full-core permutation b extends every
root-present proper S by exactlyONE within |S| original letters. The
bound is all-word sharp on an absorbing-root unit/cycle family. In the
moving-root model, a whole-coset U omitting0 whose a-preimage ceases to
be whole-coset admits a^2 b^j a extension within n, since its boundary
count is at leastTWO. Neither is an unrestricted reset theorem.

The compatible square reduction needs truncated proportional growth
(TB): positive full-Q preimages stay in the core and at size<=M-1.
Merely allowing the full core leaves an M^2+2 estimate in the prepared
construction. No previous proved one-/two-growth class theorem is affected.

A new mixed ten-state input has minimum core extension11>n10. Exact
target sizes7/8/9 cost11/11/15; a size8 witness satisfies the two-point
budget. Unrestricted positive extension is9 and includes r. All1024
subset Bellman equations distinguish these endpoint requirements.

COMPUTATIONALLY VERIFIED: complete11568 parameter/permutation inputs
M6..9,63456 whole-coset witnesses,67824 compatible factors and original
square resets for all inputs; canonical2955 general rank-one rows with
170913 root-present subsets; ten corruption rejections. The checker
imports no generator/search solver. All-n (TB) remains CONJECTURED/OPEN.

Adaptive native pressure first allowed full core, then tested short
three-a/long prepared pools, then changed the goal to truncated growth.
The three-a/long-return union is not universal even on the small cover:
350 controls miss that selected pool while other words meet the budget.
Final native pressure through M10 has172848 inputs/386016 controls,
five failures of a single n-cost core extension (one mixed), and no
truncated proportional failure. Its maximum MINIMUM truncated ratio
was7.5; its completeness has no independent audit. Thus it remains
EXPLORATORY, separate from the checked Python M6..9 cover and the
nonoptimal retained witness ratio. Failed pool tests are not global
lower bounds. No completed1200-input previous pressure was repeated.

The accessible original Dubuc1998 Proposition4.6 confirms circular
n-extension. Its conversion to original weighted letters and an extra
fixed root is not automatic. No new attribution claim is made.

Next: the exact synchronization boundary when t=2 and A mixes pair
cosets, where the existing preparation requiring 2L outside{0,L} fails;
continue attacking the all-n mixed-core budget and general proof gap.
