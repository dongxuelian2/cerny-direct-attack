---
id: L-ARRIVAL-ISOLATION
status: proved
statement: "For strongly connected synchronizing |S|=n−m≥2 and x in every Sw through m letters, the merge distance to any q≠x is ≥c(S)−dist(S,q)."
requires: [D-AVOID-COMPRESS]
---

# Arrival distances, first-layer switches and isolated protected states

[Route](main-entrances.md) · Uses [D-AVOID-COMPRESS](def-avoid-compress.md)

<a id="problem4-arrival-layer-obstruction"></a>

**Analytic proof; any finite alphabet.** This section elaborates on [Short-pair isolation that necessarily contains the tight core](lem-mandatory-core.md#problem4-mandatory-core-isolation) by retaining the actual distances from the initial set to each state. It establishes the necessary conditions for goal twelve, but it has not yet been determined whether the extreme value of `(13,9,1)` is eleven or twelve; it is not required that the initial set be the reachable image of the full state set.

Suppose the automaton is strongly connected and synchronized, with the state set being $Q$, $|Q|=n$, and the initial set $S$ satisfying $|S|=s\ge2$, $m=n-s$. Let $c(S)$ denote the shortest compression length, and $d(x,q)$ the shortest merging length for different states $x,q$; define further

$$
\delta_S(q)=\min\{|u|:q\in Su\},\qquad
U_j=\bigcup_{|u|\le j}Su,\qquad
J_m=\bigcap_{|u|\le m}Su.
$$

**Distance of Arrival Lemma.** For each $x\in J_m$ and $q\ne x$, it holds that

$$
d(x,q)\ge c(S)-\delta_S(q).                         \tag{AL1}
$$

Proof: The shortest state path from set $S$ to $q$ does not pass through $S$ after the starting point and contains no repeated states; therefore, $\delta_S(q)\le m$ satisfies the condition. Take the word $u$ that achieves this distance. If $|Su|<s$ holds, then $c(S)\le|u|=\delta_S(q)$ also holds; in this case, the right-hand side is non-positive, so (AL1) follows automatically, and there is no need to continue the derivation from the compressed sets. If $|Su|=s$ holds, then because of $|u|\le m$, set $Su$ also contains $x,q$.
By appending and merging the shortest word $v$ in this pair, we obtain $c(S)\le|uv|=\delta_S(q)+d(x,q)$, and similarly, (AL1) can be derived. The proof is complete.

Strong connectivity also implies that: as long as $U_j\ne Q$, there always exists some state transition from $U_j$ that leads outside of it, hence $|U_{j+1}|\ge|U_j|+1$. Thus

$$
|U_j|\ge\min(n,s+j).                               \tag{AL2}
$$

Suppose now $n=13$, $s=9$, and $\operatorname{ac}(S,\{a\})=12$. All words with a length of at most eleven maintain nine image states and contain $a$; therefore, $c(S)\ge12$ and $a\in J_4$ also hold.
For any $x\in J_4$, if $\{x,q\}\in P_h$, then $\delta_S(q)\ge12-h$ can be obtained from (AL1). Therefore

$$
N_{P_h}(x)\subseteq Q\setminus U_{11-h},\qquad 8\le h\le11.
$$

Combining (AL2), we obtain a necessary condition that provides finer isolation than the unified $P_7$:

| short-pair graph | upper bound of the degree of any state in $J_4$ |
|---|---:|
| $P_8$ | 1 |
| $P_9$ | 2 |
| $P_{10}$ | 3 |
| $P_{11}$ | 4 |

**The arrival layer structure of the nearest neighbor.** If there is an edge in $P_8$ that touches $J_4$, then the other end $z$ must satisfy $\delta_S(z)=4$. At this point, $U_3\ne Q$, and since (AL2) determines $|U_3|\ge12$, it follows that $U_3$ must have exactly twelve states, and moreover

$$
|U_0|,|U_1|,|U_2|,|U_3|,|U_4|=9,10,11,12,13.
$$

The four external states are respectively the unique states at distances one, two, three, and four; all $P_8$ edges that touch $J_4$ share this endpoint $z$ at distance four. Each letter transition $f$ must also satisfy $\delta_S(f(q))\le\delta_S(q)+1$, because a word that reaches $q$ and then has $f$ appended to it will result in $f(q)$. This is a restriction on the common state transitions, not an assumption that the four distance levels can be independently selected.

**Coupled in size with the first layer switch.** [equality holds trajectory flag](lem-real-flag.md#problem4-local-equality-flag) It should be noted that all one-letter images belong to $\{S,T\}$, and a common new image $T\ne S$ must exist. Otherwise, each letter would remain in $S$, which would contradict the concept of synchronization and $s\ge2$. Let

$$
k=|T\setminus S|=|S\setminus T|,\qquad 1\le k\le4.
$$

Thus, $U_1=S\cup T$ has exactly $9+k$ states. Applying the strict growth argument again, traveling at most $4-k$ layers from the first layer will cover $Q$, meaning that each state satisfies $\delta_S(q)\le5-k$.
The proof for $x\in J_{5-k}$ and (AL1) still holds: simply replace both the unified reach upper bound and the necessary depth with $5-k$. Thus, $d(x,q)\ge12-(5-k)=7+k$ is also proven.

| Number of first-layer switching points $k$ | All states in $J_{5-k}$ (including $a$ ) must be isolated from each other. |
|---|---|
| 1 | $P_7$ |
| 2 | $P_8$ |
| 3 | $P_9$ |
| 4 | $P_{10}$ |

In particular, if the protection point $a$ already has neighboring points in $P_8$, then it must also have $k=1$; the only possible new state for all of them together is $T=(S\setminus\{b\})\cup\{v_1\}$. Among these, $b\in S$, $v_1\notin S$, and $v_1$ are the only states that result in a distance of one. Since $T$ is in a safe state, it can also be determined that $b\ne a$ holds true as well.

**remaining boundary.** The argument leaves open a single exchange and its four-layer arrival structure, as well as first merging of the protected point after step eight. It relates the first-layer exchange size to subsequent short-pair layers. As a necessary condition it establishes neither an upper bound of eleven nor an example of length twelve, and gives no complete thirteen-state enumeration.
