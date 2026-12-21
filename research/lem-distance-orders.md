---
id: L-DISTANCE-ORDERS
status: proved
statement: "At maximal exit for k≥3 a contiguous domain of k+2 rows has only the linear and alternating orders (OC-P5a,b) up to reversal."
requires: [L-CYCLE-INTERIOR]
---

# Distance orders for contiguous preservation domains

[Route](main-odd-cycles.md) · Uses [L-CYCLE-INTERIOR](lem-cycle-interior.md)

<a id="problem4-odd-cycle-contiguous-distance-classification"></a>

**Theorem proved analytically, k≥3.** If the common domain D for all cases where the longest exit equality holds consists of consecutive k+2 rows, denoted as L=k+2, and if the direction needs to be reversed when necessary, so that two adjacent rows are placed in M_0, then there are only two possibilities:

$$
 \begin{aligned}
 &d(M_i)=i+2 &&(0\le i<L),\tag{OC-P5a}\\
 &d(M_i)=\min(2i+2,\,2L-2i+1) &&(0\le i<L).\tag{OC-P5b}
 \end{aligned}
$$

Therefore, including the reversed cases, there are only four labeled distance vectors in total. This represents a complete classification of all k≥3 cases, independent of any computational extrapolation; it classifies the necessary distance vectors, although the existence of corresponding automata has not been proven. k=2 is not included in this conclusion, so this restriction cannot be removed.

For (OC-P2)–(OC-P3), each singular letter represents a monotonic contraction along the continuous row path D: adjacent images are either identical or move one position in a fixed direction. One end of the path undergoes contraction, while the other end remains unchanged. As for the permuted letters, they move one row in a fixed direction with each step.
Therefore, any letter on D undergoes a row operation that is monotonic, with adjacent step lengths being at most one.

At most, one input row from D can be sent to D, and it can only be the row that is two rows away. Since there is the row k−1≥2 in the extra segment outside the cycle, if a monotonic path passes through this extra segment, it must pass through at least two different external rows. Therefore, the only possible external input can be located at one of the endpoints of D, and the distance of two rows must also refer to an endpoint.
Making the selection in the aforementioned direction, let d(M_0)=2 be set.

Let y be the letter that, when moved three rows downward, results in M_0. If this letter increases in position along the path, the pre-image of M_0 can only appear at the beginning of the path; apart from M_0, there can be at most one more input that is three rows away from ≤3, hence y=M_1. If the letter decreases in position, similarly, its end point M_(L−1) will correspond to M_0, resulting in y=M_(L−1). This leads to two possible scenarios.

In the first case, there exists an increasing letter b that satisfies b(M_1)=M_0. For i≥1, its row image index falls within the range of 0, … ,i−1. By recursion, we obtain d(M_i)≤i+2; since the distances within D are all distinct, starting from i=1, equality holds for each subsequent term, resulting in (OC-P5a). Furthermore, for each i≥1, there must exist an b(M_i)=M_(i−1); otherwise, the corresponding distance would be strictly reduced. b(M_0) can only be M_0 or the previous cycle row. Therefore, this decreasing sequence of letters represents either a full rotation by one step or a corank reduction of one, which corresponds to the same displacement that fixes the starting point of the path. In the latter case, the entire tight core, consisting of non-constant columns, uniquely determines the transition between these letters, leaving no additional freedom for isolated vertex exchanges.

In the second case, take the decreasing letter b such that b(M_(L−1))=M_0 is satisfied. Therefore, the image number of this letter at position i is at most L−1−i. Next, take the letter a that sends M_0 to D. If a is increasing, it will inevitably send M_1 to M_0, which would result in an incorrect value of d(M_1)≤3. Thus, a must be decreasing, and since a(M_1)=M_(L−1), the image number of this letter at i≥1 is at least L−i. From this, it can be deduced alternately that:

- Given that the distances between the left endpoints M_0, … ,M_j are 2,4, … ,2j+2, and b(M_(L−1−j)) is located within these left-end row families, then the distance of the new right-end row is ≤2j+3.
- Given that the distances between the right-end elements M_(L−1), … ,M_(L−1−j) are 3,5, … ,2j+3, and a(M_(j+1)) is located among these right-end rows, then the distance of the new left-end row is ≤2j+4.

All smaller distances have each appeared once, so equality holds in each case; when the two ends meet, all rows of D have been traversed, resulting in (OC-P5b). This also proves that no other possible orderings of the distances will be omitted.
