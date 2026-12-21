---
id: L-CERNY-CYCLE
status: proved
statement: "In the standard Černý automaton of odd order N=2k+1,k≥2, the distance of {x,x+δ}, 1≤δ≤k, is (δ−1)N+t+1 where 0≤t<N and x+t≡N−1 mod N."
requires: [D-AVOID-COMPRESS]
---

# Exact pair distances in Černý automata and sharpness on seven vertices

[Route](main-odd-cycles.md) · Uses [D-AVOID-COMPRESS](def-avoid-compress.md)

<a id="problem4-odd-cycle-cerny-sharpness"></a>

**Paper-based calculation; this is a compressed lower bound, not the lower bound of avoid-or-compress.** Let the two letters of the automaton N=2k+1, k≥2, Černý be a:x↦x+1 (mod N ) and b:N−1↦0, while all other states remain unchanged. For each unordered pair of letters, uniquely select x and 1≤δ≤k such that their sum modulo N results in {x,x+δ}; further, let t be the integer among 0, … ,N−1 that satisfies x+t=N−1 (mod N ). Then…

$$
 \boxed{\operatorname{dist}(\{x,x+\delta\})=(\delta-1)N+t+1.}
 \tag{OC-C1}
$$

The upper bound is given by a^t b(a^(N−1)b)^(δ−1). The lower bound can be directly obtained using the point-to-point potential function H on the right side.
a Each time, t is decreased by one, or it jumps to N−1 when t=0 is reached; therefore, H can decrease by at most one.
When point b does not touch point N−1, H is maintained; it merges with {N−1,0}, resulting in H=1.
For {N−1,y}, 1≤y≤N−2, there are three cases: when y≤k−1, H decreases by exactly one; when y=k, H increases by k; when y≥k+1, H increases by N. Thus, each letter causes H to decrease by at most one, and the resulting potential after combination is zero. This proves the lower bound for all words, leading to (OC-C1). The distance calculation on this standard automaton does not involve any priority considerations.

The distance between C_N: δ=1 formed by pairs of (OC-C1) and P_N that are physically adjacent is 1, … ,N, while the distance between δ≥2 and its adjacent points is at least N+1. For any maximum independent set k- of C_N, there is one cycle with a length of three separating adjacent selected points, and all others have a length of two. There are k−1 such starting points with a length of two; among these, the interval between them on the cycle is five in all cases, while for the remaining ones, it is two. When k=2, it is the only one with an interval of five. Therefore, among the last five positions, there must necessarily be one starting point with a minimum length of t≤4.

When k≥3, for any other point pairs δ≥3, the merging distance is at least 2N+1>N+5. Therefore, the shortest compression length of any maximum independent k- set is N+1 plus the minimum t of the distances between the starting points of these pairs, which is at most N+5. When k=2, there is only one pair of points, and the same conclusion follows directly from (OC-C1).
The length of the set S0={0,2, … ,2k−2} starts from 0,2, … ,2k−4, with the smallest value being t=4. Therefore…

$$
 \boxed{\max_{S\text{ is a }C_N\text{ maximum independent set }}c(S)=N+5.}\tag{OC-C2}
$$

When k=3 and h=N=7 hold, (OC-C2) yields c(S0)=12=h+k+2, thus it is indeed possible to achieve equality holds for the upper bound of the uniform odd-cycle length at least for seven cycles. When k=2 is considered, the result is ten, which is greater than h+k+2=9, providing a concrete counterexample that demonstrates the inability to extend this result to five cycles. In the case of k≥4, there is still a gap between this construction and (OC-ALL) as well as k−3; therefore, it cannot be regarded as a matching construction that applies to all cycle lengths. Moreover, c(S0) cannot be simply equated with ac(S0,A): rotating the letters may allow for earlier avoidance of A, and this section does not provide a lower bound for the matching in the unsolved region of the original Problem 4.
