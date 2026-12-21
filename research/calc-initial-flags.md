---
id: C-INITIAL-FLAGS
status: computer-assisted
statement: "With the rank and arrival filters on all 25 initial P₃ cores in the two-entrance model, 48,285 projections leave 122 distance combinations and respectively 44,42 initial flags. Only sizes (1,2) survive in J=2."
requires: [L-CELL-CAPACITY, L-SAFE-SOURCE, L-PROTECTED-DELAY]
---

# The first three layers of the flag calculation

[Route](main-entrances.md) · Uses [L-CELL-CAPACITY](lem-cell-capacity.md), [L-SAFE-SOURCE](lem-safe-source.md), [L-PROTECTED-DELAY](lem-protected-delay.md)

```sh
python3 run.py script scripts/problem4/upper_bound/slack_one_initial_flags.cpp --threads 8
python3 run.py script scripts/problem4/upper_bound/slack_one_initial_flags.cpp --pairs --threads 8
python3 run.py script scripts/problem4/upper_bound/slack_one_initial_flags.cpp --pairs --delay-cut --threads 8
python3 run.py script scripts/problem4/upper_bound/slack_one_initial_flags.cpp --pairs --delay-cut --ranks --threads 8
python3 run.py script scripts/problem4/upper_bound/slack_one_initial_flags.cpp --pairs --delay-cut --ranks --arrival --threads 8
```

It completely covers thirteen two-point covering kernels and twelve three-point covering kernels.
The program retained this additional core K4, which could have been excluded separately; removing it did not result in a negative outcome.
A total of 31,345 ordered four-entrance selections passed the initial screening in the first two layers; after reduction based on kernel automorphism, this number decreased to 10,101. The subsequent results are as follows:

| initial category | After checking the three-layer row rank and reachability | Capacity, supply, and arrows presented together | after the common short-pair distance | After using (PD3) again | After using the four sets of safe source ranks again |
|---|---:|---:|---:|---:|---:|
| Single protected state, two entrances at the beginning | 2143 | 1493 | 335 | 173 | 52 |
| For dual protected states, there must be binary suffix letters. | 1621 | 1176 | 330 | 168 | 50 |

The four types of (1,1), (1,2), (1,3), (2,2) with unordered sizes, each having two exits, decrease in number from 235, 882, 92, 412 initial flags to 234, 746, 58, 138 respectively.
In the second layer, all 87 initial flags of the fourth intersection-counting set are excluded, which is consistent with the general proof involving (S1.1). All remaining single / double-protected state flags satisfy D⊄B∪C and E⊄B∪C∪D one by one; the program uses these analytic conclusions to verify the consistency assertions.

The calculation of the common distance involves traversing all 25 kernels in their entirety, generating 582,404 letter projections, and retaining 8,184 combinations of “initial flag, protection size, and distance vector”.
After pre-removing all cases where both initial entrances are isolated vertices using (PD3), the complete domain generates 251,254 letter projections, while 730 of the aforementioned combinations are retained; for the four cases with dual entrances, the number of remaining initial flags is 0, 148, 8, and 12 respectively. These values represent the number of surviving instances under the relaxation of necessary conditions, but they do not constitute a proof of the existence of the automaton.

The rank of the four-step safety source for each of these four groups has also been determined for all 25 kernels: 77,102 projections are generated, while 142 combinations of “initial flag, protection size, and distance vector” are retained.
For the dual-entrance cases of the four different sizes, there remain 0, 50, 0, and 0 initial flags respectively. Therefore, within the entire J=2 domain covered in this section, the first entrance must consist of a single point and a non-intersecting set of two points.
(1,1) is excluded by (PD3), and (1,3) as well as (2,2) are also excluded through this calculation based on complete necessary conditions.

The two routes contain duplicate representations of the same entrance; therefore, the count does not represent the number of non-isomorphic automata.
The rank is verified item by item through integer elimination and elimination modulo 65521; for the thirteen-order zero-one submatrix, the value of Hadamard is less than this prime number, so the modular rank does not result in a loss of the rational rank.
The capacity algorithm was also verified against all 3,408 literal transitions involving three to five points:
It covers 2,359,296 specified preimage patterns, and upon item-by-item comparison of the existence of arrows and all possible combinations, all results are consistent.

The single-letter projection generator was also compared with 100,105 complete transition sequences of length two to six points, covering 3,928 previously implemented preimage patterns. All projections and arrows were compared item by item, including an additional step of filtering the set family after non-core outputs were fixed. The three-point coverage was also independently verified through direct exhaustive enumeration of the cover sets, and the results were consistent in all cases.
Integer elimination independently checks the safe-source rank thresholds on 64 collections of thirteen-coordinate Boolean rows, including positive and negative controls with an identity map and a constant map. The fast test modulo two can only accept. When it misses the threshold use elimination modulo 65521. The first three families have at most thirteen distinct coordinates and the auxiliary family needs only rank three. The relevant Boolean minor bounds are below this prime, so rejection is also exact.

When the coverage requirements of the first three safe family groups are additionally taken into account, the complete operation of all 25 kernels generates 48,285 projections, while 122 combinations of distance vectors are retained, resulting in 44 and 42 initial flags remaining respectively.
For the dual-entrance case, only the (1,2) category remains.

## Verification sources

- [slack_one_initial_flags.cpp](../scripts/problem4/upper_bound/slack_one_initial_flags.cpp)
