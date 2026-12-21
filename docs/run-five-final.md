# Final codimension-five exclusion at layer nine

[Running guide](RUNNING.md) · [Research map](../main.md)

The fifteen-step candidate uses **P9/P11**, not P10/P11. Its cover-five
branch is `rank_core_graph6.cpp 5 6 9 --actions START COUNT THREADS --sat-distances`
on the same complete geng stream of orders 6 through 10. There are 2294 cores.
Use `--letter-control` for the separate full generation comparison. This branch
alone cannot establish the upper bound fourteen.

For example, the first 32-core interval is reproduced with the following
complete graph input (nauty/Traces `geng` 2.9.3, no connectedness restriction):

```sh
set -o pipefail
export CERNY_PAIR_SAT_LIBRARY="$PWD/build/tools/cadical-3.0.1/build/libcadical.so"
for n in 6 7 8 9 10; do "$NAUTY_GENG" -q -d1 -D5 "$n" || exit; done |
  python3 run.py script scripts/problem4/rank_core_graph6.cpp 5 6 9 --actions 0 32 8 --sat-distances
```

The complete historical coverage uses `START=32*j, COUNT=32` for `j=0,...,70`,
then `START=2272, COUNT=22`. Each interval reads the complete graph stream;
`START` and `COUNT` select the canonical retained-core order, not graph6 input
lines. This is an optional expensive reproduction, not a paper-build step.

For the cover-four branch, the generalized closed-family generator retains
rank at least four, at most two absent states, and named support up to eleven.
It uses 128 bits for the 66 pair/coexistence positions; the previous 64-bit
representation is insufficient at eleven named states. Run:

```sh
python3 run.py script scripts/problem4/fifteen_low_cover_domains.cpp --control
python3 run.py script scripts/problem4/fifteen_low_cover_domains.cpp 5 11 8
CERNY_PAIR_SAT_LIBRARY="$PWD/build/tools/cadical-3.0.1/build/libcadical.so" \
  python3 run.py script scripts/problem4/fifteen_low_cover_domains.cpp 11 11 8 --distances --letter-control
```

The first two positional arguments select an inclusive early-core size interval;
the third is worker count. The static full run yields 4658 cores, two excluded
by the necessary entrance bound, and 3248981 closed domains. Dynamic runs also
apply the proved square-identity matching test, because P11 rows must remain
P9-independent after every two-letter word. Squares alone do not check mixed
words. Survivors print their exact row masks and are necessary relaxations,
not realized automata. Only a completed interval is counted as checked.


