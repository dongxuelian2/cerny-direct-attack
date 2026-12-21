---
id: L-LINEAR-ORDER
status: proved
statement: "In synchronizing P_h=C_{2k+1} plus isolates, k≥3, the linear distance order and its reversal cannot realize maximal exit."
requires: [L-DISTANCE-ORDERS]
---

# Excluding linear distance orders on all odd cycles

[Route](main-odd-cycles.md) · Uses [L-DISTANCE-ORDERS](lem-distance-orders.md)

<a id="problem4-odd-cycle-linear-distance-exclusion"></a>

**According to the analytic proof, for any k≥3 and any h.** If an isolated vertex is added to P_h=C_(2k+1), then the longest exit scenario that maintains the common domain cannot consist of a linear arrangement of (OC-P5a) or its reverse arrangement.
Among consecutive preserved domains only the alternating order in (OC-P5b) remains at this point. The argument uses no enumeration of finite cycle lengths. It leaves the alternating order and the nonconsecutive domain with a one-row gap for separate treatment.

**Notations and the allowed operations on rows.** Let N=2k+1, take the kernel rows M_i={2i,2i+2, … ,2i+2k−2} (where the kernel indices are modulo N ), the common domain D={M_0, … ,M_(k+1)}, and also d(M_i)=i+2. Denote these as

$$
 E_i=M_i\triangle M_{i+1}=\{2i-1,2i\},\qquad
 e_i=\text{ merging }E_i\text{ minimum length }.
$$

For all 1≤e_i≤h; for any output edge from an input pair outside the cycle to its preimage, there must exist e_i=h.
Hereinafter, it is stated that a cycle edge arrow “can be used for the shortest path” means that its target is not an edge with such a mandatory distance h. A path with a shortest merging length ≤h cannot first reach a pair of points outside the cycle, nor can it first reach an edge at a distance of h from the cycle; therefore, removing these arrows will not eliminate any shortest merging paths.

The only possible nonidentity row action of a permutation letter is i↦i−1. At most one row can be sent outside D, so only the unit shifts of the interval and three neighboring reflections need consideration. A shift to the right sends the row of highest distance outside. The two reflections that preserve the interval or send only M_0 outside map M_(k+1) to M_0 or M_1, contradicting its distance k+3.

The kernel K of the increasing strange letters is a match among the row path edges E_0, … ,E_k: it either contains E_0 but not E_k, or contains E_k but not E_0. Denote it as c=|K|; its row image number is

$$
 u(i)=a+i-|K\cap\{E_0,\ldots,E_{i-1}\}|,
 \qquad a\in\{c-1,c\}.\tag{OC-L1}
$$

The last row must correspond to a row with a number at least equal to k, and none of the non-first rows should have a number greater than D; this directly yields a≥c−1 and a≤c. The mandatory output edges for the first category are E_(k−1) ( a=c−1 ) or E_k ( a=c ); those for the second category are E_a. These edges are obtained by taking the difference between the image of an additional endpoint row and its adjacent output rows: since the pre-image of such an edge touches both a single-point kernel block and a two-point kernel block, it must contain a non-cycle edge input pair.

The last row of the decreasingly singular letters has an image number of at least k, while the first row has an image number of at most k+2. Therefore, it can have only two or three different row images, namely c≥k−1; the forced output edge must be either E_k or E_(k+1).
If there are three row images, the first row must be the only input that is mapped to the external M_(k+2). In this case, remove one of K={E_1, … ,E_k}, namely E_j or 1≤j≤k−1.

