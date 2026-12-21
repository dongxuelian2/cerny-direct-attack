---
id: L-SUPPORT
status: proved
statement: "If rows covering a nonempty proper Z all map inside Z under each letter, strong connectivity fails. An invariant nonempty family of sets of size ≥2 precludes synchronization."
requires: [D-AVOID-COMPRESS]
---

# Closure of support (SUP)

[Route](main-short-pairs.md) · Uses [D-AVOID-COMPRESS](def-avoid-compress.md)

If a family $\mathcal B$ of input rows covers a nonempty proper subset $Z\subsetneq Q$ and each original letter maps every row of $\mathcal B$ to a row supported in $Z$, then $Zf\subseteq Z$ for every letter, contradicting strong connectivity.

Also, a nonempty family of rows each containing at least two points, preserved by every original letter, precludes synchronization even without strong connectivity.
