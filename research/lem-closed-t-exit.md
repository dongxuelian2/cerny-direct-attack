---
id: L-CLOSED-T-EXIT
status: proved
statement: "In the type 3 closed-T four-hole domain 023,123,124,035 with T=(1,3,0,2,5,…) and f=(c,c,3,2,5,1,…), the respective words T,TT,ff,f exit to hole 012 without compression, giving c(S)≤8 after the defining test and P₃ merger."
requires: [D-AVOID-COMPRESS]
---

# A two-letter exit in the closed-T case

[Route](main-low-defect.md) · Uses [D-AVOID-COMPRESS](def-avoid-compress.md)

**Type 3 closed T.** The original classification leaves only holes $023,123,124,035$ in $D$, with $u=4,v=5$, $T=(1,3,0,2,5,\ldots)$ and $f=(c,c,3,2,5,1,\ldots)$. The external completion is injective off the displayed values, and $c\notin\{0,1,2,3,5\}$. Apply $T,TT,ff,f$ respectively. Every output hole is $012$ with no intermediate compression. For instance, $124$ goes under $f$ to $035$ and under another $f$ to $012$. Likewise $123$ goes under $T$ to $023$ and under another $T$ to $012$. Since $012\notin D$, any starting row of $D$ exits in at most two letters. Append a defining test of length at most three that fails, then a $P_3$ merging word of length at most three. Total compression length is at most eight. This replaces the exclusion by 19 actions and 24 distance arrangements. All occurrences in $f$ and $TT$ are charged at their original costs.

**Completion of the nine cases.** Types 1 and 5 use the original analytic exclusions. Type 0 uses the triangle analysis. Type 2 uses five-cycle entry and the original singular mixing count or double immediate exit. Type 3 uses the five-cycle argument, explicit exit words and the original no-T count. Types 4 and 8 use low rank. Type 6 uses five-cycle entry and the original orientation-I count. Low rank or the five-cycle argument handles all seven domains of type 7, retaining the remaining classification and counts. Hence for $n\ge6$ the bound $c(S)\le9$ for every $(n-3)$-set is independent of the finite action and distance enumerations.
