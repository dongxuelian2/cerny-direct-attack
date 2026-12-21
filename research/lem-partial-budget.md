---
id: L-PARTIAL-BUDGET
status: proved
statement: "For fixed kernel and partially assigned inputs, the set of forced nonedge-to-edge targets grows monotonically. Violating the joint one-letter budget at any stage rules out every completion."
requires: [L-KERNEL-BUDGET, L-JOINT-ENTRY]
---

# Monotonic pruning and exact realization on partial maps

[Route](main-five.md) · Uses [L-KERNEL-BUDGET](lem-kernel-budget.md), [L-JOINT-ENTRY](lem-joint-entry.md)

<a id="problem4-partial-map-joint-budget"></a>
Fix the single-step kernel partition Π, and let M represent the edges G, μ=|M| within the same kernel block. Given some assigned values, let F_t denote all the target edges G that are forced by the already assigned non-edge input pairs. This also includes the common isolated vertex inputs explicitly retained in the model; only the pre-images that have actually been assigned values are used, and unknown edges are not artificially created.
With the assignment, F_t⊆F_{t+1} expands accordingly, while M remains unchanged. As a special case of (JEN+) within ℓ=1, if

$$
 M\cap F_t\ne\varnothing\quad\text{ or }\quad
 \mu+|F_t|>|G|-h+2,
$$

Therefore, any completion of this partial mapping will inevitably exceed the budget of the original complete mapping. Thus, this branch of the process can be stopped immediately; this is consistent with the approach of filtering for the same signature and arrow only after each complete mapping has been performed.

F_t can be updated precisely on a per-kernel basis. The new block B is mapped to y, and the previous block C is mapped to z; when yz is an edge of G, it is forced to be in this relationship if and only if B and C do not form a complete bipartite connection.
Since the explicit isolated vertex input has no edges with any other input, its image is always included. Therefore, starting from all the named outputs that have been used, we can remove the images of the previous blocks that are in a complete bipartite connection with B, and then look up in the table to find the edges between y and these outputs. The initial items are the internal edges of the set of images of the explicit isolated vertex input.
After assigning all the values, this update is exactly equal to the forced edge set obtained by scanning the non-edge pre-images pair by pair.
This argument is not limited to codimension five or h=9, nor is it restricted by the size of the alphabet; it optimizes the precise traversal of existing necessary domains, while not excluding any parameter regions of Problem 4 that have not yet been fully calculated.

**Complete dynamic exclusion for the early-layer kernel, with a maximum of six points.** Within the range n≥17 and m=5, which already contains sixteen candidate reductions, `five_low_support_actions.cpp` regenerates all static domains. For P₁₀, it selects all cases where the non-isolated tight core contains at most six points, and the later layer naming support allows for up to ten points.**4231 ones** remaining domains. Eight workers process disjoint domains. Within each domain a single thread completes both generation orders and compares full signatures and unions of state arrows. All joint-distance checks finished normally.
**4231/4231 Common distance vector for domain and zero** It took 71.986 seconds to complete the process.
During the distance phase, original row-level recursion and the CaDiCaL point-to- Bellman encoding are used; these constitute necessary relaxations, as anonymous letters are not freely combined. This operation includes the first six named point domains and allows for the naming of an additional four isolated vertices in the later layer that were omitted, thereby strictly covering a larger branch structure.
This time, (KPB) and the original entrance filtering were used during the execution; the subsequently added (JEN+) for early pruning was not utilized. Moreover, no stronger positive control filtering was used in place of another complete dynamic execution.

## Verification sources

- [five_low_support_actions.cpp](../scripts/problem4/five_low_support_actions.cpp)
