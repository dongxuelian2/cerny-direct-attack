---
id: F-UNION-EXTENSION
status: proved
statement: "The completely reachable binary DFA a=[2,0,0,1], b=[1,2,3,0] has e({0,3})=e({2,3})=3 but e({0,2,3})=2. Four states are minimal for a proper union to have lower extension cost than both sets."
requires: [D-IMAGE-EXTENSION]
---

# Complete reachability and modular capacity do not repair union transfer

[Route](main-extension.md) · Uses [D-IMAGE-EXTENSION](def-image-extension.md)

<a id="direct-attack-complete-union-obstruction"></a>
<a id="direct-attack-complete-union-obstruction--complete-reachability-and-modular-capacity-do-not-repair-union-transfer"></a>

**REFUTED, state-minimal n=4 over ANY alphabet:** even in a completely
reachable binary DFA, e(S union T)<min(e(S),e(T)) can hold for a proper
union. Thus neither availability of all larger images nor modularity of
rho suffices to transfer the proper-extension union argument to our
image-extension policy.

    a=[2,0,0,1], b=[1,2,3,0],
    S={0,3}, T={2,3}, U={0,2,3},
    e(S)=3, e(T)=3, e(U)=2.

All 15 nonempty subsets are actual images, with independently checked
reach words. The word aa has Q aa={0,2}, strictly inside U. Hence
pre_aa(U)=Q, while pre_aa(S)={1,2} and pre_aa(T)={0,3}. It image-extends
U and neither component. The independently exact costs also show that no
OTHER word of length <=2 can image-extend either component. The obstruction
therefore defeats both same-word and bounded-cost transfer.

At n<=3 every proper union has size <=2. If one component is the union,
transfer is immediate. Otherwise its nonempty components are two disjoint
singletons. If pre_w(U) contains a larger reachable image, its cardinality
is at least 3, so one singleton fiber has size >=2. In a completely
reachable automaton any two states in that fiber form a reachable image,
and the same word image-extends that singleton. This proves minimum n4
over arbitrary alphabets. The fixed-cycle binary scans at n2/3 are checks,
not the basis for arbitrary-alphabet minimality.

The distinction from [Ferens--Szykula, Lemma 3.2](https://arxiv.org/pdf/2208.05956)
is the onto condition. Their properly extending word has a larger
predecessor mapping ONTO the union. Here aa omits state 3 of U. In a
completely reachable DFA rho is cardinality and therefore modular, but
that omitted overlap still gives a negative intersection contribution.
The cited proper-extension lemma remains valid. The precise route requiring
union transfer for maps INTO an image is unavailable even in this stronger
reachability class. This example is not a counterexample to the global
policy square or to Cerny; priority of the specific policy obstruction OPEN.

## Complete reachability

<a id="direct-attack-literature-and-bottlenecks--completely-reachable-boundary-for-the-new-policy-work"></a>
## Completely reachable boundary for the new policy work

[Ferens--Szykula, current primary manuscript](https://arxiv.org/pdf/2208.05956),
Lemma 5.6, gives a proper onto extension of length at most
ell+n-ceil(n/(n-|S|)) under its reachability hypotheses. Thus on completely
reachable inputs our weaker into-image e is already <2n by known theory.
Searching that class for an e>2n obstruction would repeat a settled bound.
Corollary 6.7 explicitly starts reset construction with a one-letter merged
fiber. This resolves attribution of that step in the new anchored profile;
the actual reachable-capacity profile for incomplete image families has
OPEN priority. Lemma 3.2's union step concerns onto predecessors and does
not transfer to into-image transport, even with complete reachability;
[Complete reachability and modular capacity do not repair union transfer](#direct-attack-complete-union-obstruction) gives an independently checked binary n4 failure.

[Zhu's primary manuscript](https://arxiv.org/pdf/2402.19089), Proposition 9
and Section 4, already identifies limitations of n-expandability and
disproves Don's completely reachable subset-reaching conjecture. Its
subset-reaching lower bounds are not unrestricted reset lower bounds.
The present native complete-image kernel is an exact policy search tool,
not a new quadratic reset theorem. The shortcut family and its precise
policy lower bound remain priority OPEN; no novelty claim follows from
the small counterexample or the fixed-word construction.
