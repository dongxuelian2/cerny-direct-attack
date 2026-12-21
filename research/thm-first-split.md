---
id: T-FIRST-SPLIT
status: computer-assisted
statement: "In every strongly connected synchronizing m=4,q=13 candidate with ac≥12, exactly one external first entrance remains and J=1. The first excess dual growth if present has σ≥2. The mixed-preimage domain is empty at layer nine for two entrances."
requires: [C-SEVENTH-FLAGS]
---

# Mixed preimages and extinction at layer nine

[Route](main-entrances.md) · Uses [C-SEVENTH-FLAGS](calc-seventh-flags.md)

Starting from the eighth layer, the actual preimage may contain both protected states and external points. Let the non-empty row family of external points be T, and let all complete rows contain A'. The set of points that intersect each row exactly can take only the following two forms:

- The pure external set X satisfies the condition that for each R∈T, there exists an |X∩R|=1.
- {a}∪X, where a∈A', and any subset of X can be taken as U\\(⋃T).

A set containing two protected points cannot satisfy the condition. Adding intersection sizes gives the two cases directly. The program enumerates both without treating a mixed set as an exterior one-count set.
If the new direction contains a protected state, then its new outer row satisfies |R∩F_j|=0; this is generally expressed as follows:
|R∩(F_j∩U)|+|F_j∩A'|=1. The size of all actual pre-images remains no more than five.
Because it intersects exactly with the safe image of some size N−4.

The row rank of the j -th layer remains 12−j; when j≥8, it is no longer required that the row family cover U, nor are the edge count and degree conditions that have only been proven up to P7 used.
The lower bound of the source rank for each letter under synchronization is 11−j; source cover is required only when j≤6.
In the special case where j=11 is zero, it is not possible to enforce that a unique initial set be maintained by each letter.
Six independent tests compare the mixed-preimage generator with direct enumeration of all fourteen- and fifteen-coordinate masks on the full nine-set family, single rows and two-row families. All agree.

```sh
python3 run.py script scripts/problem4/upper_bound/slack_one_initial_flags.cpp --pairs --delay-cut --ranks --arrival --depth 11 --threads 8
```

Full execution covers all 25 kernels, and the value returns to zero at the ninth layer (hence, a depth of nine is sufficient to rule out this possibility):

| layer j | Preliminary selection in a new direction | single protected state survival | survival of dual protected states | combination of distance vectors for two routes | letter projection |
|---|---:|---:|---:|---:|---:|
| 8 | 1982 | 8 | 8 | 16 | 24292 |
| 9 | 776 | 0 | 0 | 0 | 3148 |
| 10 | 0 | 0 | 0 | 0 | 0 |
| 11 | 0 | 0 | 0 | 0 | 0 |

Only the core 12 remains active at the eighth layer. The complete depth-11 execution takes 665.441 seconds.
After adding the independence check for the actual pre-image columns, the complete depth-nine re-computation took 790.086 seconds. The flag indicating the initial start of the capacity check decreased from 2248/1705 to 2143/1621, and the counts after the capacity check were completely consistent with those of all subsequent layers.
The counts at the fourth to seventh layers are consistent with those from the previous complete runs, item by item.
The upper limit of the word length was not exceeded, and full letter combinations were not replaced by projection iterations.
The pool of necessary conditions is already empty; therefore, in this case, there is no need to add tests for powers or compound words.

**Conclusion (S1.2, computational assistance ).** Among the original problem candidates that satisfy m=4, q=13, and ac≥12, there are no two different external initial entrances. Therefore, the entire category of double-entrance problems J=2 is excluded.
All remaining candidates have J=1 and only one external entrance; they can be condensed according to (PSC6) into a necessary model with fourteen states and one protected state. If any additional dual-space expansion occurs, it will take place at the initial moment σ≥2.
This conclusion itself does not rule out these categories of delayed growth; subsequent work by [complete coverage](thm-thirteen-strip.md#problem4-q13-exact-eleven) has excluded them, resulting in the precise value of eleven.

## Verification sources

- [slack_one_initial_flags.cpp](../scripts/problem4/upper_bound/slack_one_initial_flags.cpp)
