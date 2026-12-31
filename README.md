# Černý conjecture and synchronizing automata

Start with **[the research map](main.md)**. It links each question to the current bound, proof routes, counterexamples and open steps. Each result in [research/](research/) has a stable ID and a short statement with its assumptions.

- [Reset time](research/main-reset.md). [Kernel averaging](research/thm-one-ninth.md) gives $\limsup R_n/n^3<1/9$ for arbitrary finite alphabets. The [draft bound below 0.111](research/thm-five-doublings.md) and the [fixed-cycle power saving draft](research/thm-few-cycles.md) await independent review. The [finite rank estimate](research/thm-finite-rank-loss.md) and [separation of rank densities](research/cor-separated-densities.md) apply at arbitrary diameter. See [rank loss and fibre capacity](research/main-rank-ratios.md) and [pair orbits](research/main-pair-orbits.md). For strongly connected sequences with $\limsup\log_n\Delta<1/10$ the [diameter estimate](research/thm-diameter-coefficients.md) gives $\limsup\operatorname{rt}/n^3\le7/128$. The [square conjecture](research/conj-cerny.md) and [uniform subcubic target](research/main-subcubic.md) remain open.
- [Avoid or compress](research/main-problem4.md). Both alphabet conventions are settled through codimension five. At codimension six the first unsettled unrestricted case is $q=n-|A|=18$. The [binary strip at $q=18$](research/thm-strugacz-strip.md) has value 17.
- [Anchors](research/main-anchors.md). The distance for consecutive observed states of the Černý automaton has an analytic formula. [The language of optimal words](research/main-anchor-language.md) has its own threshold.

## Subcubic reset time and minimal alphabets

| Question | Where to start |
|---|---|
| Which letter restrictions suffice? | [Subcubic map](research/main-subcubic.md) · [Inverse images for defect at most two](drafts/pr-43.md#11-counting-inverse-images-instead-of-recovering-a-vector) (draft) · [Transitive permutation letters](research/thm-local-returns.md) |
| How many letters can be indispensable? | [Deletion graphs](research/main-deletion.md) · [Linear bound](research/thm-cut-alphabet.md) · [Finite checks](research/index-deletion.md#finite-checks) |
| What remains open for arbitrary alphabets? | [Research handoff](HANDOFF.md) · [Two rank scales](drafts/pr-45.md#461-the-intermediate-density) (draft) · [Earlier arguments](research/index-subcubic-drafts.md) |

## Manuscripts and verification

| Manuscript | Research companion |
|---|---|
| [Problem 4](papers/problem4/main.tex) · [PDF](papers/problem4/main.pdf) | [Proof scope and finite coverage](research/thm-dense-extrema.md) |
| [Reset threshold](papers/reset-bound/main.tex) | [Manuscript coefficient (M8)](research/thm-mixing-coefficient.md) and [the later improvement (R8)](research/thm-reachable-coefficient.md) |
| [Anchor quotients](papers/anchors/main.tex) | [Contiguous-window proof](research/thm-anchor-distance.md) |
| [Figure 3](papers/figure3/README.md) | [Marked-state and full reset costs](research/main-marked.md) |

Run from the repository root with Python 3.10+ and a C++17 compiler. Keep assertions enabled. The [running guide](docs/RUNNING.md) lists the computational scope and larger runs. Compiling papers is independent of enumeration.

```sh
python3 -m unittest discover -s scripts/tests
python3 run.py upper
python3 run.py open-point
python3 run.py script scripts/problem4/check_paper_rank_reductions.py
python3 run.py script scripts/problem4/check_type6_single_exit_lemma.py
python3 run.py script scripts/direct_attack/check_mixing_bound.py
python3 run.py script scripts/direct_attack/check_kernel_bound.py
python3 run.py script scripts/direct_attack/check_count_transport.py
```

[Research programs](scripts/) and [Lean sources](formal/) have distinct coverage. Temporary outputs belong in `build/`. The code uses the [MIT license](LICENSE).

## Contributing

Read [AGENTS.md](AGENTS.md) and use [one draft per research PR](drafts/README.md). [HANDOFF.md](HANDOFF.md) focuses on the subcubic problem. [Integration notes](docs/integration.md) record the branches and proof corrections incorporated in this layout. Legacy bookmarks remain available in [PROOF.md](PROOF.md) and [global/PROOF.md](global/PROOF.md).
