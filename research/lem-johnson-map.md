---
id: L-JOHNSON-MAP
status: proved
statement: "If s-sets A,B differ by one exchange and f preserves both sizes, Af and Bf coincide or differ by one exchange. They coincide precisely when f identifies the exchanged points."
requires: [D-AVOID-COMPRESS]
---

# Preservation of Johnson adjacency (JMAP)

[Route](main-short-pairs.md) · Uses [D-AVOID-COMPRESS](def-avoid-compress.md)

Let $A,B$ be Johnson-adjacent $s$-sets and suppose an original letter $f$ compresses neither. Then $Af,Bf$ are equal or Johnson-adjacent. They share the $s-1$ distinct images of $A\cap B$. Injectivity on the union is unnecessary.

If $A\setminus B=\{x\}$ and $B\setminus A=\{y\}$, equality holds exactly when $xf=yf$. Otherwise the images are distinct neighbours. If one is a leaf of the target Johnson graph, the other must be its unique neighbour.
