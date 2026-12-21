---
id: T-SATURATION-TRANSFER
status: proved
statement: "For a synchronizing DFA with letter corank ≤c, c≥1, attaining rt=⌈(n−1)/c⌉, every shortest reset uses only singular letters and supplies a cost-one policy at every step. Adding permutations preserves this threshold and all shortest words."
requires: [L-FIRST-DROP]
---

# Rank-loss saturation preserves optimal histories under permutation augmentation

[Route](main-history.md) · Uses [L-FIRST-DROP](lem-first-drop.md)

<a id="direct-attack-optimal-saturation-transfer"></a>
<a id="direct-attack-optimal-saturation-transfer--rank-loss-saturation-preserves-optimal-histories-under-permutation-augmentation"></a>

Date: 2026-10-01. The general transfer and cut-gap lemmas are
**PROVED (paper)**. The particular low-dimensional inputs are
**COMPUTATIONALLY VERIFIED at n7 and n15 ONLY**. There is no arbitrary-d
construction, **FORMALLY VERIFIED** result or general Cerny proof.
Priority is **OPEN**; elementary rank inequalities are not claimed novel.

Subsequent [Every optimal history can have only logarithmic dimension](thm-optimal-logarithmic-history.md#direct-attack-all-optimal-log-counter-history) supplies a DIFFERENT
explicit all-d unit/carry family and refutes every optimized positive
linear coefficient, even with Eulerian simple complete reachability.
The finite inputs and general transfer/slack lemmas here remain valid.
Earlier arbitrary-d/positive-fraction OPEN labels below are superseded;
expensive-phase tradeoffs remain OPEN.

<a id="direct-attack-optimal-saturation-transfer--general-rank-bound-and-a-transfer-theorem"></a>
## General rank bound and a transfer theorem

For a transformation f define its corank c(f)=n-|Qf|. For EVERY subset
S, |Sf|>=|S|-c(f). Thus a reset word w must pay total corank at least
n-1. If every original letter has corank at most c>=1, the reset
threshold is at least

    L0=ceil((n-1)/c).

**PROVED.** Suppose a reset word of length L0 exists. Adjoining ANY
additional ORIGINAL permutation letters preserves the reset threshold
AND the entire collection of shortest ORIGINAL reset words. Indeed a
word of length at most L0 containing one added permutation has at most
L0-1 positive-corank positions, and can lose at most c(L0-1)<n-1
points. It cannot reset. A shorter word consisting of old letters is
also excluded by the same lower bound. Every shortest word is therefore
an old shortest word, with identical labeled indices, image histories,
full inverse histories and their exact dimensions.

Every shortest word at this lower bound strictly reduces its current
image at EACH step. A neutral step would leave only L0-1 possibly
reducing steps, with the same insufficient corank budget. Every forward
prefix image is actual; reading these strict drops backwards yields a
compatible actual-image chain of ORIGINAL one-letter phases. Each such
phase has exact e=1, because a zero-letter word cannot transport a
strictly larger set into a smaller one. Consequently P=rt=L0. This
argument proves existence of an optimal policy; it does not identify
EVERY optimal policy when c>1 and there is rounded corank slack.

This hypothesis is lower-bound attainment, not a way of asserting that
an arbitrary DFA attains that bound. In particular it does not imply
an unrestricted quadratic reset construction.
