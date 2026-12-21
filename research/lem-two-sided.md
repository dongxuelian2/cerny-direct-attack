---
id: L-TWO-SIDED
status: proved
statement: "For t<c(S), let U_t=⋃_{|w|≤t}Sw. On U_t join pairs in G_t if no such Sw contains both. Let K_t consist of nonnegative rows supported on U_t with mass ≤1 on each G_t-clique. Then K_t⊆℘_h iff c(S)>t+h."
requires: [L-FRACTIONAL-CLIQUES, L-ARRIVAL-SUPPORT, D-AVOID-COMPRESS]
---

# Combining prefix and suffix dimensions

[Route](main-arrivals.md) · Uses [L-FRACTIONAL-CLIQUES](lem-fractional-cliques.md), [L-ARRIVAL-SUPPORT](lem-arrival-support.md), [D-AVOID-COMPRESS](def-avoid-compress.md)

<a id="problem4-two-sided-occupancy"></a>

Let $U_t$ be the points seen by time $t$, and let $G_t$ join two
distinct members of $U_t$ when their first simultaneous appearance
is later than $t$. Use actual times. Write $\mathcal K_t$ for the
same clique polytope on $G_t$, with zeroes off $U_t$.
Let $\gamma_t$ and $b_t$ be its maximum mass and the affine
dimension of the maximizing face. For $t<c(S)$,
$$
 \mathcal K_t\subseteq\mathcal P_h\quad\Longleftrightarrow\quad
                              c(S)>t+h.                            \tag{BR1}
$$
Indeed in the safe case every clique of $P_h$ restricts to a
clique of $G_t$. Conversely a compression by $t+h$ gives an
actual row at depth $t$ violating a pair inequality of $P_h$.
All rows seen by depth $t$ belong to $\mathcal K_t$.

These prefix polytopes are nested increasingly. Moreover
$\mathcal K_t D_w\subseteq\mathcal K_{t+|w|}$ for $t+|w|<c(S)$.
Every output from $U_t$ lies in $U_{t+|w|}$. In the preimage of
a later clique two co-occurring inputs would either co-occur
at distinct outputs or collide too early. Thus its preimage
inside $U_t$ is a clique. This gives the opposite monotonicity
law to (FC1). When $\gamma_t$ stays constant its face dimension
grows strictly at each safe step. Equal affine hulls would be
invariant, and a reset contradicts a tight clique equality at
mass $\gamma_t\ge |S|>1$.

One can compare faces without solving either optimization. Supply

* points of $\mathcal K_t$ of common mass $M>1$ spanning affine
  dimension $b$, and
* cliques of $P_h$ with positive weights covering each vertex
  with total weight at least one, total cost $D$ (sum of weights)
  and incidence rank $\rho$.

Then
$$
\begin{aligned}
 M>D &\ \Longrightarrow\ c(S)\le t+h,\\
 M=D &\ \Longrightarrow\ c(S)\le t+h+\max(0,n-\rho-b+1).
\end{aligned}                                                     \tag{BR2}
$$
In fact for $c(S)>t+h$ the cover bounds the mass by $D$.
At equality the whole prefix family maximizes the mass on
$\mathcal P_h$ and so do the enlarged prefix families through
time $c(S)-1-h$. Their dimension grows from at least $b$ to
at most $n-\rho$, since every positive cover row stays tight.
In particular for $\gamma_t=\beta_h$ and $c(S)>t+h$,
$$
                         c(S)\le t+h+d_h-b_t+1.                   \tag{BR3}
$$
This is a two-sided sufficient test for $3m-1$ at arbitrary
defect. The optimum values can differ, so a proof for all
automata needs control of the gap as well.
