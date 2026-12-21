---
id: T-UNIQUE-MAXIMUM
status: proved
statement: "For synchronizing P_h, h≥1, with unique maximum independent set M of size α≥3 and β independent (α−1)-sets outside M (exceptions), all (α−1)-sets satisfy c(S)≤h+β+3."
requires: [L-PREFIX-GROWTH]
---

# Exit bounds near a unique maximum independent set

[Route](main-short-pairs.md) · Uses [L-PREFIX-GROWTH](lem-prefix-growth.md)

<a id="problem4-unique-maximum-paper-bound"></a>

**Theorem under synchronization.** Suppose $G=P_h$ with $h\ge1$ has a unique maximum independent set $I$, and $s=\alpha(G)-1\ge2$. Let $\beta$ count independent $s$-sets outside the family of subsets of $I$. Every $s$-set $S$ satisfies

    c(S) ≤ h+β+3.

The set $I$ cannot be independent in $P_{h+1}$. Otherwise each letter maps it injectively to a maximum independent set of $G$, so uniqueness gives $If=I$, contradicting synchronization. Fix a new edge in $I$. Among the $P_{h+1}$-independent $s$-sets, at most two lie in $I$ (delete an endpoint of this edge), and at most $\beta$ lie outside, for a total of at most $\beta+2$. If $c(S)\ge h+\beta+4$, the images through depth $\beta+2$ are all independent in $P_{h+1}$, yet (PFX) gives $\beta+3$ distinct images.

**Deleting a matching.** Take $K_{b+1,b}$ with any matching deleted and isolates adjoined, $b\ge3$. Let $I$ be the larger part with all isolates. An independent set meeting both parts has at most two core points, since each point has at most one non-neighbour opposite it. Hence $I$ is uniquely maximum and the only independent $(\alpha-1)$-set outside $I$ is the smaller part with all isolates. Thus $\beta=1$. The unconditional unique-maximum theorem gives $h+4$, and (SE2) saves another step. Indeed, a nonindependent $\alpha$-set of size $b+1+|J|$ takes $x,y\ge1$ points from the two parts with $x+y\ge b+1$. The deleted matching removes at most $\min(x,y)$ edges, leaving at least

$$
 xy-\min(x,y)\ge b-1\ge2
$$

edges. Hence (SE0) holds with $p=1,\beta=1$, giving the stronger estimate

$$
 \boxed{c(S)\le h+3.}                                  \tag{UMM}
$$

For $b=3,h=7$ this gives ten steps across all named later domains of both corresponding cores with a matching deleted. In general a unique maximum set with (SE0) improves $h+\beta+3$ to $h+\beta+2$. Without (SE0), use the unconditional estimate.
