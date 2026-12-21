# Protected entrances and the complete thirteen-state calculation

[Running guide](RUNNING.md) · [Research map](../main.md)

`problem4_p3_shapes.py` checks the thirteen two-cover and twelve three-cover
cores of P3. `problem4_p2_rank.cpp` checks the row-rank bound for maximum
independent sets on graphs with at most four edges and cover number three.
It tests the five-edge counterexample C5. This is a graph enumeration.
See [second-layer coverage at q=13](../research/thm-thirteen-upper.md#problem4-q13-second-layer).

`problem4_p3_entry.cpp` excludes the three remaining five-vertex cores for a
three-point protected entrance. The default runs two letter enumerations and
two distance algorithms. The [three-point entrance theorem](../research/thm-first-entrance.md#problem4-three-entrance-p3-reduction)
explains the reduction. The program runs without a solver or saved certificates.

Use `--two-three` for the three-cover branch with first and second entrances
of sizes two and three. It reconstructs four complete cores and rules out the
sole combination surviving the coarse test by retaining the identity of the
common protected point. Independent checks of all maps and distances run by
default, with up to four disjoint domains in parallel (about seven seconds
in the original run). The [three-point second entrance theorem](../research/thm-second-entrance.md#problem4-second-entrance-three-reduction)
settles the two-cover branch analytically.

Use `--overlap-two-two` for the three-cover branch with intersecting two-point
entrances. It covers all 86 ordered core choices, each independently schedulable.
The defaults include an independent input-by-input generator and a full
Cartesian-product/BFS comparison of distances (about four seconds on four
threads, excluding compilation). Here `--core 1` through `--core 11` use
the original three-cover numbering. Earlier modes retain zero-based local
indices. See [intersecting entrances](../research/thm-overlap-cut.md#problem4-small-entrance-overlap).

## Complete thirteen-state calculation

The authoritative fixed-parameter calculation is:

```sh
python3 run.py eleven --threads 8
```

It uses at most 32 worker threads per C++ search, assigned to disjoint flag
or graph domains. It runs the native subset lower check, an independent literal
word tree, peeling controls, both P3 graph classifications, the full `tau4`
reduction, and these two complete entrance searches:

```sh
python3 run.py script scripts/problem4/upper_bound/full_fiber_flags.cpp --all-entrances --quotient --threads 8
python3 run.py script scripts/problem4/upper_bound/full_fiber_flags.cpp --all-entrances --tau3 --quotient --threads 8
```

`--all-entrances` includes every initial B,C clique of size one to three,
whether disjoint or overlapping, and every third clique or fresh isolated
singleton. The two-cover domain includes all thirteen cores; the three-cover
domain includes all twelve, including K4 (ID 100). Later fibers have no size
cutoff. `--quotient` acts on the whole ordered flag under core automorphisms.
The mathematical reduction and actual full counts are in
[the exact-value verification](../research/thm-eleven-audit.md#problem4-eleven-audit).

Every letter domain is regenerated with two distinct enumerators. Exact integer
and modular ranks, reverse pair distances and two connectivity checks agree.
Whole-alphabet short words are exhaustively checked; no alphabet-size bound is
used. Folded and raw small-alphabet searches are checked against explicit word
trees on 512 pools, including noncommuting examples and distance restrictions.
An additional three-letter control requires the mixed-word check beyond pairs.

The default mode and `--sizes 1 1`, `1 2`, `2 1`, `2 2` retain the previous
restricted investigations. `--tau3-disjoint` is the old spelling of `--tau3`.
Those modes do not replace the all-entrance commands above. `--core ID` and
`--depth k` restrict the search, so their completion alone is not global
completion. Two-cover IDs are 0–12 and three-cover IDs are 100–111; ID 100
requires `--all-entrances`. `--flag` takes eleven masks B through the eleventh
fiber, with unused trailing entries zero, plus `--core`.

Default depth is eleven; all complete searches reject by depth ten or earlier.
A `COMPLETE` line confirms that the requested domain was actually exhausted.
Retained relaxation vectors cause exit three and an error from the launcher;
they are not DFA witnesses. Counts are printed to the terminal, generated
intermediates stay under `build/`, and no saved inventory is read.
