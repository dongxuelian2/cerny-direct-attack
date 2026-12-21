# Binary constructions and codimension-four exclusion

[Running guide](RUNNING.md) · [Research map](../main.md)

## Binary construction scans

The arbitrary-core-cycle rigidity proof has a C++17 word-level control and
a complete restricted construction scanner. The initial set and chain letter
are fixed as in [the theorem](../research/lem-cycle-rigidity.md#problem4-arbitrary-core-cycle-rigidity).

```sh
python3 run.py script scripts/problem4/two_block_cycle_orders.cpp --control
python3 run.py script scripts/problem4/two_block_cycle_orders.cpp --control-all-u
python3 run.py script scripts/problem4/two_block_cycle_orders.cpp 7 4 15 16 --all-p-permutations --verify-words
python3 run.py script scripts/problem4/two_block_cycle_orders.cpp 8 5 18 16 --verify-words
```

Arguments are P size, chain size t, compression threshold, and thread count.
By default a swaps the last two P states and has any single cycle on U.
`--all-p-permutations` covers every P permutation. `--verify-words` directly
applies the paper's compressing word to every table. `--all-u-permutations`
instead covers all U permutations, including multiple cycles, and cannot be
combined with `--verify-words`: the uniform theorem does not cover that domain.
High compression candidates still need separate reachability and avoidance
audits. Counts and results are printed to the terminal; no inventory is saved.

The larger complete multiple-cycle domains used in the construction investigation:

```sh
python3 run.py script scripts/problem4/two_block_cycle_orders.cpp 7 4 15 16 --all-u-permutations --all-p-permutations
python3 run.py script scripts/problem4/two_block_cycle_orders.cpp 8 5 18 16 --all-u-permutations
python3 run.py script scripts/problem4/two_block_cycle_orders.cpp 9 6 21 20 --all-u-permutations
```

These contain 1,828,915,200, 39,916,800, and 6,227,020,800 named tables,
respectively. The last command took about four minutes on this machine.
Only the first also varies the P permutation; all keep the same b and initial S.

General rank-descent controls and the enlarged restricted odd-core family:

The rank control also checks maximum-set/reset-row separation and the
common-image core escape bound, with singleton and nonsynchronizing controls.
It checks all maps on four through six states for the four-cycle preimage
closure used in the sparse-pair entrance theorem, including a six-edge
negative control. The theorem for arbitrary state counts is proved on paper.

The global codimension-four compression bound thirteen uses a separate complete
P9 core domain. This reconstructs all 45 cores, checks two full action generators,
and tests the shared subset/pair distances; the eight-state positive control is
included. The codimension-five bound twenty follows by the cover-transfer lemma.

```sh
python3 run.py script scripts/problem4/compression_fourteen_cores.cpp 4 --actions --control
python3 run.py script scripts/problem4/check_short_pair_core_bounds.py
```

Without `--actions`, the first program only classifies graph cores; `--control`
additionally compares the complete generators. `--emit` prints the graph edges.
The name refers to the excluded compression length fourteen. A nonzero joint
distance vector is a necessary relaxation, not a constructed automaton.

For compression length thirteen, `--layer 8` adds the eight-edge graphs and
checks all 74 cover-four cores. The remaining cover-three branch has support at
most nine by the paper support bound. Its nine-point equality cases reduce to
three four-row domains; `star_nine_domain.cpp` rebuilds every single-letter map
with zero through six crossing isolates and compares an independent generator
which chooses target rows first. Neither calculation excludes the remaining
cover-three cores on at most eight vertices.

```sh
python3 run.py script scripts/problem4/compression_fourteen_cores.cpp 4 --layer 8 --actions --control
python3 run.py script scripts/problem4/star_nine_domain.cpp 4 --control
python3 run.py script scripts/problem4/check_low_cover_support.cpp
```

The last command independently checks the support inequality, its equality
graphs, and the four-row preservation lemma on all maps in the stated small
domains. `check_short_pair_core_bounds.py` also checks the persistent-isolate
bound on literal automata and subset families. These controls support paper
proofs; they are not automaton exclusions at arbitrary parameters.

The final thirteen-step exclusion reconstructs 73 low-cover cores and 1988
common safe domains. It gives the current codimension-four bound twelve and,
by cover transfer, the codimension-five bound nineteen. The first command
compares two complete domain generators. The action command also compares two
complete single-letter generators and checks shared subset/pair distances.

```sh
python3 run.py script scripts/problem4/low_cover_core_domains.cpp --domains --control
python3 run.py script scripts/problem4/low_cover_actions.cpp --positive
python3 run.py script scripts/problem4/low_cover_actions.cpp 0 1988 4 --control --actions
```

The three numeric action arguments are the starting domain, number of domains,
and threads. Shorter intervals print `PARTIAL`; a full exclusion needs their
disjoint union to cover all 1988 domains. Without `--actions`, only the letter
domains are constructed. `--positive` reconstructs a real eight-state Černý
example and retains its actual letter signatures and compatible distances.
Common isolates are represented only for single-step constraints, with a
possibly omitted auxiliary output; they are never iterated as anonymous states.
When there are no common isolates, the program does not apply a proper-core
escape test to the whole state set. See the [full proof](../research/thm-four-twelve.md#problem4-four-global-twelve).

For twelve-step candidates, layer seven has 91 cover-four cores and 117
cover-three cores. The first command completely excludes the former for
`n>=9`. The second reconstructs 10142 later maximum-set domains in the latter
branch, comparing two complete family generators. Its closure predicate is
shared by those generators. The action command checks a safe single-step
relaxation of the actual two-step requirements; a surviving vector is not an
automaton. The full domain has now been excluded using quotient connectivity
and same-letter squares where needed; see the [exact codimension-four theorem](../research/thm-four-exact.md#problem4-four-exact-eleven).

```sh
python3 run.py script scripts/problem4/compression_fourteen_cores.cpp 4 --layer 7 --actions --control
python3 run.py script scripts/problem4/low_cover_core_domains.cpp --layer 7 --domains --control
python3 run.py script scripts/problem4/low_cover_actions.cpp 0 10142 4 --layer 7 --control --actions
```

The low-cover programs default to layer eight. `--stop-on-survivor` can be
added to the action command to stop at the first compatible vector and print
`PARTIAL`; it never constitutes a complete negative result. The layer-seven
domains assume `n>=11` and a nonempty common-isolate set, as justified in
[the reduction](../research/calc-four-domains.md#problem4-twelve-finite-domains).

`--quotient` also records arrows from common isolates into named states and
requires the resulting quotient graph to be strongly connected. `--squares`
adds the same-letter two-step condition by matching auxiliary output identities
to inputs; it does not directly compose independently renamed representatives.
`--square-control` additionally compares literal identity alignments on all maps
with at most three crossing isolates, reporting their count. These two-step
options require layer seven. `--two-step` enumerates all candidate named
intermediate families, retaining the necessary constraints for different
letters; it can multiply the work and still omits some auxiliary-hole
compatibility conditions.

```sh
python3 run.py script scripts/problem4/low_cover_actions.cpp --positive-quotient
python3 run.py script scripts/problem4/low_cover_actions.cpp 0 10142 4 --layer 7 --control --actions --quotient --squares
```

The positive control uses the real ten-state Černý automaton with two common
isolates and keeps both actual letters and six compatible distance vectors.
The accompanying square countercontrol is rejected. See
[the identity and quotient proofs](../research/lem-four-action.md#problem4-twelve-actual-two-step).
