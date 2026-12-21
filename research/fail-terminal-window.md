---
id: F-TERMINAL-WINDOW
status: refuted
statement: "On C_n optimizing both window and general-position vectors in the single-class terminal-wedge bound still gives binom(n−k+2,2) at every rank k≥2."
requires: [L-CERNY-SPECTRUM, L-TERMINAL-WEDGE]
---

# Optimizing the new terminal-wedge window gives NO improvement

[Route](main-compression.md) · Uses [L-CERNY-SPECTRUM](lem-cerny-spectrum.md), [L-TERMINAL-WEDGE](lem-terminal-wedge.md)

<a id="direct-attack-terminal-window-cerny-barrier--2-optimizing-the-new-terminal-wedge-window-gives-no-improvement"></a>

Use the trivial congruence with the single class Q. At rank k set
d=n-k+2 and T=binom(d,2), as in [Terminal kernels refine Frankl compression at every rank](lem-terminal-wedge.md#direct-attack-terminal-kernel-frankl).
For any allowed general-position vectors and any b>=1, the span
rank tau(b) of the terminal-pair wedges is at most |F(b)|<=b.
Hence its guaranteed compression budget satisfies

    b+T-tau(b) >= T.

At b=1 there is exactly one terminal pair, whose wedge is nonzero
in general position; its rank is one. Therefore, for EVERY rank
2<=k<=n, even optimizing the window and the vector choice,

    min_(b>=1) [b+T-tau(b)] = T.                         (3)

Summing these independent rank budgets gives exactly

    sum_(k=2)^n binom(n-k+2,2)=binom(n+1,3).

This exceeds (n-1)^2 at EVERY n>=4. Indeed the difference is
(n-1)(n-2)(n-3)/6. The refinement can strengthen congruence-profile
bounds, but even its best window does not improve the ordinary
Frankl rankwise bound on C_n. This statement concerns the wedge
method, not every possible use of the whole terminal graph.

## T1

**T1 — REFUTED as a proposed proof route, all n>=4.** Optimizing the
terminal-wedge window b cannot make the independent rank sum quadratic
on C_n. Its exact pair spectrum is 1,...,binom(n,2), so terminal span
rank is at most b; b1 attains equality and the optimized bound at
every k is precisely binom(n-k+2,2). Its sum remains binom(n+1,3).
Even replacing the wedge allowance by exact terminal-graph capacities
cannot rescue separately valid worst-rank sums: exact R_k on C_n
gives a strict excess over the square for every n>=4 and an
Omega(n^2 log n) barrier. See [Exact barrier to terminal-window and rankwise worst-case budgets](lem-cerny-spectrum.md#direct-attack-terminal-window-cerny-barrier).

The natural alternating-tail extension of the h3,n10 full-class equality
also fails: for p>=4, a^(p+3)b already resets that proposed class in
p+4 letters. This refutes that SPECIFIC equality-family proposal; it
does not prove that larger equality certificates are absent. The exact
designated insertion checks are in [Exact weighted returns and larger-cycle class-reset pressure](thm-weighted-class-return.md#direct-attack-weighted-class-reset-pressure).
