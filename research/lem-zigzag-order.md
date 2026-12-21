---
id: L-ZIGZAG-ORDER
status: proved
statement: "Under the same odd-cycle hypotheses k≥3, the alternating distance order is impossible, excluding the entire contiguous maximal-exit domain."
requires: [L-DISTANCE-ORDERS, L-LINEAR-ORDER]
---

# Excluding zigzag orders on contiguous domains

[Route](main-odd-cycles.md) · Uses [L-DISTANCE-ORDERS](lem-distance-orders.md), [L-LINEAR-ORDER](lem-linear-order.md)

<a id="problem4-odd-cycle-zigzag-distance-exclusion"></a>

**According to the analytic proof, for any k≥3 and any h.** Under the assumption that an isolated vertex is added to P_h=C_(2k+1), it is also impossible for (OC-P5b) to satisfy the condition. Therefore, the common support set for all cases where the equality holds at the longest exit point cannot consist of continuous arcs.
Taking (OC-P4) into account, only the non-continuous domain of “continuous k+1 rows, followed by an additional row after every other row” remains.
This section does not include any exclusion regarding this last discontinuous domain.

Reusing M_i, E_i, and e_i from the previous section, let L=k+2 and the distance permutation be d(M_i)=min(2i+2,2L−2i+1) and 0≤i<L respectively. Apart from the identity permutation, the permutations of letters can only be

$$
 A:i\mapsto k+2-i,\qquad B:i\mapsto k+1-i.
 \tag{OC-Z1}
$$

This is the same dihedral candidate check for continuous intervals: a left rotation will move M_1, which is at distance four, to M_0, which is at distance two; a right rotation and the remaining reflections will move the last row, which is at distance three, to D.

**There is only one entrance on the periphery.** Let the peripheral edges remain E_(k+1+j) and 0≤j≤k−1.
A strange letter arrow that can be used for finding the shortest path cannot touch a two-point kernel block; therefore, neither E_j nor E_(j+1) can be considered a kernel edge for this letter. If the row image increases, the corresponding column will provide its target parameter z=u(j).
If it decreases, then z=u(j)−2. These two formulas are obtained respectively from f(2j)=2u(j), f(2j+1)=2u(j)+1, and f(2j)=2u(j)−3, f(2j+1)=2u(j)−4, with the core subscripts all being congruent to N.

No input row other than M_0 can result in D. If the increasing letters cause M_0 to be sent to D, then M_1 will be sent to M_0, which contradicts d(M_1)=4. Therefore, in the above expression, all values of z fall within the range of 0, … ,k−1; the only exception is when the decreasing letters cause M_0 to be sent to M_(k+2), in which case j=0, z=k, and the outermost edge E_(k+1) can be mapped to E_0. For the permutation A, this is also the only possible outer entrance, while B retains all its outer edges. Thus, any shortest outer merging path must pass through E_(k+1) before leaving the outer region.

However, if the strange letter sends M_0 to M_(k+2), then M_0 becomes the row at the single-point projection end, and the difference E_(k+1) between it and the adjacent output row is forced to have a distance of h. The combined length of the other outer edges will be at least h+1, which is contradictory. Therefore, the exit distance of M_0, which is two, must be provided by the permutation A.

Now consider M_(k+1) with a distance of three. The letter sent from it to M_0 must decrease in value, and the end cannot contract; otherwise, M_k with a distance of five would be sent to M_0. If this process is singular, M_(k+1) would become the single-point projection end row, and the output end point would be M_0, thus forcing the occurrence of e_0=h. The outer entrance also requires an additional step, which leads to another contradiction. Therefore, the permutation B must also exist.

**An exact lower bound for the peripheral distance.** Assign a value to the peripheral parameter j.

$$
 p(j)=\min(2j,2k-1-2j)
     =\min(d(M_j),d(M_{j+2}))-2.
$$

For any given perimeter, the monotonic row operation can map M_j and M_(j+2) to M_z and M_(z+2) using the arrow j→z; the order in which this mapping occurs may be reversed. By taking the minimum value of the two exit distance inequalities, p(j)≤p(z)+1 can be obtained. Therefore, at least p(j) steps are required to reach the first edge of the perimeter, and then another step is needed to enter through the entrance and reach E_0.
On the other hand, the existing A and B generate a path sequence 0,k−1,1,k−2,2, … at the periphery, with their positions exactly corresponding to those of p(j), gradually achieving the same length. Thus

$$
 \boxed{e_{k+1+j}=e_0+p(j)+1,
 \qquad h\ge e_0+k.}\tag{OC-Z2}
$$

On the internal edges E_0, … ,E_k, A and B also follow the same path order 0,k,1,k−1,2, …; their respective positions are

$$
 q(i)=\min(2i,2k-2i+1),\qquad \max_iq(i)=k.
$$

Along this path, any two internal edges can be made mutually accessible by using |q(i)−q(j)| letter permutations.

**Forcing the maximum distance to be equal to the kernel of one step is contradictory.** Each singular letter must merge at least one edge E_0 or E_k; its mandatory output edge is located among E_0, … ,E_k. If it merges E_k, it should first merge via any internal edge along the paths from A or B to E_k, with the total length not exceeding k ( k≥3 ). The mandatory output edge cannot be at a distance of h≥e_0+k≥k+1 from any other edge. Therefore, all singular letters will ultimately merge into E_0.

Thus, e_0=1. The distance of the forced-output edge E_i must be at most q(i)+1≤k+1, while (OC-Z2) requires h≥k+1. Therefore, it is necessary that h=k+1 and also q(i)=k. If this letter also merges with any other internal edge E_j, then q(j)>0; from E_i to E_j, at most k−q(j)+1<k+1 more mergers occur, which leads to a contradiction. Hence, each singular letter can only have a corank of one, and its kernel is {E_0}.

At this point, the row path only contracts by one step at the beginning, resulting in an output arc length of k+1 that lies entirely within D; the mandatory edges can only be E_0, E_1, E_(k−1), or E_k. The value of q at these positions is at most three, so q(i)=k cannot exist when k≥4 is set. When k=3 is set, the only possible values for the mandatory increasing letters u(0)=0, u(i)=i−1, or i≥1 that can be E_2 are... However, this would lead to the combination of E_2→E_1→E_0→, hence e_2≤3<h=4 is not an option. The final scenario also leads to a contradiction, thus completing the proof.
