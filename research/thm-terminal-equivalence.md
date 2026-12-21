---
id: T-TERMINAL-EQUIVALENCE
status: computer-assisted
statement: "Existence of an alphabet satisfying the full terminal flag tests (TC6) is equivalent to F(17,13,4)=12 and to attaining 12 anywhere on the reachable q=13 defect-four strip."
requires: [T-FIRST-SPLIT, L-LABELLED-TERMINAL, L-EXPANDED-QUOTIENT, L-NEUTRAL-LIFT, T-THIRTEEN-UPPER]
---

# Terminal existence and twelve-step realizability

[Route](main-entrances.md) · Uses [T-FIRST-SPLIT](thm-first-split.md), [L-LABELLED-TERMINAL](lem-labelled-terminal.md), [L-EXPANDED-QUOTIENT](lem-expanded-quotient.md), [L-NEUTRAL-LIFT](lem-neutral-lift.md), [T-THIRTEEN-UPPER](thm-thirteen-upper.md)

<a id="problem4-terminal-original-class-equivalence"></a>

**Paper-based reduction.** Now, add the reachability of (RQ1)–(RQ2) to the exhaustive search over the complete alphabet.
For the selected set of letters Γ, let C denote all reachable quotient states that can be obtained starting from (U,0).
If the target (T0,0) is not in C, any extended alphabet that can reach the target must contain a g such that a state in some C, under the action of g, has a legal successor that lies outside of C. Otherwise, C will still be closed with respect to the entire extended alphabet, and the target will never be reachable.

Therefore, these “letters that leave the current reachable set” can be considered as another mandatory branch; if none of the remaining letters undergo such transitions, the entire branch should be excluded. The closure process terminates after at most 1578 quotient states are considered, and no upper limit on the word length is imposed. Similar to (TC5), all actual members are used, rather than a single representative from each behavior equivalence class. Since reachability is monotonic with respect to the addition of letters, the reduction based on short-word behavior equivalence classes remains complete.

Among the twenty-five P3 kernels, σ=2, 3, 4, … ,11 and the eleven safe layers, in all of which no additional growth is allowed in the necessary flag fields, consider a terminal alphabet that simultaneously satisfies the following conditions:

1. The state graph is strongly connected, providing all the possible directions for the image over the original alphabet and the corresponding short-pair distances.
2. For certain T0∈T11 and S0=T0∪{a}, all words with a length of at most eleven are safe;
3. It is possible to avoid a, that is, (TC4), from the set of all states.
4. The extended model of r*=4 can reach T0∪A* from the full set of states, and this is determined according to the occupancy conditions of (RQ1)–(RQ2) and the criteria for (PSC10a).

Then there is a strict equivalence.

$$
\boxed{\text{ the full flag domain above admits such a terminal alphabet }
\iff F(17,13,4)=12
\iff \exists r\ge1:\ F(r+13,r+9,r)=12.}
\tag{TC6}
$$

**Forward direction.** The current single-letter generator ensures that the image of a does not collide with any externally provided images, and that a has a pre-image.
The conditions 1 and 3 allow the use of synchronization arguments for alternative protected states; when extended to four protected states, strongly connectedness and synchronization are ensured. Condition 4 demonstrates that the thirteen target initial states are reachable. A direct correspondence can be established with condition 2, which leads to ac≥12; the already proven upper bound of q=13 then provides ac≤12. As a result, seventeen state instances of the original problem are obtained.
In this direction, it is not necessary to assume conversely that the fourteen-state base model has synchronization or that S0 is reachable.

**Reverse direction.** Starting from any twelve-step instance of the original problem, (S1.2) provides J=1 and a unique external initial entrance, thus allowing it to be reduced to some already covered fourteen-state flag and the actual alphabet, satisfying conditions 1 and 2.
The condition 3 for avoiding all states for the first time is given. For each original arrival word, the number of missing protected states is recorded based on the prefix h≤4:
The selection of the exit occupied by the original letter e can be achieved in the four-protected-state model; the only exceptions are h=4 and e=1.
(PSC10a) It is proved that this exception is a quotient cyclic group that can be replaced by identical letters; the remaining steps maintain the external image in (RQ2) and h, ultimately leading to (T0,0), thus satisfying condition 4 as well.
This represents the complete reconstruction of the word lift after contraction at a single protected state, rather than inferring from the unknown reachability of the contracted model. The final equivalence is derived from the enhanced versions of (PSC11) and J=1.

`--terminal-reachable` Implement the aforementioned four combined searches, including all previous checks at the last layer.
It allows searches to be performed on alphabets of any size, and there is no need to modify them to binary domains in order to pass the existing checks.
A positive output still requires saving and independently checking the actual transformation rows and reaching word. A negative output excludes only completed cores and split layers. Until every domain is covered, (TC6) alone cannot yield the final upper bound eleven.

The reachable closure of C++ can also be independently compared with the ordinary subset BFS on the 64 seventeen-state complete transition domains, and then checked one by one against the reachability of the eighteen-state extended model. The quotient state domains for the two different protection levels are the same; in the version with four protected states, only the permutation cycle that occupies the exit when h=4 is removed is deleted, so the independent sets in both cases are exactly identical.
The comparison uses only canonical expanded letters and adjacent transpositions of protected points. Since these transpositions generate every protected permutation, their transformation semigroup contains every letter obtained by independent input and output permutations. Ordinary subset reachability agrees with the fully expanded alphabet.
The four conditions were verified for each individual alphabet in all 64 pools of the six-letter control set. Both when short-word behavior reduction was enabled and disabled, the results were consistent with those obtained through joint searches; moreover, the control examples included both positive and negative cases.
What is being compared here are the actual subsets of 17 or 18 states, rather than recalculating the same quotient transition formula.

```sh
python3 run.py script scripts/problem4/upper_bound/slack_one_initial_flags.cpp --pairs --delay-cut --ranks --arrival --all-late-splits --depth 11 --terminal-reachable --controls-only
```

## Verification sources

- [slack_one_initial_flags.cpp](../scripts/problem4/upper_bound/slack_one_initial_flags.cpp)