**Unidirectional barriers on the peripheral edges.** Consider the edge interval B={E_(k+1), … ,E_(2k)}. It does not contain any kernel edge at any step.
For all the available arrows on these edges, the incremental letters still fall within the range B, and the numbers increase by at most one when moving to the left.
Verification is as follows: E_(k+1+j)={2j,2j+1}, 0≤j≤k−1. If E_j or E_(j+1) is a kernel edge, then this input edge connects two kernel blocks; its image either does not belong to the kernel cycle or has a non-cyclic edge as its pre-image, and thus cannot form the shortest path. Otherwise, both endpoints are single kernel blocks, and the corresponding values in the column are f(2j)=2u(j), f(2j+1)=2u(j)+1, hence the image is E_(k+1+u(j)).
Using (OC-L1) and E_j,E_(j+1)∉K, as well as 0≤u(j)≤k−1 and u(j)≥j−1, the assertion can be proved.

Decrementing letters cannot also directly leave B from E_(k+2), … ,E_(2k). When k has corank one, there is only a single-point kernel input, and there are no available non-kernel edge arrows. When k−1 has corank one, the single-point kernel inputs are only 0 and the two endpoints of the deleted kernel edge E_j; the only possible peripheral input edge between them is E_(k+1) when j=1 is involved, and its image is E_0. Such letter restrictions force e_(k+1)=h.
However, starting from E_(k+2), all available arrows can at most move one position to the left. Before entering the edge of the tight core, it must pass through E_(k+1), which would result in e_(k+2)≥h+1, leading to a contradiction. Therefore, such an entrance cannot exist.
More generally, any decreasing letter that forces e_(k+1)=h is excluded by the same argument.

Thus, the only possible arrow for B to leave itself comes from the permutation i↦i−1, passing through E_(k+1)→E_k. Synchronization requires the existence of this permutation letter. Tracing it step by step to the left provides an upper bound, while the aforementioned one-way obstacles yield the same lower bound. Therefore…

$$
 \boxed{e_{k+j}=e_k+j\quad(1\le j\le k),
 \qquad h\ge e_k+k\ge k+1.}\tag{OC-L2}
$$

**Eliminate all exceptional letters.** Any letter that forces e_k=h to take a certain value immediately leads to a contradiction with (OC-L2).
This rules out the remaining decreasing letters, as well as the case where a=c appears among the first category of increasing letters.
In the first case a=c−1, e_(k−1)=h is forced to be true, and E_0 serves as a kernel edge in one step; by performing a left rotation along the existing path to reach E_0 and then merging them, h≤k is obtained, which again leads to a contradiction.

Only the second type of increasing letters remain, namely E_k∈K, E_0∉K, with e_a=h being mandatory.
If a=c≥1, then on the internal edges where no kernel edge has been encountered yet, (OC-L1) ensures that the number increases by at least one each time. Starting from E_a and repeating this process, the same letter will be used at most k−a times before encountering a kernel edge; after that, it is used again for merging edges. Therefore, h=e_a≤k−a+1≤k, which leads to a contradiction.

If in a=c−1≥1 and K, there are c−1 edges other than E_k, but the number of positive integers with values less than a is only c−2. Therefore, there exists j∈[a,k−1] such that E_j is the first kernel edge with a value of at least a.
Before the number reaches at least j for the first time, each occurrence of this letter increases the number by at least one and at most a.
Starting from E_a, at most j−a times it crosses over to E_b, and then 0≤b−j≤a−1; subsequently, it rotates left b−j times to reach E_j, and after another operation involving the merging of special letters, the total length remains at most j≤k−1.
If j=a, then they would merge in one step anyway. This still contradicts h≥k+1.

The only possibilities that have not been ruled out yet are c=1, a=0, and K={E_k}. Their respective signatures are unique: they fix E_0, … ,E_(k−1) and merge E_k. If all such special letters have only this signature, then the decrease in the internal edges E_0, … ,E_(k−1) can only be achieved through left rotations. Combining (OC-L2) and e_k=1, we obtain e_0=k+2 and e_(k−1)=2k+1. This special letter also forces the formation of e_0=h, and then e_(k−1)>h, leading to a contradiction. Therefore, a synchronizing alphabet cannot lack special letters; the proof is complete.
