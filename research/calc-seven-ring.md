---
id: C-SEVEN-RING
status: computer-assisted
statement: "For the nine-point channel and seven-cycle family, all 317,520 base cases and all channel permutations satisfy ac≤13 for any nonempty protected subset of the indicated eleven-point S."
requires: [C-EVEN-CHANNEL]
---

# Ring and channel exclusion at codimension five

[Route](main-entrances.md) · Uses [C-EVEN-CHANNEL](calc-even-channel.md)

<a id="problem4-ring-channel-higher-defect"></a>

The above reduction of short words is applicable to general p point channels P={0, … ,p−1} and u point cycles U={p, … ,p+u−1}. Let a cycle on U and perform any permutation on P; choose any two of b(0)=p, b(i)=i−1 ( 1≤i<p ), and U to map into p−1, and bijection the remaining inputs into U\{p,z}, where z∈U\{p}. Take S=P and any two cycle points, then

$$
 n=p+u,\qquad s=p+2,\qquad m=u-2,\qquad q=p+u-1\quad(r=1).
$$

There are C(u,2)(u−1)(u−2)!=u!(u−1)/2 different b in total, and the initial set contains C(u,2) items.
The initial images of all a^i b^j remain independent of channel permutations; the argument regarding the two occurrences of b within cycles in the second phase is also preserved word for word. Therefore, it is possible to thoroughly check whether these two types of word forms have covered some parameter family without first having to enumerate all p! possible channel permutations. If there are still word forms that have not been covered, it can only be concluded that the screening is insufficient; such cases cannot be regarded as actual instances of long-safe words.

**Complete and finite result.** At (p,u)=(9,7), n=16, s=11, m=5, q=15.
The 15120 b and 21 initial sets together constitute 317520 basic cases.
For each case, the sequences of length at most thirteen a^i b^j have either been compressed S or combined in such a way as to avoid each individual point in S. Therefore, for all 9! channel permutations and any non-empty A⊆S, it is always possible to find an appropriate ac(S,A)≤13.
This check took 2.497 seconds, and all basic cases were independently verified again using point-by-point transition and another channel permutation method.
It is not required that S be reachable or that the automatons be synchronized; when a|P can be non-permutative, a single-letter a constitutes a compression of S.

Shorter similar screenings did not yield an upper bound of twelve: For the first word type with a length of at most twelve, there are 504 cases where a single-point marker remains; the second word type covers 502 of these cases, leaving two word types still intact. This does not prove that their value of ac can reach thirteen. With the current parameters, this family even fails to meet the lower bound of fourteen, which has already been proven by another family. Therefore, it cannot be used to address the [14,15] gap regarding the universal values of m=5 and q=15.

The same ring channel program is used for implementation. `--screen-powers u p L` checks for words whose length is less than L.
The current implementation of dense subsets imposes restrictions p+u≤20, p≥u−2, u≥4, and L≥u; these represent the operating range, rather than upper bounds on the number of states that hold the short-word reduction theorem in general.

```sh
python3 run.py script scripts/problem4/probe_even_ring_channel.cpp 1 --screen-powers 7 9 14
python3 run.py script scripts/problem4/probe_even_ring_channel.cpp 1 --screen-powers 7 9 13
```

## Verification sources

- [probe_even_ring_channel.cpp](../scripts/problem4/probe_even_ring_channel.cpp)
