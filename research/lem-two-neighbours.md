---
id: L-TWO-NEIGHBOURS
status: proved
statement: "If an exit target in the single-exit theorem has two P_h-neighbours that are singleton blocks, c(S)≤k+1+h."
requires: [T-SINGLE-EXIT]
---

# Exit and compression with two common short neighbours

[Route](main-transversals.md) · Uses [T-SINGLE-EXIT](thm-single-exit.md)

<a id="problem4-proper-transversal-two-neighbors"></a>
Repeating the above assumptions, suppose there exists a letter f that sends the unique exit z to v∉U, and that v has at least two neighbors x,y within P_h, each of which corresponds to a single-point block separated by U. Then

$$
 \boxed{c(S)\le k+1+h.}                            \tag{PTE}
$$

Proof: Take the word w with word length k, which ensures that T=Sw contains z. Replace z in T with another point z' within the same block, resulting in the intersection set T'; this block contains at least two points. According to the property of common safe domains, T'f is part of the intersection set and therefore also contains x,y. T and T' differ by only one input point, while Tf may omit at most one point from T'f but still contains zf=v. Thus, Tf must contain at least one of the elements in x,y; by adding at most h more steps, S can be compressed.
If compression has been performed previously, the boundary condition certainly holds. This proof allows for any block size and any number of external states, with the only requirement being that the selected external targets have two such common short neighbors.
It does not regard the common states as fixed points; in fact, the image may move all the common points. What the argument compares is the fact that the two sets of actual inputs differ by only a small amount.

**Distance with multiple external points — and constraint on the number of neighbors.** Still taking the aforementioned true support cross-family, let the number of external states be a=|Q\U|, the codimension be m=k+a, and J represent the set of states of all single-point blocks in the partition.
If c(S)≥h+m+1, and for v∉U, let ρ(v) denote the length of the shortest path from the unique exit z to v, then

$$
 |N_{P_h}(v)\cap J|\le\rho(v)\le a,
 \qquad
 \sum_{v\notin U}|N_{P_h}(v)\cap J|\le\frac{a(a+1)}2. \tag{PED}
$$

Proof: All transitions leaving U originate from z. Therefore, the shortest path from z to any v, except for the starting point, lies entirely within Q\U. If the path returns to U at some point, any subsequent exit must go through z, thus eliminating any cycles in the path.
Strong connectivity ensures the existence of such a path, hence ρ(v)≤a.

For any uncompressed sets s- and T, define ε(T)=min_{X∈𝒯}|T\X| as the number of state transitions required for it to become an intersection set.
For any X∈𝒯, changing its state only once is sufficient to avoid z; the resulting X' is safe for every original letter f.
If |Tf|=s, then the application of the function will not increase the one-sided set difference; hence

$$
 \varepsilon(Tf)\le |Tf\setminus X'f|
 \le|T\setminus X'|\le\varepsilon(T)+1.             \tag{PED1}
$$

First, use a word with word length k to reach the cross-section image containing z, and then follow the state path with length ρ(v) mentioned above.
If no compression takes place during the process, the resulting image will contain v and ε≤ρ(v), and therefore at most ρ(v) from J will be omitted.
If v has more common short neighbors, then there must exist an edge P_h in the image that results in a compressed word with a length at most k+ρ(v)+h≤m+h, which is a contradiction. This proves the first statement.
These non-empty layers of external distances are numbered consecutively; the sum of the distances from the a points and at most a(a+1)/2 points, with one point from each layer being considered in turn, yields the boundary of this pure path. Summing these values gives us the second equation.

**An applicable branch among the sixteen candidate steps.** Let m=5 and D be the independent sets of P₁₁ that contain all the maximum elements in graph (n−5)-. If D omits exactly one state v, and its changing part B=(⋃D)\(⋂D) consists of eight elements, then the maximum independent set size of H=P₁₁ on B is four, and the independent set covers every point, thus a perfect matching exists. Divide Q\{v} into four blocks formed by these matching edges and a common vertex; all rows of D are intersection sets. Since c(S)≥16 ensures that the actual images of depth ≤4 all lie within D, this theorem applies: all transitions entering v with a source different from v originate from the same element z; the shortest distances to z and v are four and five, respectively. When the number of changing elements is less than eight, it is not possible to enforce a matching partition.
This branching structure itself does not rule out the sixteen-step candidate yet.

**Finite control and actual positive examples.** The original 66 partitions also allow mapping to an external state, and a complete check is performed on the 397117 source mappings; 54906 of them satisfy the condition of source rank, among which 9844 actually have external images.
Each of them exactly disables one input state, and only the block in which it is located remains active. Additionally, for all 17716 cross-section sources containing exits, it was checked one by one that at most one single-point block was lost in the resulting image; among these, 3924 cross-section sources with common double-neighbors ensured that at least one neighbor was retained in each case, and the local combination steps for (PTE) were also verified.
Allowing two exterior targets gives a complete test of 857,573 maps on U. Of these 64,750 meet the rank hypothesis and 19,688 have an exterior image. The tests pass for 35,432 exiting transversal sources and 7,848 common choices of two neighbors. For all admissible maps with |U|≤4 and one or two exterior points, exhaust every completion on exterior inputs and every uncompressed s-set. All 1,203,804 tests of (PED1) pass. In 104,148 cases ε actually increases by one, retaining a control against reducing this increment.
The transfer from external sources does not affect the single-letter safe domain; therefore, this type of source mapping control is not considered part of a complete automaton enumeration.
**The set of equality holds that can be satisfied for each k.** For k≥1, take the states 0, … ,k,c,v; for U={0, … ,k,c}, the blocks are {0, … ,k} and {c}, S={k,c}. Define as follows…

$$
 0a=v,\quad ia=c\ (1\le i\le k),\quad ca=k,\quad va=c;
 \qquad 0b=k,\quad ib=i-1\ (1\le i\le k),\quad cb=vb=c.
$$

Until {0,c} appears for the first time, each a sends the current cross-section image back to S, while b decreases the index within the large block by one. Reaching {0,c} for the first time requires exactly k steps; therefore, the length of the cross-section exit is precisely k+1, which can be achieved through b^k a. The state path 0→v→c→k→k−1→⋯→0 demonstrates strongly connectedness, Qab^(k+1)=S proves reachability, and ab^k a² resets Q to {c}. This constitutes the analytic construction for each k, demonstrating that the theorem’s assumptions and the equality holds for the exit length can indeed be implemented in a real binary synchronizing automaton.
It does not claim to attain the general avoid-or-compress extremum of Problem 4.
The program should also verify all short images, actual arrival words, reset words, and strongly connected properties for k=1, … ,20.
k=1 is namely the four-state positive example of a=(3,2,1,2) and b=(1,0,2,2).
