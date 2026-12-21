---
id: L-ROOT-GROWTH
status: proved
statement: "For a rotation of the M-core fixing r and any defect-one a omitting a core output and doubling r, each proper S containing r grows by one under inverse action in ≤|S| letters."
requires: [D-ACTIONS]
---

# A precise mixed-core target: truncate proportional growth before the full core

[Route](main-roots.md) · Uses [D-ACTIONS](def-actions.md)

<a id="direct-attack-moving-root-truncated-budget"></a>
<a id="direct-attack-moving-root-truncated-budget--a-precise-mixed-core-target-truncate-proportional-growth-before-the-full-core"></a>

Date:2026-10-02. General Cerny **OPEN**. The two lemmas and conditional
implication below are **PROVED (paper)**, with no novelty/formal claim.
The universal mixed-core truncated budget is **CONJECTURED / OPEN**.
Complete small certificates are **COMPUTATIONALLY VERIFIED** separately.

Keep Q={r} union C=Z_M, n=M+1, b cycling C and fixing r,
a(r)=0, a(0)=a(L)=r, L=M-d, and an arbitrary permutation A on
C\{0,L}. Put g=gcd(M,d), t=M/g>=3. No coset-map condition on A.

<a id="direct-attack-moving-root-truncated-budget--a-general-cheap-branch-whenever-the-doubled-output-is-present"></a>
## A general cheap branch whenever the doubled output is present

More generally let a be ANY original rank(n-1) transformation whose
omitted output e is in C and doubled output is r. For EVERY proper
S containing r there is a ONE-growth original word of cost <=|S|.
No assumptions on its kernel, root movement, other cycles, SC or sync
are required. For w=a b^j, full-Q cardinality growth is

    1_S(r)-1_S(b^j(e))=1-1_S(b^j(e)).

The core contains |S|-1 members of S. Among the first |S| distinct
points e,b(e),...,b^(|S|-1)(e) one is outside S. Choose its first index
j<=|S|-1. Then |w|=j+1<=|S| and growth is EXACTLY one, with the full
actual preimage. Its root membership is retained, not prescribed.

The bound is sharp as an ALL-WORD extension bound in an elementary
absorbing-root family: let a fix all points except e=0 mapping to r,
and S={r} union {0,...,k-2}, 1<=k<=M. Until the first positive inverse
a, every a is neutral and only inverse b rotations change this set.
At least k-1 such rotations and one a are necessary; a b^(k-1)
attains cost k. These examples are synchronizing but need not be SC.
This sharpness does not concern a Cerny reset lower bound.

<a id="direct-attack-moving-root-truncated-budget--a-cheap-mixed-preimage-branch-when-class0-is-absent"></a>
## A cheap mixed-preimage branch when class0 is absent

Let U be a proper nonempty union of cosets modulo g, with 0 not in U.
Set X=U a^-1. Then X is in C, has |X|=|U|, and omits both0,L.
Suppose X is NOT a union of cosets. The positive cyclic differences

    1_X(j)-1_X(L+j), 0<=j<M,

number at least TWO. Indeed every partially filled coset contributes
at least one positive boundary in its length-t cycle. If there were
only one positive boundary, exactly one coset would be partially filled;
then |X| would not be divisible by t. But |X|=|U| is divisible by t.
Consequently a positive index j<=M-2 exists. The ACTUAL word

    a^2 b^j a

grows U by ONE, stays in C, and has cost j+3<=M+1=n. Its initial
root maps to0, which is outside U. This proves a useful all-n branch,
not the full arbitrary-A extension conjecture. The earlier general
return a^2 may permute the other points; only its core row e0-eL is used.

## Cost conversion

<a id="direct-attack-literature-and-bottlenecks"></a>
<a id="direct-attack-literature-and-bottlenecks--literature-attribution-and-the-remaining-proof-bottlenecks"></a>
## Literature attribution and the remaining proof bottlenecks

The accessible [Dubuc1998 primary paper, Proposition4.6](https://www.numdam.org/article/ITA_1998__32_1-3_21_0.pdf)
confirms circular n-extension. [A precise mixed-core target: truncate proportional growth before the full core](#direct-attack-moving-root-truncated-budget) records
the conversion limits: the original fixed root and the costTWO return
a^2 require payment; a nonsynchronizing core cannot inherit that result.
The new local lemmas have no priority claim; full mixed-core (TB) and
unrestricted Cerny remain OPEN.
