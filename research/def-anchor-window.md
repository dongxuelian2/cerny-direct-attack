---
id: D-ANCHOR-WINDOW
status: proved
statement: "In the existential subset quotient of C_n with r≥2 consecutive anchors starting at 0 and proceeding backwards, a vertex records anchor word x and hidden count j. The rotation can bring in bit t exactly when t≤j≤n−r−1+t."
requires: [D-ACTIONS]
---

# The contiguous anchor quotient

[Route](main-anchors.md) · Uses [D-ACTIONS](def-actions.md)

<a id="anchors-b3-proof"></a>
<a id="anchors-b3-proof--three-anchors-a-uniform-exact-theorem"></a>

Status: **PROVED** (paper proof; no Lean claim). Definitions are exactly those
in `POST_BASELINE_RESEARCH_LEDGER.md`. No literature-priority claim is made.

<a id="anchors-b3-proof--theorem"></a>
## Theorem

For every integer n >= 5, B_3(n) = 3n-4. Also B_1(n)=n-1 for every n>=2.

<a id="anchors-b3-proof--an-exact-description-of-the-quotient"></a>
## An exact description of the quotient

For r>=2, r<n, put m=n-r and write a vertex as (j,x), where
x=(x_0,...,x_{r-1}) is the anchor word in order (0,n-1,...,n-r+1),
and j is the number of occupied hidden positions. Its cardinality is
k=j+sum(x_i). The realizable vertices are precisely 0<=j<=m, k>=1.

The complete labelled edge relation is

* a: (j,x) -> (j+x_0-t, (x_1,...,x_{r-1},t)), where t is 0 or 1
  and t<=j<=m-1+t;
* b: (j,x) -> (j, (x_0 OR x_1,0,x_2,...,x_{r-1})).

Indeed t specifies membership of n-r, a particular hidden position.
One can choose its membership exactly when the other m-1 hidden positions
can hold j-t ones. Under rotation, x_0 enters the hidden region, while t
leaves it. The b action has no hidden endpoint. These arguments establish
both necessity and sufficiency, including capacity endpoints. Thus this
description does not relax the baseline's existential quotient.
