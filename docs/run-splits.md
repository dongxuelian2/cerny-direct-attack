# The fourteen-state split calculation

[Running guide](RUNNING.md) · [Research map](../main.md)

## Fourteen-state q=13 equality calculation

```sh
python3 run.py script scripts/problem4/upper_bound/full_fiber_flags_q13.cpp --all-entrances --quotient --threads 8
python3 run.py script scripts/problem4/upper_bound/full_fiber_flags_q13.cpp --all-entrances --tau3 --quotient --threads 8
python3 run.py script scripts/problem4/check_protected_slack.py
```

The first two commands use fourteen states, ten-element safe subsets, and
target length thirteen. They retain all entrance sizes and the same independent
letter generators and short-word controls. Both full domains reject by flag
levels ten and eleven, respectively. The represented eleven-level prefix would
be insufficient if survivors remained; exit three means unresolved.
See [the mathematical reduction and complete counts](../research/thm-thirteen-upper.md#problem4-q13-second-layer).

The last command checks the general protected-set contraction on small
constructed examples, including exact avoidance lengths, ranks, short pairs,
dual-space growth, synchronization with one spare protected state, and
stepwise reachability-preserving contraction and expansion. Its finite controls support
[the general proof](../research/thm-slack-collapse.md#problem4-protected-slack-collapse);
they do not search all twelve-step candidates. The flag programs above handle
equality at thirteen, not the remaining target twelve.

The same Python control script also compares the protected-count quotient for
expanded-model reachability with every literal reachable subset in 300 small
domains. The [quotient criterion](../research/lem-expanded-quotient.md#problem4-expanded-reachability-quotient)
has at most 1578 states for a single-protected q=13, m=4 candidate expanded to
five protected states; passing terminal safety alone does not imply reachability.

For the separate six-cycle/eight-channel lower-bound family:

```sh
python3 run.py script scripts/problem4/probe_even_ring_channel.cpp 1 --screen-powers
python3 run.py script scripts/problem4/probe_even_ring_channel.cpp 2 --screened-permutations
python3 run.py script scripts/problem4/probe_even_ring_channel.cpp 2 --all-permutations
```

The first argument is the thread count. The first command reconstructs the
short-word proof over 1800 second letters and 15 initial sets: 104 cases survive
the first word family, and uniform two-b collision words reject all 104.
The second independently checks all 40320 channel permutations on those
104 cases. The third directly enumerates all 72576000 transition pairs.
Without a mode flag, only 29 channel permutations are used.
Permutation indices assign disjoint work to threads. `TARGET_FOUND` stops on
a reachable target; `COMPLETE` confirms exhaustion of the selected domain.
None of these results is a bound for all DFAs. See the
[family definition, proof, and complete counts](../research/calc-even-channel.md#problem4-even-ring-channel-family).
The screening mode also accepts ring size, channel size, and target length:

```sh
python3 run.py script scripts/problem4/probe_even_ring_channel.cpp 1 --screen-powers 7 9 14
```

It checks words shorter than the target. The current implementation requires
ring size at least four, channel size at least ring size minus two, total size
at most twenty, and target at least the ring size. See the
[general family and codimension-five result](../research/calc-seven-ring.md#problem4-ring-channel-higher-defect).

For target twelve with two distinct first entrances:

```sh
python3 run.py script scripts/problem4/upper_bound/slack_one_initial_flags.cpp --threads 8
python3 run.py script scripts/problem4/upper_bound/slack_one_initial_flags.cpp --pairs --threads 8
python3 run.py script scripts/problem4/upper_bound/slack_one_initial_flags.cpp --pairs --delay-cut --ranks --threads 8
python3 run.py script scripts/problem4/upper_bound/slack_one_initial_flags.cpp --pairs --delay-cut --ranks --arrival --threads 8
python3 run.py script scripts/problem4/upper_bound/slack_one_initial_flags.cpp --pairs --delay-cut --ranks --arrival --fourth --threads 8
python3 run.py script scripts/problem4/upper_bound/slack_one_initial_flags.cpp --pairs --delay-cut --ranks --arrival --depth 7 --threads 8
```

This completes the initial three-layer domain and single-letter cell-capacity
relaxation, with integer/modular rank checks and exhaustive small-map controls.
`--pairs` additionally checks a common P1/P2/P3 distance assignment and exact
single-letter pair profiles. `--delay-cut` uses the proved exclusion of two
singleton first entrances; `--ranks` adds four one-step safe-source rank tests.
Both options require `--pairs`. Anonymous output permutations are retained
through exact one-letter projections; these projections are not iterated as words.
`--arrival` requires `--ranks` and additionally checks that each of the first
three safe-source families covers every state, as forced by four-step arrival.
`--fourth` (with `--arrival --delay-cut`) extends every surviving initial flag
by an actual fourth-layer fiber, including its supply, one-step rank/coverage,
and joint P6 cover constraints. It retains all fourth-layer one-count preimages,
not just cliques of P3.
`--depth 3..11` continues the same necessary-condition recursion. Depths four
and above require `--arrival --delay-cut`; `--fourth` is equivalent to depth four.
The seventh layer allows five-point fibers and does not impose P6's cover-three
condition. A new state is required there only when the extra dimension growth
has not yet occurred. Starting at layer eight, the program
includes mixed fibers consisting of one protected point and external coordinates
absent from the current family. `LAYER_COMPLETE` reports each completed layer.
The complete default split-layer domain is empty at layer nine, excluding all
two-first-entrance candidates without requiring mixed-word tests.
`--split-layer 2` and `--split-layer 3` instead select a unique first entrance
with the extra dimension growth at the indicated layer. Values `4..11` select
later growth, `0` selects no extra growth through layer eleven, and `--all-late-splits` (or value `12`) jointly
explores all later-growth and no-growth possibilities using shared prefixes.
Here `12` is a mode selector, not an extra safe layer. Before a split the Boolean
family may have either of two ranks; actual letter preimages must also lie in
the chosen dual space. `TERMINAL_SPLIT layer=0` at a truncated depth means only
that the split has not happened yet. These domains remain separate from the
completed split-layer-one exclusion until their own full runs finish.
Survival at any requested depth is not an automaton existence result.
Use `--flags --threads 1` to print the retained initial masks directly.
`--core ID` restricts to one of IDs 0–12 or 100–111; omit it for the complete domain.
The [proof and counts](../research/lem-initial-flags.md#problem4-slack-one-initial-flags) explain
the remaining obligations.

`python3 run.py script scripts/problem4/upper_bound/graded_flags_control.cpp`
compares the separate early-split and generic graded initial enumerators on
core 106, checking both retained flags and common distance-vector counts.
It checks enumeration consistency, not completion of the remaining domain.

For complete labeled terminal checks, add `--terminal-powers` at depth eleven
in a single-entrance domain, or `--terminal-mixed` to additionally check every
pair of letters and iteratively remove letters without compatible suppliers
for all required fibers and short-pair descents. Each possible initial subset
is handled separately. All output labels are expanded before words are tested.
These remain necessary conditions; a surviving pool is not an automaton.
`--terminal-alphabets` also invokes the existing arbitrary-alphabet search to
test all mixed words up to length eleven while requiring strong connectivity
and every supplier. A surviving alphabet still needs synchronization and
initial-set reachability checks before it could establish a lower bound.
`--terminal-avoidance` additionally requires that the selected alphabet can
avoid the protected state from the full state set. It computes the entire
backward subset closure, with no word-length cutoff, and branches on letters
that leave a non-avoiding closure. This option includes the other terminal
checks. Its [proof and independent controls](../research/lem-full-avoidance.md#problem4-full-state-avoidance-cut)
explain why it is necessary even when the contracted model is not synchronizing.
With `--threads 1`, `--terminal-example` prints the first alphabet accepted by
the enabled complete terminal search, together with its initial set and basis.
It does not stop enumeration or certify synchronization or reachability.
`--terminal-reachable` adds reachability in the four-protected-state expansion
to the alphabet search. It computes the complete protected-count quotient and
branches on letters leaving a closed set that does not contain the target.
The [original-class equivalence](../research/thm-terminal-equivalence.md#problem4-terminal-original-class-equivalence)
states why this stronger acceptance condition exactly matches the q=13 target
over the complete necessary flag domain. Its controls use independent ordinary
subset searches in seventeen-state expanded automata and compare reachability
with the previous eighteen-state expansion. The smaller quotient only removes
permutation self-loops at full external occupancy and four missing protected states.
`--literal-prefix` expands all output labels when at most two remain unnamed,
then tests the necessary cyclic-rank bound and powers from families whose row
counts prove that every member is an actual short image. It skips this stronger
test when more labels remain; no anonymous profile is composed as a word.
`--initial-flag B,C,D` with `--core ID` restricts a late-split run to one
canonical initial flag. Early-split runs use four masks instead. This permits
disjoint prefix jobs; a completed restricted job is not a complete core result.
The [core-106 partition](../research/lem-literal-prefix.md#problem4-literal-prefix-constraints) lists
all four surviving late-split prefixes and the required coverage boundary.
All four prefix jobs have now completed with zero terminal flags, as have the
other 24 cores and both early split layers. The combined proof gives
`F_bin(r+13,r+9,r)=F(r+13,r+9,r)=11` for every `r>=1`; see the
[complete coverage and scope](../research/thm-thirteen-strip.md#problem4-q13-exact-eleven).
The final prefix can be reproduced with:

```sh
python3 run.py script scripts/problem4/upper_bound/slack_one_initial_flags.cpp --pairs --delay-cut --ranks --arrival --all-late-splits --depth 11 --terminal-reachable --literal-prefix --canonical-prefix --initial-flag 64,128,256 --core 106 --threads 1
```

Its completed layer eleven has 37561536 weighted choices, 783532 actual orbit
representatives, and zero surviving flags or distance vectors. This command
alone covers one prefix; the theorem uses all the domains listed in the proof.
The baseline does not enable periodic-state, stable-kernel, or isolated-column
pruning. Adding `--cyclic-isolates` gives the completed strengthened comparison.

`--canonical-prefix` also quotients every later ordered prefix by core
automorphisms fixing its initial flag. Outside and protected labels remain
fixed. Layer counts are weighted by orbit size, so they are comparable to the
unreduced run; `representatives` reports the number actually checked.
See [the prefix-orbit proof](../research/lem-prefix-orbits.md#problem4-prefix-automorphisms).
`--canonical-isolates` additionally sorts the ordered membership columns of
noncore external states. Its weights account for the existing first-appearance
normalization and combine with the core-orbit weights. It can also be used
without `--canonical-prefix`; see the [column-orbit proof](../research/lem-isolate-orbits.md#problem4-isolated-prefix-orbits).
`--periodic-isolates` rejects letters omitting any output outside the P3 core,
including at prefixes with anonymous labels. This property is invariant under
the allowed output-label permutations; no anonymous map is iterated.
The [general periodic-state lemma](../research/lem-periodic-isolates.md#problem4-periodic-isolated-states)
gives the long-safe-word hypothesis and its parameter scope.
`--cyclic-isolates` strengthens this to actual periodicity of every noncore
state and cyclic rank at least n−3. The conjunction is invariant even for
anonymous completions, by the [output-relabeling lemma](../research/lem-cycle-relabel.md#problem4-cyclic-core-relabeling).
It implies `--periodic-isolates`; the older flag retains its weaker meaning
for reproducing earlier counts.
`--stable-kernel` additionally requires every pair eventually merged by a
letter to belong to the P3 core. It implies `--cyclic-isolates` and replaces
its transient-state cap by min(3, the core vertex-cover number), which is two
for cores 10 and 12. The [stable-kernel proof](../research/lem-stable-kernel.md#problem4-stable-kernel-core)
justifies applying this condition to anonymous completions; it does not justify
arbitrary iterated-word checks on those completions.
`--stable-partitions` implies `--stable-kernel` and also enforces the equivalent
clique-partition condition during output assignment. Its [proof](../research/lem-kernel-partitions.md#problem4-stable-kernel-partitions)
explains why partial block permutations and the final anonymous completion are exact.


`--controls-only` runs the implementation controls and skips flag enumeration.
See [the terminal compatibility proof](../research/lem-labelled-terminal.md#problem4-terminal-labeled-compatibility).
