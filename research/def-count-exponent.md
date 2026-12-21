---
id: D-COUNT-EXPONENT
status: proved
statement: "For fixed 0<η≤1 and positive integer k, B=100(k+1), A=B^(k+5), ν=η/(4A^(k+1)). If k² log(2k)=o(log log n), then log(1/ν)=o(log log n)."
requires: []
---

# Exponents for the integer count argument

[Route](main-records.md)

In (Z1) the count $k$ is fixed or varies with $n$ under $k^2\log(2k)=o(\log\log n)$. Here $B$ denotes a numerical factor. Other routes use $B$ for a word budget. The definition gives
$$
\log(1/\nu)=\log(4/\eta)+(k+1)(k+5)\log(100(k+1)).
$$
In particular $n^{-\nu/1000}\to0$ in either range. The estimates in [the cycle argument](thm-few-cycles.md) and [the cone argument](thm-integer-cone.md) use different fractions of $\nu$.
