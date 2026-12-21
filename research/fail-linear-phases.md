---
id: F-LINEAR-PHASES
status: computer-assisted
statement: "For a=[0,0,1,3], b=[3,1,3,2], the minimum lengths to reach rank ≤4,3,2,1 are respectively 0,1,2,7. The reachable pair {0,3} costs five to compress. Every reset has a phase longer than four letters between successive rank drops, counting from the start."
requires: [D-ACTIONS]
---

# Rank gaps and phase lengths

[Route](main-compression.md) · Uses [D-ACTIONS](def-actions.md)

| ID | Proposed statement | Status and saved obstruction |
|---|---|---|
| R1 | Every global rank gap lambda_(r+1)-lambda_r is <=n | **REFUTED**, n=4, a=(0,0,1,3), b=(3,1,3,2), lambda=(0,1,2,7) |
| R2 | Every Q-reachable non-singleton subset compresses within n | **REFUTED**, R1's reachable {0,3} has c=5 |
| R3 | Some reset path has every first-drop phase of length <=n | **REFUTED**, R1 has minimum possible phase bottleneck 5; allowing detours does not repair it |
| R4 | Every k-subset compresses within 2(n-k)+1 | **REFUTED**, C4 has a pair of distance 6 rather than 5 |
| H1 | c(S)<=ceil(n(n-\|S\|+1)/(\|S\|-1)) | **REFUTED**, n=8, reachable S of size 6 has c=6>5; state minimal over any alphabet by Pin--Frankl. An infinite padded family retains c=6 at size n-2. |
