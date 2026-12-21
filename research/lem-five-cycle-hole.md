---
id: L-FIVE-CYCLE-HOLE
status: proved
statement: "For a proper five-cycle vertex set C and D the triples complementary in C to its edges, let f be a permutation or a corank-one letter with unique collision pair a nonedge in C. If Cf escapes C, at least two holes H in D have Q∖((Q∖H)f) outside D."
requires: [D-AVOID-COMPRESS]
---

# Exits from the five-cycle and the tight-layer cores

[Route](main-low-defect.md) · Uses [D-AVOID-COMPRESS](def-avoid-compress.md)

<a id="problem4-defect-three-independent-lemmas"></a>

The main proof of the nine-step bound in codimension three uses trajectory rank, actual image families and common entry. This lemma and the [tight-layer lemma](lem-tight-core.md) from PR #18 give independent cross-checks by two different mechanisms. The [run guide](../docs/RUNNING.md#codimension-three-independent-controls) also describes the independent small-domain programs.

**Five-cycle hole lemma.** Let $C\subsetneq Q$ have five points and let $\mathcal D$ consist of the triples complementary in $C$ to the edges of a five-cycle. The kernel pair $\{0,1\}\subset C$ is a nonedge of the cycle. For an original letter $f$ that is a permutation or has corank one with sole nontrivial kernel fibre $\{0,1\}$, define the action on holes by $H\cdot f=Q\setminus((Q\setminus H)f)$. If $Cf\nsubseteq C$, at least two $H\in\mathcal D$ satisfy $H\cdot f\notin\mathcal D$.

*Proof.* When a permutation takes a core point outside, the three holes containing that point exit together. For corank one the same holds if a point of $C\setminus\{0,1\}$ leaves. Otherwise only the kernel image $c=0f=1f$ can leave. The unique hole containing both $0,1$ exits first. The other four images include at least three distinct triples, all containing the unique missing output $e$ and lying in a common four-set. Any four-set contains at most two triples complementary to cycle edges. Hence at least one other hole exits. This count makes no assumption that isolates are fixed.

In a strongly connected synchronizing automaton with every letter of one of these two forms, each hole in $\mathcal D$ has a first exit in at most four original letters. Otherwise a shortest five-step exit path would assign the five holes distinct distances $5,4,3,2,1$. Each letter could then give at most one immediate exit. The lemma would force every letter to preserve $C$, contradicting strong connectivity. This covers the five-cycle domains of type 2 mixing-B, type 3 mixing-T, type 6 closed-II and type 7 $C_T$. The projected actions provide an independent control.
