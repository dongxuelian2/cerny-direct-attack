---
id: L-FOUR-ACTION
status: proved
statement: "In the two-step domain test the same isolated-state identities must serve both steps. Every actual first image of a P₉-independent s-set is a P₈-independent s-set and every second image is P₇-independent of size s."
requires: [L-COMMON-DOMAIN, L-SHORT-HOLES]
---

# Two-sided quotient graphs and two steps with named isolates

[Route](main-four.md) · Uses [L-COMMON-DOMAIN](lem-common-domain.md), [L-SHORT-HOLES](lem-short-holes.md)

**Later result.** The [exact codimension-four theorem](thm-four-exact.md) gives the final bound. The reduction below has its own hypotheses.

<a id="problem4-twelve-actual-two-step"></a>

**Paper-based necessary conditions and finite field control; applicable to the twelve-step candidate approach.** Continue to use G=P₇ and D as the maximal set family of P₉, and W=V(G)∪Z as the non-empty set of common isolated vertices J₀. Each actual letter a must satisfy D a²⊆ℱ₇; in fact, D ab⊆ℱ₇ holds true for any two letters.
The quotient graph and the square condition mentioned below are different necessary conditions and cannot replace each other.

**Condition for short-pair graph of binary quotients.** Contract J₀ into a single vertex *, while preserving the identity of each point in W.
Each single step records not only the output resulting from the input W, but also all arrows that lead to the output {af: a∈J₀, af∈W}, that is, those from * to W. Allowing * to form a self-loop represents a relaxation of the safety requirements.
When taking the union of arrows under the same signature and then taking the union of the compatible signature sets, the resulting quotient graph must be strongly connected.
Because the state transition paths of an actual automaton are projected as paths in this graph, and taking the union only adds arrows.
If this graph is not strongly connected, then no matter how the original alphabet is chosen, it will not be strongly connected.
This approach only uses single-step arrows and does not claim that the quotient graph can perform the same functions as the original automaton or preserve the distance between pairs of points.

The original core exit test only requires that each point W be reachable from *, and may therefore omit certain closed sets that cannot be reached from *. Domain 1414 is precisely such a case: the finite rows of the cores N=6, mask=16344, and D are 3, 5, and 9 (i.e., the bit masks), namely {0,1}, {0,2}, and {0,3}, each with J₀ added to it.
The 2376 single-step mappings result in 1998 signatures and 12 common vectors; among them, eight pass the old exit test, but none satisfy the condition for the short-pair graph of quotients. The necessary condition for the short-pair graph of quotients holds for any non-empty named domain J₀ and is not specific to this example.

**Identity matching based on the square of the same letter.** Let a standard single step be represented by κ auxiliary inputs, which lead to distinct outputs in W. The labels of these auxiliary outputs are standardized separately and cannot be directly identified with auxiliary inputs of the same name. For each T∈D, denote its single-step image as U.

- If U contains all of J₀, then when the same letter is applied again, both the partial and complete subsets of W that become part of the input are already determined. It is then sufficient to directly check the cardinality of the actual image and the independence of G.
- If U omits an auxiliary output z, then U=R\{z}, where R is the largest independent set of G and contains all elements of J₀. The letters are injective on R. If Ra is already independent, the identity of z is not restricted by this row; otherwise, za must hit every edge of G[Ra]. Therefore, z must be some kind of cross-input, and the W output of this input must be a single-point vertex cover of G[Ra].

Take the intersection of the allowed input sets specified for each row under the same output label z. Different output labels correspond to different actual states, so these sets must have distinct representations. Labels without any constraints allow matching any newly added common inputs; this is a relaxation that does not result in the deletion of any actual finite automaton.
Thus, a necessary condition for a finite binary matching is obtained. If the matching fails, this single-step mapping can be deleted, rather than directly passing the anonymously generated output labels into the second transition step without any matching process.

<a id="problem4-partial-square-cover"></a>
**Partial mapping pruning for the square cover condition.** It is still assumed that all rows in D must satisfy the above two-step safety requirements, and that at most one common auxiliary output is omitted in each step. Fix the kernel partition and the set of inputs that enter the output set I; for a candidate first-step image U, let B_t(U) represent the edges of G for which some assignments have already been made in its second-step complete image. In this case, the second step involves completing all auxiliary inputs, which corresponds to the situation described in R above.
Continuing to assign values only increases B_t(U) and does not remove any existing edges.

If U does not omit any auxiliary output, then any non-empty B_t(U) will render this candidate invalid. If U omits one auxiliary output, then it is necessary that
$$
 C_t(U)=I\cap\bigcap_{xy\in B_t(U)}\{x,y\}\ne\varnothing,
