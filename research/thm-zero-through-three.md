---
id: T-ZERO-THROUGH-THREE
status: proved
statement: "For 0≤m≤3 and 1≤r<n−m, F_bin(n,n−m,r)=F(n,n−m,r)=min(n−r,B_m), with (B₀,B₁,B₂,B₃)=(1,3,6,9)."
requires: [L-UNIVERSAL-BOUNDS, T-FULL-CYCLE, T-FIRST-FACES, T-COFINAL, T-DEFECT-TWO, T-TWO-BLOCK, T-THREE-UPPER, T-THREE-LOWER]
---

# Exact extrema through codimension three

[Route](main-low-defect.md) · Uses [L-UNIVERSAL-BOUNDS](lem-universal-bounds.md), [T-FULL-CYCLE](thm-full-cycle.md), [T-FIRST-FACES](thm-first-faces.md), [T-COFINAL](thm-cofinal.md), [T-DEFECT-TWO](thm-defect-two.md), [T-TWO-BLOCK](thm-two-block.md), [T-THREE-UPPER](thm-three-upper.md), [T-THREE-LOWER](thm-three-lower.md)

Use the [universal bounds](lem-universal-bounds.md) with $q=n-r$. For $m=3$ and $n\ge6$, the [nine-step compression theorem](thm-three-upper.md) improves the binomial cap from ten to nine. For $m=3,n=5$ the bound $q\le4$ suffices even though a pair can require ten steps.

The lower bounds below all use strongly connected synchronizing **binary** automata and reachable images.

- For $m=0$ the [full-set case](thm-first-faces.md) gives one. For $m=1$ the [full-cycle formula](thm-full-cycle.md) gives $\min(s-r+1,3)=\min(q,3)$.
- For $m=2,3$, use the [first two faces](thm-first-faces.md) when $s-r\le2$. For $s-r\ge3$ and $q\le2m+1$, take $g=q-m-1\ge2$ and $M=q-1\ge2g$ in the [cofinal construction](thm-cofinal.md). This attains $q$.
- For $m=2$ and $q\ge6$, $n\ge7$ and $r\le n-6$. The [six-step example](thm-defect-two.md) applies.
- For $m=3$ and $q=8$, take $t=2,p=4,k=r-1$ in the [two-block construction](thm-two-block.md). Its value is eight. For $q\ge9$, $n\ge10$ and the [uniform binary family](thm-three-lower.md) attains nine.

This covers every legal parameter analytically. The earlier small-order witness files provide alternative checks. In particular $m=3,q\ge10$ refutes equality in the old binomial upper bound.
