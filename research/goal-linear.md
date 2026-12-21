---
id: Q-LINEAR
status: conjectured
statement: "For every m≥4 and 1≤r<n−m, F_bin(n,n−m,r)=F(n,n−m,r)=min(n−r,3m−1)."
requires: [D-AVOID-COMPRESS]
---

# The linear conjecture and its singleton reduction

[Route](main-problem4.md) · Uses [D-AVOID-COMPRESS](def-avoid-compress.md)

<a id="problem4-linear-codimension-conjecture"></a>

**It is merely a conjecture and has not been proven yet; the proofs for the following auxiliary propositions will be provided separately.** For all legal parameters $m\ge4$, $q=n-r\ge m+1$, and $r\ge1$, it is proposed that

$$
 \boxed{F_{\rm bin}(n,n-m,r)=F(n,n-m,r)
             =\min\{q,3m-1\}.}                              \tag{LC}
$$

Here, $F$ represents the shortest word length that satisfies the conditions of synchronization in the automaton, the reachable image, and the independent set.**maximum value**.
Two constructions have already been provided to prove that this value represents a realizable lower bound for the maximum value in question. It does not mean that the shortest successful word length for every instance necessarily equals $3m-1$, nor does it imply that $3m-1$ can be considered a lower bound for the instance values.
For the original problem, see [Open Problem 4 of Szykuła](https://arxiv.org/pdf/2608.24245#page=4).
(LC) represents the specific candidate proposed in this project for the defined reachable image extreme value.

**Exceptions with low codimension cannot be omitted.** For $m=1,2,3$, an exact expression $\min(q,3m)$ already exists. For example, for $(n,s,r)=(4,3,1),(7,5,1),(10,7,1)$, instances that satisfy the properties of binary, strongly connected, synchronization, and reachability result in $3,6,9$, all of which are greater than $3m-1$.
Therefore, if (LC) is claimed to be a formula applicable to all positive codimensions, it has already been refuted by these three examples.
The complete candidate saturation value should be written as

$$
 b(m)=
 \begin{cases}
  3m,&1\le m\le3,\\
  3m-1,&m\ge4,
 \end{cases}
 \qquad F_{\rm bin}=F=\min(q,b(m)).
$$

The part related to $m\le5$ has already been determined; $m\ge6,q\le3m-1$ has also been matched by its lower bound and the avoidance bound. What truly remains to be verified is $m\ge6,q\ge3m$, and the first item to check is $(n,s,r)=(19,13,1)$. The candidate values seventeen and eighteen constitute counterexamples.
A general counterexample must satisfy the conditions of strongly connected, synchronization, $S=Qv$, $A\subsetneq S$, and also ensure that for any word over the original alphabet with a length less than $3m$, it neither compresses nor avoids $A$.
An example where only $c(S)\ge3m$ occurs and the protected state disappears in advance is not sufficient.
