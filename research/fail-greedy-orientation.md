---
id: F-GREEDY-ORIENTATION
status: computer-assisted
statement: "For a=[0,1,2,4,3,3], b=[1,3,5,0,2,4], rt=25. Optimizing ties among shortest forward rank drops costs 26 and among shortest inverse size increases costs 27. Even allowing one meeting inside phases when the forward image lies in the backward preimage costs at least 26."
requires: [D-ACTIONS]
---

# Failures of greedy orientation and single meetings

[Route](main-compression.md) · Uses [D-ACTIONS](def-actions.md)

| ID | Proposed statement | Status and saved obstruction |
|---|---|---|
| G1 | The best possible choices among shortest first-drop phases always achieve rt | **REFUTED**, n=4: C4 rt=9, best greedy=10 |
| G2 | The best greedy phase policy always costs <=(n-1)^2 | **REFUTED**, the same C4; minimal n=4 |
| G3 | The best inverse policy using shortest first-extension phases always costs <=(n-1)^2 | **REFUTED**, n=4, a=(0,2,1,1), b=(2,1,3,0): rt=8, best inverse greedy=10; minimal n=4 |
| G4 | Choosing the better orientation repairs the square guarantee | **REFUTED**, saved n=6 noncircular extremal: rt=25, forward=26, inverse=27; binary-minimal n=6 |
| G5 | A single meeting of greedy forward/backward frontiers, including phase interiors, repairs the square guarantee | **REFUTED**, same n=6 example: exact minimum policy cost 26, independently checked by a unit-edge policy automaton |
| D1 | Shortest inverse-extension history indicators, including Q, are linearly independent | **REFUTED**, n=5: sets 3,7,27,31 have rank 3 and form a shortest reset history; minimal for initial fibers of size >=2 |
