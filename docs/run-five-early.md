# Early codimension-five bounds and restricted searches

[Running guide](RUNNING.md) · [Research map](../main.md)

For the codimension-five eighteen-step candidate classification,
`rank_core_graph6.cpp` consumes a graph6 stream. Use a separately built
[nauty/Traces geng](https://users.cecs.anu.edu.au/~bdm/nauty/) (the checked version
was 2.9.3); keep downloaded sources and binaries under ignored `build/`.
Set `NAUTY_GENG` to its executable path. No graph inventory is required.

```sh
set -o pipefail
for n in 7 8 9; do "$NAUTY_GENG" -q -d1 -D5 "$n" || exit; done |
  python3 run.py script scripts/problem4/rank_core_graph6.cpp 5 7 11
for n in 6 7; do "$NAUTY_GENG" -q -d1 -D4 "$n" || exit; done |
  python3 run.py script scripts/problem4/rank_core_graph6.cpp 4 6 0 --control-m4
```

The first command classifies 257 cores, without assuming an upper edge count.
The second compares the smaller full stream with the existing nine-core
classification. Append `--actions 0 257 4` after `5 7 11` to check every core's
joint distances. Append `--letter-control` after those interval arguments for
the independent complete input-by-input letter/arrow comparison; append
`--power-control` instead for literal output-identity controls on every map
with at most two crossing isolates. Both control modes skip distances, and the
terminal summary distinguishes the checked components. These three runs, the
complete graph stream, and the paper reduction establish the
[codimension-five bound seventeen](../research/thm-five-seventeen.md#problem4-five-global-seventeen).
Smaller `START COUNT THREADS` intervals are explicitly partial. The power
filter tracks missing named states only while the whole common-isolate set is
retained; it does not compose independently renamed individual-subset images.

For the seventeen-step candidate domain, generate orders 6 through 10 and use
`5 6 11` instead. It contains 1994 static cores; its complete dynamic exclusion proves the
[codimension-five bound sixteen](../research/thm-five-sixteen.md#problem4-five-global-sixteen). The ten-vertex cases additionally check the paper's unique
matching and shattering bounds. Run the small exhaustive matching control with:

```sh
python3 run.py script scripts/problem4/rank_core_graph6.cpp --matching-control
python3 run.py script scripts/problem4/matching_guard_control.cpp
python3 run.py script scripts/problem4/transversal_guard_control.cpp
python3 run.py script scripts/problem4/proper_guard_tower_control.cpp
python3 run.py script scripts/problem4/saturated_exit_control.cpp
python3 run.py script scripts/problem4/maximum_set_exchange_probe.cpp --control
python3 run.py script scripts/problem4/short_pair_entry_control.cpp
python3 run.py script scripts/problem4/exit_rank_control.cpp
```

For `5 6 11 --actions START COUNT THREADS`, the program uses the weaker power
constraints appropriate to target seventeen and a proved crossing bound of
`N-6`. It reports whole-pool closure exclusions separately from distance counts.
It also applies the paper's descending safe-row-space bound to each row-distance
tail. The two additional controls above enumerate small transformations and
small binary automata respectively; neither establishes a global extremum.
For a ten-vertex interval, `--guard MASK PARITY` instead restricts every letter
to one common matching-transversal guard (or the whole cube). The five matching
pairs are returned in the deterministic order of the unique-matching routine.
`MASK` selects one or two of those coordinates, and `PARITY` is 0 or 1. All
thirty choices are required for a complete common-guard exclusion; one choice
is a partial domain. The filter is applied to actual maps before signatures
and arrows are merged.

The difficult fifteen-edge pair-distance controls can optionally use
[CaDiCaL](https://github.com/arminbiere/cadical) through IPASIR. Download a tagged
source release into `build/tools/` and build it there with `./configure -shared`
and `make -j8` (checked release: `rel-3.0.1`). Then set the shared-library path:

```sh
export CERNY_PAIR_SAT_LIBRARY="$PWD/build/tools/cadical-3.0.1/build/libcadical.so"
python3 run.py script scripts/problem4/check_pair_sat.cpp
CERNY_PAIR_SAT_MIN_EDGES=0 python3 run.py script scripts/problem4/low_cover_actions.cpp --positive-quotient
```

The main interval-propagation search still runs, and its count must equal the
SAT projection count. Without this variable, the original scalar control runs.
The optional `CERNY_PAIR_SAT_MIN_EDGES` defaults to 15; zero forces SAT for every
row profile, useful for controls. This is a Linux shared-library option using
`dlopen`; no downloaded solver source or binary belongs in Git. SAT blocks only
distance vectors, validates every model against the original predicates, and
requires a final unsatisfiable result to finish a profile.
For `5 6 11 --actions START COUNT THREADS --sat-distances`, SAT instead performs
all pair-distance searches, without the main interval or scalar search. Output
marks this mode explicitly. The same source also accepts `5 6 10` for the
**conditional** sixteen-step domain with vertex cover five at layer ten; it
does not include the layer-ten cover-four branch. Its safe power depth remains
five, although its pair-distance cap drops to ten. Neither a partial interval
nor this one cover branch establishes a global fifteen-step bound.
`--stop-on-survivor` stops at a necessary relaxation survivor, not a witnessed
automaton. Compile once before launching parallel runs of the same source to
avoid concurrent writes to its executable; an observed compilation failure is
not a mathematical result.

The single-exit construction family permits arbitrary within-block collisions,
but fixes the common cycle and almost all common-state actions. The optional
`--all-pair-permutations` expands the other letter from one core cycle to all
signed matching-pair permutations. It is a restricted
lower-bound search, not an automaton upper bound:

```sh
python3 run.py script scripts/problem4/check_proper_transversal_constructions.py
python3 run.py script scripts/problem4/proper_transversal_constructions.cpp 4 7 15 4
python3 run.py script scripts/problem4/proper_transversal_constructions.cpp 4 7 15 4 --all-pair-permutations
```

Arguments are matching-pair count, common-cycle length, target, and threads.
Printed compression maxima include all declared initial transversals; only
threshold survivors undergo the additional marked-subset reachability check.

For stochastic lower-bound exploration, `mutate_compression.cpp` computes the
exact maximum pure compression of each visited automaton by bounded vertex
cover, before attempting the more expensive reachability/avoidance audit.
Generate a seed from the existing construction in the research copy:

```sh
python3 - <<'PY'
import sys
from pathlib import Path
from run import workspace
work, _ = workspace('manual')
sys.path.insert(0, str(work / 'scripts/problem4'))
from two_block_family import construct
z = construct(7, 4, 1)
seeds = [z['rows']]
# For a three-letter run, replace the preceding line by:
# seeds = [z['rows'] + [extra] for extra in
#          [list(range(z['n'])), *z['rows']]]
Path('build/mutation_seed.txt').write_text(str(len(seeds)) + '\n' +
    '\n'.join(' '.join(str(q) for row in rows for q in row)
              for rows in seeds) + '\n')
PY
python3 run.py script scripts/problem4/mutate_compression.cpp --control
python3 run.py script scripts/problem4/mutate_compression.cpp \
  16 5 1 2 5000000 8 738 "$PWD/build/mutation_seed.txt" 15
```

Arguments are `n m r alphabet_size proposals_per_thread threads first_seed
seed_file target`. Worker `i` uses `first_seed+i`; use `p=n-2*m+1,t=m-1`
in the construction for the other runs listed in
[the lower-bound exploration](../research/fail-long-cycle.md#problem4-proper-transversal-lower-search).
The count includes repeated and rejected proposals. No failed stochastic run
proves an upper bound. With zero avoidance audits, `maximum_audited_ac=0`
means unexamined. An avoidance candidate still requires an independent full
witness check; the scorer considers at most forty reachable subsets.

The [linear codimension conjecture](../research/goal-linear.md#problem4-linear-codimension-conjecture)
has a small independent checker for the three low-codimension exceptions and
the paper construction with unbounded adjacent compression jumps:

```sh
python3 run.py script scripts/problem4/check_linear_codimension_conjecture.py
```

To reconstruct the nine binary seeds used in its broader mutation search:

```sh
python3 run.py script scripts/problem4/check_linear_codimension_conjecture.py \
  --write-seeds 19 2 "$PWD/build/conjecture_seed_n19_k2.txt"
python3 run.py script scripts/problem4/mutate_compression.cpp --control
python3 run.py script scripts/problem4/mutate_compression.cpp \
  19 6 1 2 100000 8 20261020 "$PWD/build/conjecture_seed_n19_k2.txt" 18
```

The seed generator supports `n=19,20` and two or three letters. Three-letter
seeds append the identity or a copy of either original letter, giving 27 seeds.
Use the other run parameters in the proof's search table for those runs.
All transition outputs may mutate. The maximum compression of each valid
proposal is exact; the sequence of automata examined is stochastic and may
repeat. No negative result from these runs proves the conjecture.
