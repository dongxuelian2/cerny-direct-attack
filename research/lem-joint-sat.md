---
id: L-JOINT-SAT
status: proved
statement: "On a fixed signature domain the joint SAT encoding is feasible iff some consistent assignment of row-exit and pair distances has a supplying letter pool satisfying the encoded constraints."
requires: [T-DESCENDING-ROWS, L-KERNEL-BUDGET]
---

# Joint finite decision for row and pair distances

[Route](main-five.md) · Uses [T-DESCENDING-ROWS](thm-descending-rows.md), [L-KERNEL-BUDGET](lem-kernel-budget.md)

<a id="problem4-joint-row-pair-sat"></a>
The original program exhaustively searches for the exit distances for each individual case, and then for each pair of assigned solution points SAT, `--joint-sat`, it simultaneously considers the row distances d_i∈{1, … ,r} and the point pair distances δ_e∈{1, … ,h} within the same formula. r represents the corank of the entire row; when the descending space boundary is not enabled, the number of rows is used in place of r. Each signature contains a variable that “gets selected into the letter pool”. By merging suppliers based on the same row transitions, point pair transitions, and state arrows, the set of variables obtained is precisely the disjunction of the supplier letter variables. As a result, each selected letter satisfies two distance inequalities; each row and point pair has a supplier that enables the equality holds Bellman; all h point pair layers are non-empty, and at least one row distance ≥ meets the specified slow exit threshold R.

The rank bounds of the descending safe family are also directly encoded: for each layer j, no independent row subset of any size r−j+1 can satisfy all the conditions of d_i>j; when j<R is considered, there must exist an independent row subset of some size R−j that satisfies all the conditions of d_i>j. This is equivalent to the rank bounds ≤r−j and ≥R−j of the safe family, respectively, and it does not merely check the number of rows in the safe family. The independent subsets are derived from the original exact rank table and have not been converted to binary domain ranks.

The exit conditions for truly naming the core can be strengthened to require that W∪{*} the quotient graph be strongly connected, and * all the common unnamed points be identified. Each selected signature must simultaneously provide both W→* and *→W, which are actual single-step arrows; at most |W| steps are required to fully establish the reachability from * to *.
This arrow in the composite necessary quotient graph does not consider anonymous common states as actually definite states.
Arrows under the same signature still satisfy the safety relaxation condition. Previously, only results involving the exit of the kernel were considered valid;
No stronger conditions were reversed to those that had already been used in previous runs.

**Integrity and output semantics.** The distance and signature selection of the actual automaton satisfy the above formula.
From any model, take all compatible signatures and recompute both Bellman equations, rank-tail bounds and strong connectivity of the quotient. This gives equivalence to existence in the corresponding finite necessary domain. When growth of the reachable union is enabled, check it separately on the maximal compatible pool of the model. On failure block exactly that row–pair distance vector and solve again until UNSAT or a passing model.

This mode of judgment**whether it exists or not** Once a necessary model is found, SAT is returned without exhaustive enumeration of all possible models. `joint=1` indicates that there is at least one necessary model in this domain; it should not be confused with the total number of distance vectors. SAT has nothing to do with the construction of automata or matchings. Only when UNSAT is returned properly can it be confirmed that this finite necessary domain has been completely ruled out. If the program is unknown, interrupted, or only processes a partial input, an upper bound for the entire domain cannot be determined.

**Completed independent finite control.** For the 128 one-row, two-pair abstract signatures, choose any two allowing repetition. With connectivity off, exit only, or full quotient strong connectivity, the 24,768 cases all agree under direct distance enumeration, fixed-row SAT and joint feasibility.
For the explicit families with 36 two-row signatures and 256 three-row signatures, choose any two under the same three connectivity modes. Directly enumerate every allowed row–pair distance. Joint SAT agrees in all 100,686 cases, of which 8,240 are feasible. These families have independent rows and two pair layers. The general equivalence for arbitrary row rank and signature count follows from the encoding proof.
An additional model predicate that always rejects the first ten positive examples was also used to confirm that the blocking effect would continue up to UNSAT.

In the ten-state Černý mode, actual positive control is in effect. The six combined vectors from the original method are still retained under the constraints of the complete short-pair graph, and the combined pattern results in SAT. This presence indicator is correctly identified and does not misreport as “six models”.
For the generation of twelve-state positive controls with an additional auxiliary maximum source and two binary letter combinations, see the previous section.

**Target coordinate capacity.** Each source contains all auxiliary inputs, and all of these mandatory outputs must be present in each target. The generator first removes targets that omit these mandatory outputs, and then reassigns the 64 -bit target coordinates; this ensures that impossible targets are accurately removed, and that there is no truncation of inputs or incomplete searches.
For all early-layer graphs of type 4658, the total number of names ≤11, and all sets that can be entered according to the original entrance budget, as well as additional larger auxiliary maximum targets, carefully verify the following 4390434 inputs: the maximum number in the original target list is 84; after removing impossible targets, the maximum number remains 42; and all these values are less than 64. This check ensures that the input data forms a superset of what can be produced, and it also indicates that the failure to assert old 64 targets cannot be regarded as a mathematical exclusion.