$$
When there are no edges involved, it is stipulated that C_t(U)=I. This is a necessary condition ensuring that any omitted image must cover all the edges that have already appeared. Once C_t(U) is assigned a value, it can only decrease in size and cannot be restored to its original state; therefore, this candidate initial image can be immediately removed. If all candidates for a certain D source row are deleted, the entire corresponding part of the mapping can be removed as well.
A new G-edge between a kernel-block output and an already assigned output affects only first-step targets meeting both corresponding kernel blocks. After completion, each target includes the explicit auxiliary inputs. This yields an exact bit-mask update. For each omitted label the complete map must still pass the intersection test across rows and the distinct-representative matching test. Local repairability of each row during pruning cannot replace this global test.
If the auxiliary maximum source is required to ensure safety in only one step, it is essential not to incorrectly impose the square constraint of D.
This reduction is applicable to any parameter that satisfies these assumptions; it is not used when there is only one step of safety.

**Pairing control with complete exhaustive enumeration.** After fixing the kernel partition and explicitly specifying the input image set, the named kernel blocks must be injective onto the remaining n output elements; their ordered output tuples uniquely determine this finite canonical mapping.
Number choices successively by their positions among the remaining outputs, in mixed radix n,n−1,… . For b kernel blocks this gives a bijection onto $0,\ldots,n!/(n-b)!-1$. The recursive generator accumulates the number. Depth-first search in increasing output order yields strictly increasing numbers. Sort the numbers from the complete target-first enumeration, compare element by element and check for duplicates. This compares the entire canonical map sets without hash collisions. Both orders use the same deterministic square filter, signatures and arrow calculation. Equal input sets yield equal outputs, so the common postprocessing can run once. An independent terminal-filter mode repeats the full postprocessing to test partial pruning. The paired controls complement the proof of necessity above.

`--squares` Meet this condition. `--square-control` On the mapping from κ≤3, traverse through all the injections that map output labels to the κ cross-inputs and the κ new common inputs, and generate additional distinct external outputs for the remaining inputs. Apply the complete mapping twice in practical applications, and then compare their existence and matching results.
The portion related to κ>3 is not included in this explicit identity control, but there is still an analytic proof of matching. For the 3556 single-step mappings in domain 1673, all of them fall within the controlled domain; both judgments are identical for each mapping. 2187 conditions involving squaring are removed, leaving 419 signatures, and the previously unique common distance vector no longer exists.

At each prefix of chosen rows, the independent target-row generator compares multiplicities of membership columns. Each nonzero column must have exactly as many available outputs as kernel blocks, while the zero column needs only enough space for its blocks. This is necessary because the auxiliary input images have already been removed and every nonzero output must be supplied by a kernel block.
Before selecting the complete target tuple, it is applied to remove only those prefixes that are impossible, without altering the complete mapping domain.
When only the member columns are compared in a forward shift manner, the counts associated with the 3556 mappings, 419 signatures, and the ten-state control mechanism remain consistent. However, subsequent operations such as squaring and joint budgeting will alter the number of original mappings that lead to the leaf nodes.
What needs to be compared are the signature and the arrow after complete filtering; it is not permissible to use leaf counts from different stages interchangeably.

**Intermediate row conditions for different letters.**`--two-step` Enumerate all those row families in ℱ₈ that contain all the naming elements in J₀, namely E. E contains D and is a subfamily corresponding to the finite row families in ℱ₇; each letter must be used to send those images in D that contain all the elements in J₀ into E, and all the elements in E into ℱ₇. This process enumerates all possible candidates E, without assuming that each one-letter image still belongs to D. The intermediate rows generated during the auxiliary output process have not yet been included in the cross-letter compatibility check, so this remains a relaxation of the requirements; the square condition cannot replace all the conditions specified in ab.

The ten-state Černý automaton provides independent positive controls that share two isolated vertices: Take G=P₅ and D as the six-point maximal set families of P₇, preserving the two-step safety property and the intermediate families in the actual P₆, and restoring the canonical mapping between the two actual letters as well as the bidirectional arrows in the quotient graph. In the original end-square control, both generator sets checked 31072 single-step mappings; 28611 of these conditions were removed for the intermediate families, and another 464 were removed for the square condition; the remaining 140 signatures retained 6 common vectors that satisfied the quotient graph condition. The 2437 compatible mappings of the intermediate families of κ≤3 were further controlled through individual identity injections. The reverse control of a four-point permutation satisfied the one-step safety condition but violated the square safety condition, and was therefore correctly removed; the positive control using the identity mapping was retained. These controls do not replace the general necessary condition proofs.
After applying the square-covering shift forward, both sets of exhaustive searches result in 7440 leaf nodes each. The intermediate family conditions reject 5443 of these nodes, yet the same 140 signatures and arrows are obtained in both cases. Additionally, 1979 nodes that reach the identity-controlled κ≤3 mapping are verified one by one using injective functions. All six combined vectors and the actual two binary letters are preserved.

```sh
python3 run.py script scripts/problem4/low_cover_actions.cpp --positive-quotient
python3 run.py script scripts/problem4/low_cover_actions.cpp 1414 1 4 --layer 7 --control --actions --quotient
python3 run.py script scripts/problem4/low_cover_actions.cpp 1673 1 4 --layer 7 --control --actions --quotient --square-control
```

## Verification sources

- [low_cover_actions.cpp](../scripts/problem4/low_cover_actions.cpp)
