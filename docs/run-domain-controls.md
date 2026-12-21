# Domain sampling, profiling and independent controls

[Running guide](RUNNING.md) · [Research map](../main.md)

For a bounded performance investigation, select evenly spaced domains after
sorting by canonical core and domain indices:

```sh
CERNY_PAIR_SAT_LIBRARY="$PWD/build/tools/cadical-3.0.1/build/libcadical.so" \
  python3 run.py script scripts/problem4/fifteen_low_cover_domains.cpp 5 10 14 --distances --letter-control --parallel-domains --quotient-sc --joint-sat --sample-domains 256 --profile-time
```

`--sample-domains N` selects at most N domains and prints `SAMPLE_COMPLETE`,
never a full-domain completion claim. `selected_dynamic` is the eligible count
before sampling; `TIMING domains` is the actual number checked. The selection
does not depend on worker scheduling. `wall_seconds` measures only the dynamic
phase, excluding graph classification and staging. The setup, generation,
independent-control and solve times sum elapsed time across workers and can
exceed wall time. Progress now also shows elapsed time and prints on a domain
completion after ten seconds without a scheduled progress update.

`--letter-control` pairs the two complete enumerations within each kernel and
incoming-set job. For that fixed job, each map is exactly an injection of the
ordered kernel blocks into the n outputs not reserved for auxiliary inputs.
Its mixed-radix permutation rank is a bijective identifier, accumulated during
assignment. The primary order produces strictly increasing ranks; the complete
target-first order is sorted and compared with it, including duplicate checks.
This compares exact full maps, not fingerprints. The shared deterministic square/signature/arrow
processing runs once. It was already the same code in the two separate passes;
equality of its full input sets implies equality of all its outputs.
`--separate-letter-control` retains two separate complete passes, including
repeated postprocessing, for a slower comparison. In paired mode the dynamic
`generate_seconds` includes both enumerations, and `control_seconds` is zero.

The optimized generator caches targets by incoming set and membership counts
by kernel, sorts each kernel once, and reuses action and recursion buffers.
The independent target-first generator retains its complete domain: adding a
source row splits each old membership column into bit-zero and bit-one parts.
Matching the bit-one counts determines the bit-zero counts for every old
nonzero column. For the old zero column, only the new bit-one part needs
equality; its remaining zero-column inequality follows from at most n kernel
blocks and exactly n available outputs. Point masks and population counts
implement these comparisons without scanning all 2^rows patterns per target.
These are exact enumeration changes, not additional mathematical exclusions.

The [partial-map budget proof](../research/lem-partial-budget.md#problem4-partial-map-joint-budget)
moves the existing first/last-layer test into both assignment searches.
Merged edges are fixed by the kernel; forced edges only accumulate. Cached
output-neighborhood masks update the latter without rescanning all input pairs.
The [partial-square cover test](../research/lem-four-action.md#problem4-partial-square-cover)
also removes impossible first-image targets as soon as their partial second
images violate independence or lose every possible incoming repair point.
The full cross-row identity matching still runs at complete maps. Auxiliary
maximum sources are subject only to their stated one-step condition.
`maps` now counts leaves reached after partial pruning; the budget-rejection
counter counts rejected partial extensions, not rejected complete maps. Earlier
raw map counts therefore need not match, while signatures and arrow unions must.

Use `--late-budget-control` instead of `--letter-control` for the slower oracle:
the primary generator prunes partial assignments, while the complete independent
target-first generator computes forced edges literally and applies the budget
only at complete maps. It also keeps square filtering at complete maps. It
compares every resulting signature and arrow union.
For rare large families, `--min-rows N` restricts the selected dynamic domain;
it never changes the full static-domain count. For example:

```sh
CERNY_PAIR_SAT_LIBRARY="$PWD/build/tools/cadical-3.0.1/build/libcadical.so" \
  python3 run.py script scripts/problem4/fifteen_low_cover_domains.cpp 5 10 14 --distances --late-budget-control --parallel-domains --quotient-sc --joint-sat --min-rows 13 --profile-time
python3 run.py script scripts/problem4/low_cover_actions.cpp --column-control
```

The thirteen-row restriction has 37 eligible domains, not 3206988. The column
refinement control independently compares against dense histograms on 1726001
cases, including every zero-column surplus in its stated finite range. SAT
conjunction sharing reuses only identical Boolean expressions; it leaves the
encoding relation unchanged. The existing 100686-case independent joint SAT
control also runs with this sharing enabled.

GCC profile-guided optimization was also compared using 256 training domains
and a different 1021-domain selection (only the first domain overlaps). Its
additional benefit was not reliable enough to make it a required build step.
The recommended build remains C++17/O3 with assertions; a local compiler
wrapper may add `-march=native -mtune=native`.
