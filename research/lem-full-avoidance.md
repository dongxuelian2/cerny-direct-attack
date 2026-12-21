---
id: L-FULL-AVOIDANCE
status: proved
statement: "A necessary condition for a one-mark contraction arising from a strongly connected synchronizing instance is a word omitting the mark from Q, even if the contracted model itself fails to synchronize."
requires: [T-SYNC-COLLAPSE]
---

# Full-state avoidance as a restriction on the candidate alphabet

[Route](main-entrances.md) · Uses [T-SYNC-COLLAPSE](thm-sync-collapse.md)

<a id="problem4-full-state-avoidance-cut"></a>

**Analytic necessary conditions and a complete finite algorithm.** The synchronization and strongly connected properties of the original problem ensure that w exists, which causes Qw to omit some protected states: first perform synchronization, and then follow the strongly connected path outside the protected set.
It has been proven that the word-for-word correspondence used in [Synchronization-preserving contraction proof](thm-sync-collapse.md#problem4-synchronizing-slack-collapse) ensures that even when a smaller contraction model of the protected state is adopted, the initial avoidance of the entire state set is still maintained. This proof does not depend on the synchronization properties of the contraction model itself, since the external portion T before the initial avoidance can be of any size. Therefore, the fourteen-state single-protected-state candidates discussed in this section must satisfy

$$
\exists w:\quad a\notin Qw.
\tag{TC4}
$$

The short-word safety of (TC4) and S is not the same concept; strongly connectedness alone is also insufficient to derive it.
It imposes additional existence constraints on the candidate alphabet that are independent of word length truncation.

For the selected set of actual letters Γ, let

$$
\mathcal C_\Gamma=\{w^{-1}(\{a\}):w\in\Gamma^*\}.
$$

This is a finite family of sets obtained by taking the closure of the pre-image operation on all letters, starting from {a}.
(TC4) holds if and only if ∅∈CΓ. If ∅ is not included, then for any extended alphabet Γ∪Δ that satisfies (TC4), there must exist g∈Δ and X∈CΓ such that g⁻¹(X)∉CΓ holds.
Otherwise, if each newly added letter also remains CΓ, the preimage closure of the entire extended alphabet would still not contain the empty set, which is a contradiction.
Therefore, the condition of “selection of new letters” becomes necessary.

$$
\Delta\cap\{g:\exists X\in\mathcal C_\Gamma,
\ g^{-1}(X)\notin\mathcal C_\Gamma\}\ne\varnothing.
\tag{TC5}
$$

This condition holds for any number of states and any finite alphabet. The closure contains at most 2^n sets;
Reaching the empty set establishes avoidance from Q. Failure can be concluded only after processing the entire closure.
It is not possible to find a substitute word within a fixed word length that can avoid reaching an unavoidable conclusion.

Implement (TC4)–(TC5) in the search across the entire alphabet for `--terminal-avoidance`.
When the selected letters meet all the conditions of availability and strongly connectedness, if it is still not possible to avoid a from Q, then continue to branch out with all the remaining letters that can break the current closure. If no such letters exist, then discard the entire branch.
At least one of these feasible expansions is chosen for each case, so this branch still covers alphabets of all sizes.

The equivalence reduction for finite-time domain behavior can still be used, but when applying CΓ and performing the check (TC5), it is necessary to consider each selected equivalence class.**all actual members** They cannot be represented solely by short words. The reason is that such reductions only ensure equivalence in behavior within the established safe time domain; they may not necessarily be equivalent when considering longer sequences of words.
Expanding a real and feasible alphabet to include all its behavior equivalence classes still ensures the safety of short words and does not destroy any existing words that avoid all states. Therefore, this search method based on entire equivalence classes maintains completeness.

Use 2187 three-state (f,g,a) instances for independent control. Compare the reverse closure determination with the forward subset search starting from Q, and verify that (TC5) holds true for each avoidable expansion.
For the six-letter control family on fourteen states, a further test exhausts all 64 pools and all their subalphabets. With behavioral folding on and off, the two implementations agree on simultaneous feasibility of short-word safety, strong connectivity, supply and avoidance from Q. The positive control consists of a full cycle and a unit merger.
Negative control implies that it is a strongly connected pure permutation alphabet, and it is unable to avoid any state from Q.

```sh
python3 run.py script scripts/problem4/upper_bound/slack_one_initial_flags.cpp --pairs --delay-cut --ranks --arrival --all-late-splits --depth 11 --terminal-avoidance --controls-only
```

These are the newly added necessary conditions and their implementation controls for the last-layer algorithm; they do not represent a complete exclusion of q=13.
The previously running `--terminal-mixed` and `--terminal-alphabets` domains did not have this new option enabled; their negative results remain valid, while positive results still require (TC4) or more stringent checks.

For the completed σ=2 and core 10 (with edges 01, 02, 34 ), the eleven-layer binary check still retains 72 flags. This non-empty result avoids the need for joint computation over the complete alphabet and all states of the same core, rather than being interpreted as a twelve-step lower bound. In single-threaded mode, `--terminal-example` prints the first true alphabet and initial set that satisfy the specified conditions for the last layer, facilitating subsequent independent checks of synchronization and reachability.
It only controls the terminal output and does not alter the search domain.

```sh
python3 run.py script scripts/problem4/upper_bound/slack_one_initial_flags.cpp --pairs --delay-cut --ranks --arrival --split-layer 2 --depth 11 --terminal-avoidance --terminal-example --core 10 --threads 1
```

The complete computation using this single-core approach has now been completed, taking a total of 664.262 seconds. Among the 39 flags that initially passed the preliminary screenings based on rank and other criteria, 11 flags were retained after the three-layer common-distance check; 72 flags were retained at the tenth layer.
In the eleventh layer, there are 16128 preliminary screening options in total, resulting in 520 letter projections that pass the power-check criterion. However, after jointly checking the complete alphabet with the flags and distance vectors obtained from avoiding all states, all these values turn out to be zero.
Therefore, the entire necessary domain of σ=2 and the kernel 10 is excluded. Upon checking with the weaker binary criterion, 72 remaining flag bits at the last layer are identified; since no further conditional elimination was performed, it is not possible to attribute the zeroing out phenomenon solely to (TC4).
The binary checks for σ=3 and the kernel 10 also retain 72 last-layer flags, but this does not prove that the two domains are identical.
The independent completion of the processes involving its complete alphabet and full-state avoidance operations took 827.357 seconds, and the count also returned to zero at the 16128 -th preliminary screening selection in the eleventh layer. The counting methods for the first three to seventh layers differ; from the eighth layer onward, the counting procedure is consistent with σ=2. The two independent and complete runs jointly eliminated all candidates for these two split layers at the tight core 10, and there was no direct proof that their counts were identical, thus justifying their combination.

## Verification sources

- [slack_one_initial_flags.cpp](../scripts/problem4/upper_bound/slack_one_initial_flags.cpp)
