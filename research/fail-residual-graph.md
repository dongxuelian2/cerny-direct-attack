---
id: F-RESIDUAL-GRAPH
status: computer-assisted
statement: "In the mixed M=24 input the residual graph of triangular three-a words is disconnected in the required direction, yet the root plus even core has exact positive weighted and root-preserving growth cost 9."
requires: [L-MIXED-ENDPOINTS]
---

# A residual graph can fail while the actual extension is short

[Route](main-roots.md) · Uses [L-MIXED-ENDPOINTS](lem-mixed-endpoints.md)

<a id="direct-attack-weighted-graph-automaticity-barrier"></a>
<a id="direct-attack-weighted-graph-automaticity-barrier--a-residual-graph-can-fail-while-the-actual-extension-is-short"></a>

2026-10-03. **REFUTED:** automatic strong connectivity of the original
triangular-power/three-a residual graph in [Original square resets from paired output differences](lem-mixed-endpoints.md#direct-attack-weighted-graph-square).
The sufficient theorem and its prime-half-core corollary remain valid.
General weighted M-extension, ordinary RP and Cerny remain OPEN.
All literal controls below are COMPUTATIONALLY VERIFIED, not formal.

The new synchronizing n25 input is

    a=[24,2,9,4,11,5,18,10,3,8,1,13,
       24,14,21,16,23,17,6,22,15,20,7,19,0],
    b=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,0,24].

Let S be the root plus all EVEN core states, mask22369621, ordinary
size13 and weighted mass14. Its triangular gcd is h2. The COMPLETE
original residual graph of words a b^j a b^k a b^s of cost<=24 has
exactly these nonloop edges on even/odd/root labels:

    root -> even, root -> odd, even -> root.

The odd vertex cannot reach either other vertex. The selected set
{even,root} has no entering edge. The 792 original triangular words
also have mass difference0 on S. Thus the former automaticity conjecture
is objectively false, including a synchronization premise.

This is NOT a weighted M-extension counterexample. The unrestricted
minimum is9, attained by

    a b a^2 b a^2 b a.

The actual inverse target is mask29684111, mass15, and still contains
the root. Consequently the ordinary ROOT-POSITIVE minimum also is9.
An independent sparse cut has373 vertices and378 checked closure edges;
all words of length<=8 fail even the weaker weighted goal. The literal
witness attains it. A separate actual reset of length119 proves the
input is synchronizing and itself satisfies square576.

The exact weighted minimum among ALL words with at mostTHREE a is25,
attained by a b^10 a b^11 a b. The independent check exhausts1152
canonical three-a forms and52 zero/one/two-a controls; eight three-a
forms succeed. No implicit root-retention restriction is used for
this weighted lower bound.

The finite pool a b^j a^k b^s with ACTUAL total cost<=24 has minimum15
on this S (529 checked canonical forms). The original triangular pool
had insisted on j+k<=L so that every L-shift was affordable. Permitting
the shorter final period-two tail recovers an upper word; it does not
prove that this enlarged pool works for all inputs.

<a id="direct-attack-weighted-graph-automaticity-barrier--provenance-and-next-mathematical-obstacle"></a>
## Provenance and next mathematical obstacle

The new late-block/strict-low-output native pressure found this row
after81619 accepted mixed proposals at M24, stopping immediately.
Six other parameter streams ran1000000 proposals each. All6081619
proposal counts remain EXPLORATORY. Only their six retained PASS peaks
and this counter receive independent literal checks; empty larger
retained scopes are not absence theorems. The counter is rechecked
without importing its generator, and six corruptions are rejected.

Old captures reporting automatic connectivity as CONJECTURED/OPEN
are historical checkpoints. This later literal REFUTATION supersedes
that status while preserving the successful finite M12 criteria and
every proved sufficient square theorem.

A possible continuation is to use the ACTUAL period of the target when
charging final b shifts, rather than reserving all L rotations. The
inverse-class and early-mix shortcuts remain false. Neither the new
pool nor a complete general weighted extension proof is asserted here.

## Finite graphs

* REFUTED original graph automaticity: new n25 h2 row in
  [A residual graph can fail while the actual extension is short](#direct-attack-weighted-graph-automaticity-barrier) has a disconnected residual graph,
  yet weighted/ordinary minimum9 and actual reset119. Independent373-vertex
  cut,792 triangular controls,1152 three-a forms, six corruptions rejected.
  General WEXT/RP remain OPEN; the proved sufficient theorem is intact.
* COMPUTATIONALLY VERIFIED COMPLETE M12 weighted graph/actual reset scope:
  independent factoradic decoding checks all3628800 permutations and ONE
  actual square reset for every3624960 sync input. Displayed maximum128,
  not an exact threshold.35 old hashes protected and eight corruptions
  rejected. This is separate from the prior root-positive M12 pool.
* Larger native graph proposal counts800000 remain EXPLORATORY; only1125
  retained residuals have independent criteria/edge checks. Larger weighted
  M18/M20 pressure retains Bellman-certified minima13/13;4917/1763 proposals
  remain EXPLORATORY. No general absence or all-n theorem is inferred.
