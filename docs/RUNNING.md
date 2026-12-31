# Running research programs

Use the [research map](../main.md) for the mathematical claims. Run these commands from the repository root, with assertions enabled. Output files go to the launcher's ignored working copy. Choose the test for the result you need.

## Detailed instructions

- [Shared lemmas and small-domain controls](run-structural.md)
- [Intersection, Johnson and two-point core controls](run-johnson.md)
- [Binary constructions and codimension-four exclusion](run-four.md)
- [Early codimension-five bounds and restricted searches](run-five-early.md)
- [Layer-ten cover cases, petals and backward frames](run-five-cover.md)
- [Odd cycles and uniform rank controls](run-cycles.md)
- [Protected entrances and the complete thirteen-state calculation](run-eleven.md)
- [The fourteen-state split calculation](run-splits.md)
- [Final codimension-five exclusion at layer nine](run-five-final.md)
- [Domain sampling, profiling and independent controls](run-domain-controls.md)
- [Manuscript verification and historical coverage](run-paper.md)

## Deletion graphs and minimal alphabets

The [finite check index](../research/index-deletion.md#finite-checks) links each program to its scope, command and expected output. The [full count through five states](../research/calc-minimal-alphabets.md) and the [six-state extremal count](../research/calc-six-minimal-alphabet.md) use different search domains. The numeric argument selects the worker count. Run the six-state search in both orders to compare the totals.

~~~sh
python3 run.py script scripts/direct_attack/check_deletion_kernels.py
python3 run.py script scripts/direct_attack/count_minimal_alphabets.cpp 6
python3 run.py script scripts/direct_attack/count_extremal_alphabets.cpp 6
python3 run.py script scripts/direct_attack/count_extremal_alphabets.cpp 6 reverse
~~~

## Reset-time checks

```sh
python3 run.py script scripts/direct_attack/check_skew_reset_bound.py
python3 run.py script scripts/direct_attack/check_mixing_bound.py
python3 run.py script scripts/direct_attack/check_kernel_bound.py
python3 run.py script scripts/direct_attack/check_count_transport.py
python3 run.py script scripts/direct_attack/check_subcubic_stable_images.py
python3 run.py script scripts/direct_attack/check_rv26_structural_reductions.py
python3 run.py script scripts/direct_attack/check_open_problem_81.py
```

See the [rational box counts](../research/calc-kernel-boxes.md) for (T15) and (W4), and the [transport examples](../research/calc-count-transport.md) for record adjustment, signed rank bounds and protected-point controls. The [reset handoff](../HANDOFF.md) separates the arithmetic enclosures from the analytic proofs. The [stable-image tests](../research/main-subcubic.md) check specific examples and finite identities. The [RV26](../research/main-rv26.md) and [rank-two head](../research/main-e2.md) checks have their own finite domains.

## Anchor quotient checks

Run the producer before the reader. Anchor programs use paths relative to the root of `build/work/manual/`. The output directories `scripts/anchors/affine_certificates` and `scripts/anchors/sprint_results` are inside that working copy.

```sh
python3 run.py script scripts/anchors/certify_fixed_r.py --max-r 17
python3 run.py script scripts/anchors/check_affine_certificates.py
python3 run.py script scripts/anchors/check_uniform.py
python3 run.py script scripts/anchors/check_normal_form.py
python3 run.py script scripts/anchors/check_sharp_language.py
python3 run.py script scripts/anchors/check_language_stabilization.py
python3 run.py script scripts/anchors/check_language_counts.py
python3 run.py script scripts/anchors/layout_experiments.py
```

The [affine certificates](../research/thm-affine-certificates.md) check 10,343,428 local representatives for $2\le r\le17$. The [language checks](../research/main-anchor-language.md) enumerate 1,352 schedules at $2\le r\le16$. Their finite scope is separate from the [uniform proof](../research/thm-anchor-distance.md).

## Rank and layer budgets

```sh
python3 run.py script scripts/problem4/check_global_pair_layer_budget.py
python3 run.py script scripts/problem4/check_problem4_penultimate_layer.py
python3 run.py script scripts/problem4/check_cross_codimension_rank_budget.py
python3 run.py script scripts/problem4/compression_fourteen_cores.cpp 4 --layer 7 --edge-orbits
```

The graph run needs a C++17 toolchain with POSIX dynamic loading headers, including `dlfcn.h`. Its graph classification gives 91 classes. The 72 terminal-edge orbits on tight cores include two exclusions from the global layer argument. The [penultimate-rank screen](../research/lem-penultimate.md) uses additional conditions. These run modes classify graphs and marked orbits. See the [complete proof](../research/thm-four-exact.md) for the subsequent action tests.

## Read or compile the paper without rerunning research

The manuscript in `papers/problem4/main.tex` consolidates the exact
codimension-four and codimension-five results. Its mathematical supplement
is [the proof synthesis](../research/thm-dense-extrema.md#problem4-paper-synthesis), including completed
finite-domain coverage and the paper exclusion of the sole relaxation survivor.
Compiling the `article`-style manuscript (matching the previously
submitted arXiv paper) uses LaTeXmk and BibTeX. From the repository root:

```sh
mkdir -p build/paper
cp papers/problem4/main.tex papers/problem4/references.bib build/paper/
(cd build/paper && latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex)
```

The result is `build/paper/main.pdf`. LaTeXmk invokes BibTeX and the
required reruns automatically; figure generation uses TikZ and needs no
external image files. The proof computations remain separate from typesetting. The remaining commands in this document are optional research
computations for replication or further investigation. Several are expensive;
they are not prerequisites to editing or reviewing the paper.

## Research runtime

Run commands from the repository root. Python 3.10+ and a C++17 compiler are needed
for the documented tasks. `CXX=clang++` selects another compiler. The launcher uses
`-O3 -pthread` without `-DNDEBUG`, so the mathematical assertions remain active.

## First appearances

Use Python 3.10+ for the [finite formula](../research/thm-pair-flags.md#problem4-pair-flag-formula).
Arguments are the defect `m`, the difference `q=n-r` and the protected
cardinality `r`. The default mode requires a reachable image.
`arbitrary` permits any initial set under strong connectivity and
synchronization. `general` uses full-set avoidability of a marked
point as in Lemma 3. Without `--evaluate` the program prints the
reduced size and search ceiling. A reduced protected size of zero
selects the pure pair table, with the extra distinguished-point
test in the general mode.

```sh
python3 run.py script scripts/problem4/check_arrival_formula.py
python3 run.py script scripts/problem4/arrival_formula.py 6 43 1
python3 run.py script scripts/problem4/arrival_formula.py 6 39 1 --mode arbitrary
python3 run.py script scripts/problem4/arrival_formula.py 1 3 1 --evaluate
python3 run.py script scripts/problem4/arrival_formula.py 1 4 2 --mode general --evaluate
```

The reference evaluator enumerates labeled tables and maps for small
implementation checks. Use the size calculation alone at defect six.
The two defect-six size shortcuts use the earlier computer-assisted
defect-four and defect-five theorems. For Alex Strugacz's independent
19-state calculation, unpack his distribution and run `python3 verify.py`
in its `avoid-compress` directory with `CXX` set to a C++17 compiler.

## Uniform compression arguments

Use Python 3.10+ and the standard library for the
[independent controls](../research/calc-uniform-controls.md#problem4-uniform-controls).
Run each command from the repository root. The recursion check
also evaluates the same inputs with an empty reservoir.

```sh
python3 run.py script scripts/problem4/check_refill_recursion.py
python3 run.py script scripts/problem4/check_shortest_cuts.py
python3 run.py script scripts/problem4/check_fractional_occupancy.py
python3 run.py script scripts/problem4/check_fibre_budget.py
python3 run.py script scripts/problem4/check_matching_overlap.py
python3 run.py script scripts/problem4/check_rotation_entry.py
```

## Main tasks

| Command | Calculation | Inputs |
|---|---|---|
| `python3 run.py reset --cerny 12` | Exact shortest reset word by native subset BFS | Constructs Černý transitions from `n` |
| `python3 run.py eleven --threads 8` | Complete proof calculation for `(13,9,1)` | Rebuilds the lower witness, graph classifications, P6 reduction and both all-entrance flag domains |
| `python3 run.py open-point` | Exact lower witness at `(13,9,1)` | Rebuilds the two-block construction |
| `python3 run.py c7 --threads 8` | Complete C7 action/distance exclusion | Generates both action domains in the current run |
| `python3 run.py c7 --threads 8 --independent` | Same, plus small Python cross-check | Uses the freshly generated domain |
| `python3 run.py tau4 --threads 8` | Complete nine-core classification and exclusion of a cover-four P6 | Rebuilds graphs, compares independent letter/arrow enumerations, exhausts distances and connectivity |
| `python3 run.py families` | Reconstructs and checks the lower-construction scopes | Generates its own intermediate data |
| `python3 run.py upper` | Rebuilds all codimension-three upper-proof components | Python prototypes plus independent C++17 enumerators |

`families` and `upper` perform broader calculations and can take considerably
longer than the small examples. They are explicit research tasks, not automatic
checks on every edit. No stored inventories or remote assets are required for
these tasks.

`tau4` proves the necessary condition `tau(P6)=3` under codimension-four
compression length at least twelve. It does not settle `(13,9,1)`.
`tau4 --pair-cap 7` (also 8 or 9) rebuilds the same complete graph and action
classification and checks the corresponding later layer. See the precise
[compression hypotheses](../research/thm-four-late.md#problem4-four-cover-late-layers).
For the distance calculation alone, run `problem4_core_distances.cpp` through
`run.py script` with `--pair-cap 7 --pair-order reverse`; `forward` is the default.
The optional `scripts/problem4/upper_bound/problem4_core_distances_check.py` needs
`z3-solver` and checks the same finite distance/strong-connectivity relaxation
using a different algorithm; the main `tau4` command has no solver dependency.

`run.py` copies research sources to `build/work/<task>/` and runs them there.
Intermediate JSON needed by existing producer/checker pairs is created in that
copy, never committed. Binaries are under `build/bin/`. Delete `build/` to start
with a clean local computation.

## Small controls for the uniform paper proofs

These use only the Python standard library and explicit small domains.
They check the constructions and finite boundary cases; the proofs for
arbitrary parameters are in the linked research nodes.

~~~sh
python3 run.py script scripts/problem4/check_quadratic_exit_sparsification.py
python3 run.py script scripts/problem4/check_chain_rigidity.py
python3 run.py script scripts/problem4/check_full_cycle_extrema.py
python3 run.py script scripts/problem4/check_uniform_static_barrier.py
python3 run.py script scripts/problem4/check_protected_cover_saturation.py
python3 run.py script scripts/problem4/check_component_ranks.py
~~~

The quadratic control checks exact exit distances (including infinity), the
selected original alphabet, and the actual shortest witness words from the
observable basis. It includes protected and nonmaximum families, a 125-member
family of quadratic rank 61, and a synchronization-loss negative control.
The chain control checks all explicit compression words in its stated small
domain and compares avoid-or-compress distances after protected subdivision.
The full-cycle control checks the original ternary construction, the new
all-parameter binary construction, actual reaching/reset words, and explicit
residue-class pair routing in the noncoprime cases. It checks all S,A in the
complete three/four-state binary cycle domain and the antipodal-kernel bound.
The static-barrier control compares literal short-word safety with the graph
family at nine parameter choices, computes exact rational ranks, applies actual
reaching words, and checks the single-protected-column obstruction.
The protected-cover control checks all ordered binary DFAs on two/three states
and the restricted four-state cycle-plus-map family. It includes synchronizing
automata that are not strongly connected and effective codimensions 0, 1, 2.
It also checks the matching-saturated residual-graph refinement.
The component-rank control uses exact rational elimination on every labelled
graph through order five. For all 1252 nonisomorphic graphs through order seven,
install/build the official [nauty geng](https://pallini.di.uniroma1.it/) under
ignored `build/tools/`, then pass its absolute executable path:

~~~sh
python3 run.py script scripts/problem4/check_component_ranks.py --geng "$PWD/build/tools/nauty2_9_3/geng"
~~~

This checks the [component formulas and matching bounds](../research/lem-component-ranks.md#problem4-component-ranks-and-matching);
it is a complete small-graph control, not an exhaustive automaton search.
No inventory or output file is needed. These commands each complete in seconds;
run them sequentially because `run.py script` refreshes the shared manual copy.
See the [quadratic theorem](../research/thm-quadratic-exit.md#problem4-quadratic-exit-sparsification),
[chain rigidity](../research/lem-track-rigidity.md#problem4-signed-chain-rigidity),
[full-cycle formula](../research/thm-full-cycle.md#problem4-full-cycle-exact),
[rank obstruction](../research/fail-safe-rank.md#problem4-real-safe-family-rank-barrier), and
[protected-cover saturation](../research/thm-protected-cover.md#problem4-protected-cover-saturation).

<a id="codimension-three-independent-controls"></a>
## Codimension-three independent controls (PR #18)

The codimension-three paper proof uses trajectory rank and actual image
families. These four independent controls preserve shorter alternative
five-cycle and tight-layer arguments and the two type-7 four-cycle tests.
All use the Python standard library and leave the main proof unchanged.

```sh
python3 run.py script scripts/problem4/check_defect_three_tight_cores.py
python3 run.py script scripts/problem4/check_type6_single_exit_lemma.py
python3 run.py script scripts/problem4/check_type7_four_cycle_exit.py
python3 run.py script scripts/problem4/check_type7_two_cycle_exit.py
```

The five-cycle script checks all permutations and all rank-`n-1`
transformations with sole kernel pair 01 for n=6,7,8, without early-pair
filters. The type-7 controls separately test the four-cycle permutation
action and the inverse-pair-compatible two-cycle/V action. The tight-core
control checks the finite graph classification, not the arbitrary-n
exclusion. Mathematical arguments and precise scopes are in the
[independent defect-three lemmas](../research/lem-five-cycle-hole.md#problem4-defect-three-independent-lemmas).

## Earlier conditional sources

`scripts/problem4/experimental/tau2_third_pair_profiles.cpp --threads 4`
tests the restricted case where the third entrance is a core edge in the
nine earlier two-cover cores. By default it cross-checks two independent
map generators. Of 202 choices, 28 survive the relaxation, so the launcher
reports exit code 3. Singleton third entrances and the full exclusion lie
outside this exploratory computation.

Individual sources share `build/work/manual/`, so a generator can be followed by
its checker. Some older exploratory programs depend on outputs from other
programs: read their imports, CLI and the corresponding section of [the research map](../main.md), and run the
producer first. Historical run inventories and package-based replay tools have
been removed; the launcher does not recreate old logs or replay a sealed snapshot.

`check_native_policy.py` constructs its 857 small inputs afresh and compares the
native scorer with independent ordinary-set BFS; it does not pass by scanning
an empty directory of old reports.

Many `synthesize_*.py` prototypes need `z3-solver`. A few numerical probes need
NumPy. These optional tools are outside the standard-library entry points above.
Timeouts and unsatisfiable restricted prototypes need a separate completeness
argument before they can support a theorem.

## Native subset search

The standalone `scripts/native/subset_search.cpp` accepts text records on standard input:

```text
reset n alphabet_size
<one row of n zero-based transition targets per letter>

avoid n alphabet_size S_mask A_mask
<transition rows>
```

It outputs the shortest length (`-1` if no word exists), visited-subset count,
then zero-based letter indices. Multiple records can be passed together with
`--threads 8`; independent automata are distributed across worker threads and
answers remain in input order. Single-automaton BFS is sequential. This avoids
claiming a parallel speedup where the search has not been partitioned.

The dense search accepts at most 24 states and caps estimated concurrent BFS
memory at 512 MiB. Subset search still has an exponential worst case; switching
languages does not change that mathematical cost. C7 parallelizes disjoint
blocks of the literal distance-assignment domain without dropping assignments.

The Python engine in `scripts/automata/` remains useful as a small independent reference.
`python3 -m unittest discover -s scripts/tests -v` checks implementation behavior locally;
there is no CI or Lean verification requirement.
