---
id: L-ITERATED-RANK
status: proved
statement: "For a synchronizing DFA, |S|=n−m≥2 and a length-a word of corank d≥1, c(S)≤a if d>m and c(S)≤2^(m−d)(a+d+2)−1 otherwise."
requires: [L-PEELING]
---

# Iterated rank loss and stable powers of short words

[Route](main-short-pairs.md) · Uses [L-PEELING](lem-peeling.md)

<a id="problem4-general-rank-descent"></a>

**Analytic proof, all parameters involved.** In this section, the previous rank-transitivity lemma will be applied iteratively. It is not claimed that this represents the exact boundary of Problem 4, nor is it required that the automaton be strongly connected or that S be reachable. Assume that the automaton is synchronizing…
For |S|=n−m≥2, a non-empty word over the original alphabet u has a length of a and a corank of n−d, where d≥1.
then

$$
 c(S)\le
 \begin{cases}
 a,&d>m,\\
 2^{m-d}(a+d+2)-1,&1\le d\le m.
 \end{cases}\tag{RD1}
$$

When d>m is applied directly, u is obtained. In the case of d=m, the rank transitivity lemma leads to a+m+1, which is exactly equal to (RD1).
If d<m, then the proof of this lemma provides a word |v|≤d+1 such that v u can compress Qu.
Therefore, the length of u'=u v u is at most 2a+d+1, and its corank is d'≥d+1.
Induction for m−d: When d'>m, u' directly compresses S, and its length does not exceed (RD1); otherwise, the right-side expression is monotonically non-increasing with respect to d', hence

$$
 c(S)\le 2^{m-d-1}\bigl((2a+d+1)+(d+1)+2\bigr)-1
       =2^{m-d}(a+d+2)-1.
$$

Here, u, v, and u' are all words composed of original letters; there is no charge based on the number of letters in a long word.
When the obtained bound is worse than the bound of Frankl–Pin, only the smaller of the two should be taken.

There is also an enhancement regarding the stable rank using u. Suppose the rank of some power of u is at most equal to n−m, and 1≤d≤m ... The rank of the image of a finite transformation strictly decreases in each step before reaching stability. If Qu^j and Qu^(j+1) are of equal size and the latter is contained within the former, then the sets are equal, and the rank will not decrease further thereafter.
Therefore, at most to the power of m−d+1, it will reach a rank of n−m or lower. Applying rank transitivity once more, we obtain

$$
 \boxed{c(S)\le (m-d+1)a+m+1.}\tag{RD2}
$$

Therefore, if the candidate for ac(S,A)≥L satisfies (m−d+1)a+m+1<L, then the stable rank of u must be at least equal to n−m+1.
This is the case**each actual short word** It is a necessary condition and can be used in compound words; however, it is not allowed to iterate over the letters in anonymous output reductions that represent only a single step in order to perform such checks.

For example, in the cases of m=5 and target L=15, (RD1) excludes letters with a corank of at least four; (RD2) further clarifies that for any actual word of length two or more with a corank of at least two, its stable rank must be at least n−4.
For words with a corank exceeding five, they are directly excluded after compression.
This restriction alone cannot determine the value of F(r+15,r+10,r); its current value is set to fourteen by [Complete exclusion for codimension five](thm-five-exact.md#problem4-five-exact-fourteen).

`check_rank_descent.py` Use the ordinary subset BFS to compare the 31976 -th rank decrease bound and the 12294 -th stable power bound on the 568 synchronizing inputs. The inputs include all synchronous binary automata with two or three states, those ranging from C4 to C9, as well as the newly generated (16,11,1) two-piece instances; the latter are also checked for their exact ac=14 values, arrival words, and reset words. The complete set of conclusions drawn here is based on the aforementioned proof, and the finite checks are merely intended to verify the boundaries and implementations.

```sh
python3 run.py script scripts/problem4/check_rank_descent.py
```

## Verification sources

- [check_rank_descent.py](../scripts/problem4/check_rank_descent.py)
