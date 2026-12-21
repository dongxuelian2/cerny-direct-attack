---
id: L-MIXED-ENDPOINTS
status: proved
statement: "For the mixed order-two model M=2L≥6 there is a root-fixing word with root preimage weight 3 and a word with root preimage weight 1, each costing ≤M with root weight two."
requires: [T-CORE-SYNCHRONIZATION]
---

# Original square resets from paired output differences

[Route](main-roots.md) · Uses [T-CORE-SYNCHRONIZATION](thm-core-synchronization.md)

<a id="direct-attack-weighted-graph-square"></a>
<a id="direct-attack-weighted-graph-square--original-square-resets-from-paired-output-differences"></a>

2026-10-03. **PROVED paper, all-n sufficient criterion and infinite
subclasses.** Finite controls COMPUTATIONALLY VERIFIED. NOT FORMALLY
VERIFIED. Automatic connectivity in the last theorem was later REFUTED
by [A residual graph can fail while the actual extension is short](fail-residual-graph.md#direct-attack-weighted-graph-automaticity-barrier); its sufficient implication
remains valid. The complete order-two model and general Cerny remain OPEN.

<a id="direct-attack-weighted-graph-square--model-and-endpoints"></a>
## Model and endpoints

Use exactly the original model and mass from [A weighted target for the unresolved order-two model](lem-weighted-extension.md#direct-attack-weighted-order-two-extension):
M=2L>=6, Q=Z_M union {r}, b is the core cycle fixing r,
a(r)=0, a(0)=a(L)=r, and A=a|_(Z_M minus {0,L}) is an arbitrary
permutation. Core weight is1; root weight2. With delta=e0-eL,

    nu a = nu+delta, delta a=0, nu b=nu,
    nu a^k=nu+delta for all k>=1.

All products and costs below are ORIGINAL words.

**Endpoint lemma, PROVED paper.** Every mixed input has a root-fixed
word of cost<=M with root preimage mass exactly3, and a word of cost<=M
with root preimage mass exactly1. The latter gives weighted growth of
the whole core by complementing the root.

There cannot be exactly one mixed opposite input pair: the other full
output pairs would leave exactly one full output pair for it. Therefore
there are at least two mixed j in1,...,L-1. Take the least, j<=L-2.
For k_plus=(-A(j)) mod L and k_minus=(-A(j+L)) mod L, both <=L-1,
the words a b^j a b^k a cost j+k+3<=M. Their root masses are2+1
and2-1, respectively. Indeed

    nu a b^j a b^k a - nu = delta + delta b^k a
                               + delta b^j a b^k a.

The first two terms evaluate to0 on the root: the two kernel inputs
are opposite. The final term evaluates to+1 or-1, since k sends one
of the two different output residues into {0,L} and the other outside.
The plus word fixes r; the minus word does not map r to r. Hence the
literal root preimages are respectively root+ONE core and ONE core.
This proves an endpoint statement, not the formerly guessed short
root seedTHREE bound or an ordinary all-set extension theorem.