The saturated-union filter now accepts any nonempty omitted set, but callers
must prove that safe depth is at least union size minus row size. In the
fifteen-step domain this is justified for exactly two omitted states. The
[small-surplus maximum-family theorem](../research/thm-small-surplus.md#problem4-small-surplus-maximum-family-exit)
also bounds the two common-neighbor counts by 1 and 2 after sorting. The full
static union exclusion is 39281 domains, leaving 3209700; overlapping filters
must not be added as disjoint counts. Controls:

```sh
python3 run.py script scripts/problem4/saturated_exit_control.cpp
python3 run.py script scripts/problem4/check_low_cover_support.cpp
python3 run.py script scripts/problem4/fifteen_low_cover_domains.cpp --matching-control
```

For only the saturated half-density branch (two omitted points and six varying
points), append `--matching-branch` after `--distances --letter-control`.
Every potential common exit is a separate guard. Both generation orders check
the same whole-cube safe-domain condition; different guards are never merged.
Early kernel/row-target pruning only anticipates this explicit map condition.
The output reports selected dynamic domains separately from the full static
count. A partial guard run is not a complete eleven-point exclusion.

`CERNY_UNION_GROWTH=1` enables the additional reachable-union test for complete
row-distance profiles in `rank_core_graph6.cpp`. It requires at least one slow
starting row whose short images grow by one state per step until full support.
The fifteen-step low-cover driver enables this condition directly. Existing
running binaries retain their original filters; completed older intervals do
not require reruns merely because this necessary pruning was added.


The cover-five branch of the fifteen-step candidate is now completely excluded:
72 disjoint intervals cover all 2294 cores, all child exit codes are zero, and
all joint counts are zero. The remaining branch has cover four at P9.

For the low-cover dynamic driver, `--parallel-domains` stages the complete
selected domain and distributes individual domains, rather than whole cores,
across workers. `STAGED_CORE` lines are classification progress, not dynamic
completion. Only the subsequent completed count and terminal summary establish
the selected dynamic coverage. `--quotient-sc` checks both directions of the
necessary common-state quotient. `--joint-sat` solves row and pair distances
jointly and returns an existence indicator, not a model count:

```sh
python3 run.py script scripts/problem4/fifteen_low_cover_domains.cpp --capacity-control
CERNY_PAIR_SAT_LIBRARY="$PWD/build/tools/cadical-3.0.1/build/libcadical.so" \
  python3 run.py script scripts/problem4/check_joint_sat.cpp
CERNY_PAIR_SAT_LIBRARY="$PWD/build/tools/cadical-3.0.1/build/libcadical.so" \
  python3 run.py script scripts/problem4/fifteen_low_cover_domains.cpp 5 10 14 --distances --letter-control --parallel-domains --quotient-sc --joint-sat
```

For eleven-point EARLY cores, the [plateau proof](../research/lem-eleven-plateau.md#problem4-five-fifteen-eleven-plateau)
justifies `--plateau`: every letter must preserve the same auxiliary maximum
source into the two early maximum targets. `--single-omission` selects only
one absent point. Two absent points and six varying points were independently
excluded in the completed matching-branch run. The inclusive early-core range
11..11 contains 90 cores and 3595 static domains; after the current necessary
filters it has 2712 domains, including 1530 single-omission domains.
`--core-index N --domain-index M` can select an explicitly restricted diagnostic;
indices refer to canonical early-core order and that core's complete later
family order, not the parallel completion order.

`SURVIVOR ... joint=1` reports existence in a necessary relaxation, not an
automaton or a count of all models. In particular, core 447/domain 0 in the
5..10 range (K4,4, rows 7,11,112,176) is excluded by the
[multipartite overlap proof](../research/lem-multipartite-overlap.md#problem4-multipartite-overlap-exclusion).
The current `--joint-sat` path also requires at least one compatible letter
with a nonedge entering the complete proper early pair layer; see the
[pair entrance condition](../research/lem-layer-entry.md#problem4-proper-pair-layer-entrance).
This strengthens the old relaxation. The historical full run used the older
predicate and had 3,206,987 UNSAT domains and exactly one surviving domain,
this K4,4 case; the paper exclusion closes that exception. Its negative results
remain valid under the stronger necessary condition. Other SAT survivors,
if encountered in a different selected domain, still require analysis.

For a narrow comparison, `--historical-no-pair-entrance` explicitly disables
only this additional SAT condition in the current implementation. It requires
both `--distances` and `--joint-sat`; the stronger predicate remains the default.
The following two selected-domain runs generate the same 1,768 signatures.
The default reports `SOLVED joint=0`; the historical-predicate run reports
`SOLVED joint=1` (a relaxation, not an automaton). The terminal summary records
`pair_entrance` and `historical_no_pair_entrance` to distinguish the predicates.
This comparison does not repeat the full 3,206,988-domain dynamic calculation.

```sh
CERNY_PAIR_SAT_LIBRARY="$PWD/build/tools/cadical-3.0.1/build/libcadical.so" \
  python3 run.py script scripts/problem4/check_joint_sat.cpp --pair-entrance
CERNY_PAIR_SAT_LIBRARY="$PWD/build/tools/cadical-3.0.1/build/libcadical.so" \
  python3 run.py script scripts/problem4/fifteen_low_cover_domains.cpp 5 10 1 --distances --letter-control --quotient-sc --joint-sat --core-index 447 --domain-index 0
CERNY_PAIR_SAT_LIBRARY="$PWD/build/tools/cadical-3.0.1/build/libcadical.so" \
  python3 run.py script scripts/problem4/fifteen_low_cover_domains.cpp 5 10 1 --distances --letter-control --quotient-sc --joint-sat --historical-no-pair-entrance --core-index 447 --domain-index 0
```

```sh
CERNY_PAIR_SAT_LIBRARY="$PWD/build/tools/cadical-3.0.1/build/libcadical.so" \
  python3 run.py script scripts/problem4/fifteen_low_cover_domains.cpp 11 11 8 --distances --letter-control --parallel-domains --quotient-sc --plateau --joint-sat --single-omission
python3 run.py script scripts/problem4/five_low_cover_positive.cpp --plateau
```

The native runs optionally use a CXX compiler wrapper adding `-march=native
-mtune=native` to the ordinary C++17/O3 build; assertions remain enabled.
Single-thread letter generation runs inline inside an outer domain worker.
The inverse table modulo 1009 verifies every nonzero inverse once; it replaces
the previous per-pivot trial loop without changing the field or rank semantics.
Interrupted development runs remain partial and are not added to coverage as
if they had reached their terminal summaries.


The eleven-point EARLY-core branch is now completely excluded by disjoint
components, as detailed in the [coverage proof](../research/calc-eleven-exclusion.md#problem4-five-fifteen-eleven-excluded).
The older task completed 89 core components and was then interrupted; it is
not labelled a single normally completed 90-core run. The final core's two-
omission cases were already covered by the complete matching run; its 26
single-omission domains have now completed both auxiliary-maximum branches,
52 UNSAT decisions, with exit code zero. The exact last-core command is:

```sh
CERNY_PAIR_SAT_LIBRARY="$PWD/build/tools/cadical-3.0.1/build/libcadical.so" \
  python3 run.py script scripts/problem4/fifteen_low_cover_domains.cpp 11 11 8 --distances --letter-control --parallel-domains --quotient-sc --plateau --joint-sat --single-omission --core-index 82
```

Core and domain indices always refer to the complete static order for the
selected early-size range. Completed independent components may be combined
only after checking their exact input union; unfinished components are excluded.
The five-to-ten-point run has 3206988 selected necessary domains. An earlier
run was interrupted at 285952 with no joint survivor; it remains incomplete
and is not used to fill the final coverage. The optimized run started over and
completed all 3206988 domains. The original transcript records
`completed=3206988/3206988 cumulative_joint=1`, the unrestricted `COMPLETE`
summary, and `Completed in 22923.697s` (dynamic phase 22922.9 seconds).
It used paired full letter generation, 24 workers, quotient strong connectivity,
and joint SAT, with no sampling, row-count, core, domain, or omission restriction.
Its unique surviving domain is core 447/domain 0, excluded by the paper theorem.
Together with the completed cover-five and eleven-point components this proves
the [codimension-five exact value](../research/thm-five-exact.md#problem4-five-exact-fourteen).
The earlier codimension-five publication check rebuilt the static domain and
reran small independent controls and the single exception, without repeating
the six-hour full run. The subsequent manuscript consolidation inspected
existing completion records and compiled the paper; it did not repeat those
research calculations.

The later [two/three-exception paper reductions](../research/thm-three-exceptions.md#problem4-three-exception-closure)
replace the dynamic dependency for 7,499 of those 3,206,988 domains and for
20 domains in the separate eleven-point branch. The `--coverage` control in [the structural guide](run-structural.md)
reconstructs this overlap with the old domain definition; it does not repeat
the historical dynamic run or alter its completion count.

The completed full run used the older relaxation without the new pair-entrance
condition. Current source enables that necessary condition in `--joint-sat`;
the old negative decisions plus the paper exception exclusion suffice. The
opt-in `--historical-no-pair-entrance` reconstructs the older SAT predicate,
not the byte-for-byte historical executable. For an optional full rerun from
source with the current stronger condition (not needed for paper compilation):

```sh
LD_PRELOAD=/usr/lib/libmimalloc.so \
CERNY_PAIR_SAT_LIBRARY="$PWD/build/tools/cadical-3.0.1/build/libcadical.so" \
CXX="$PWD/build/native-cxx" \
  python3 run.py script scripts/problem4/fifteen_low_cover_domains.cpp 5 10 24 --distances --letter-control --parallel-domains --quotient-sc --joint-sat
```

`LD_PRELOAD` and the compiler wrapper are optional local performance settings;
omit them if unavailable. Parallel completion order is not canonical domain
order, so skipping a count of canonical domains does not resume an interrupted
run. Samples and unfinished prefixes do not contribute complete coverage.
