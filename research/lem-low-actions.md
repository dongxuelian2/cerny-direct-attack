---
id: L-LOW-ACTIONS
status: proved
statement: "Given a named P₈ domain with b≤10 core or persistently omitted states and letter corank ≤2, any admissible one-letter action reduces to b+k inputs and outputs with k≤b−3, allowing one missing auxiliary output."
requires: [L-PEELING, L-ITERATED-RANK]
---

# Realizing single letters on a finite named domain

[Route](main-four.md) · Uses [L-PEELING](lem-peeling.md), [L-ITERATED-RANK](lem-iterated-rank.md)

**Later result.** The [exact codimension-four theorem](thm-four-exact.md) gives the final bound. The reduction below has its own hypotheses.

<a id="problem4-low-cover-all-actions"></a>

**Analytic proof of paper-based integrity.** Fix one of the 1988 above domains, let V be a non-isolated core, Z be an isolated vertex that is continuously omitted, and W=V∪Z, b=|W|≤10; each state of J₀=Q\W belongs to every member of D. The corank of each actual letter is at most two, and all non-trivial core blocks are clusters on the P₈ kernel; all isolated vertex inputs are single-point core blocks. Here, the conclusion regarding the corank of [Short-pair peeling and rank transitivity](lem-peeling.md#problem4-problem4-short-pair-peeling) is still applicable.

Let a letter be used to send the k inputs of J₀ to W. Since each image of D belongs to ℱ₈, and each part of W contains at most N−3+|Z|=b−3 points, it follows that k≤b−3≤7.
The remaining J₀ inputs act as injections into J₀. After removing these inputs and their corresponding outputs, the entire relevant single-step operation can be represented using b+k inputs and b+k outputs. The auxiliary labels for inputs and outputs can be renamed separately; however, the labels for all states within W remain fixed.

Different from the private leaf branch at position 9, here**It is allowed that an auxiliary output be absent throughout the entire image.**.
Because for ℱ₈ members, at most one isolated vertex of P₈ is omitted, resulting in at most one missing auxiliary output; however, in the case of |ℳ|=2, all D images may consist of two different tight cores with the same isolated vertex gap, and their row rank being two does not violate the rank bound for four-dimensional source rows with a corank of two. Therefore, the pruning rule that “all auxiliary outputs are supplied” cannot be applied in this case. Exactly k or k−1 auxiliary outputs are supplied by the kernel block in W; in the case of k=0, there are no auxiliary outputs at all. The omitted named isolated vertex outputs are also directly allowed by the same target family.

The complete set of permitted target families is as follows: for each kernel, the independent set in graph (N−4)- is augmented by all named and auxiliary isolated vertices.
Or, for each tight core, attach all these isolated vertices except one to its independent set. Attach all auxiliary inputs to the source D rows. Divide the kernels into groups, ensure that the auxiliary inputs and the corresponding W images are distinct, and ensure that the outputs of the kernel blocks are also distinct and fully assigned values. Then verify the actual images of each source row to ensure that all actual letters are covered. If J₀ is empty, force the assignment of k=0.
If J₀ is non-empty, allowing all k≤b−3 values and some k values to be greater than the actual |J₀| value will only widen the necessary domain.

The independent generator of `low_cover_actions.cpp`, on the other hand, first selects all possible combinations of target rows for each source row, and then matches them with the member columns. It ensures that every non-zero target column is covered; zero target columns can be omitted.
Any unused auxiliary outputs are uniformly grouped under the last label. The signature only records the single-step image of D, or the eight distance conditions that must be satisfied when EXIT and P₈ are used as edge images or non-edge projections into P₈, as well as the output arrows for each point in W. All outputs from J₀ are combined in the arrows as “outside W ”. This indicates that no composition is performed, and different named isolated vertices in D will never interchange their identities.

**Necessary conditions for common distance and strongly connectedness.** The shortest exit distance for each member of D falls within the range of 1, … ,|D|; all non-empty layers are consecutive, and there exists at least one distance that belongs to ≥4. Otherwise, the original S can be compressed within at most twelve steps. The distance between each pair of points falls within the range of 1, … ,8, and all eight layers are present. Each retained letter must satisfy both types of one-step distance inequalities; moreover, the same compatible set of letters must provide the shortest path for descending in each row and between each pair of points.
If J₀ is non-empty, then W is a proper subset, and the union of all actual arrows in the pool must ensure that each point W can leave W; otherwise, strongly connectedness is not satisfied. If J₀ is empty,**This exit filter must not be used.** Because at this point W=Q. In the latter case, the program retains all common distance vectors and does not consider it a contradiction to close the entire state set.

The positive control directly reconstructs the independent set of the eight-state Černý automaton P₆ and all four points in graph P₇.
Their common safe family consists of five rows; the signatures of the two actual letters, as well as the arrows indicating state transitions, all lie within the generation domain.
Both generators give 908 canonical maps and 600 signatures. The test with exit target three and pair layer six leaves three joint distance vectors. Since W=Q for this positive control, the W-exit filter does not apply. This control and one candidate domain with two persistently omitted labels passed ASan and UBSan.

```sh
python3 run.py script scripts/problem4/low_cover_actions.cpp --positive
python3 run.py script scripts/problem4/low_cover_actions.cpp 0 1988 4 --control --actions
```

The numbers in the second command represent, in sequence, the starting domain number, the number of consecutive domains, and the number of threads. For shorter intervals, `PARTIAL` is explicitly printed; if only letters are generated without specifying `--actions`, common-distance exclusion is not performed.

## Verification sources

- [low_cover_actions.cpp](../scripts/problem4/low_cover_actions.cpp)
