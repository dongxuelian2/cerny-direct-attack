---
id: T-PRESCRIBED-COORDINATE
status: proved
statement: "Under (AG1), for a,q∈Q and at most h≥1 companions b with μ(a,b)>H, let ∅≠F and |Ft|≤j, j≥1. If L=(2hj+1)(Δ+|t|+4hj(2n+|v|)) satisfies L+|t|≤H≤B, some |w|≤L sends a to q and all companions outside F, even if they merge with each other."
requires: [T-PAIR-FANS]
---

# Averaging with one prescribed coordinate

[Route](main-pair-orbits.md) · Uses [T-PAIR-FANS](thm-pair-fans.md)

<a id="global-conditional-spreading"></a>

The same growth argument allows a simpler budget for a bounded
output set. Work with a distribution of prefixes for which the
first input has **one deterministic image**. Each use of [(AG2)](thm-pair-fans.md)
spreads one part of the remaining row while keeping this
property. The spread previously obtained persists under every
allowed continuation.

**Theorem LXXIII.** Assume [(AG1)](thm-pair-fans.md), put $l=2n+|v|$, and let
$a,q\in Q$, $C\subseteq Q\setminus\{a\}$, $|C|\le h$,
$h\ge1$. Let $F$ be nonempty and $|Ft|\le j$ for some word $t$
and integer $j\ge1$. Set
$$
             L=(2hj+1)(\Delta+|t|+4hj l).
$$
If $L+|t|\le H\le B$ and $\mu(a,b)>H$ for each $b\in C$,
there is a word $w$ with
$$
                 |w|\le L,\qquad aw=q,\qquad Cw\cap F=\varnothing. \tag{AG12}
$$
The points of $C$ may merge with one another.

*Proof.* Suppose every word of the stated length taking $a$ to $q$
sends at least one companion into $F$. Start with the empty word
and the row $\mathbf1_C$. As the prefix law changes, keep its
expected companion row split into an unused part and portions
already spread. All prefix choices in a given law take $a$ to the
same point. Track an upper bound $s$ on the lengths used so far.
A portion of mass $b$ already spread contributes at most
$b j/m$ to $F$ after **any** further word of length at most
$L-s$, where $m=4hj$. The property is preserved by appending
any independent random word, increasing $s$ by its length bound.
Initially the unused row has mass $|C|$.

Route the common first point to $q$ in at most $\Delta$ letters.
By the supposition the total expected count in $F$ is at least
one. The spread portions contribute at most $h j/m=1/4$.
Since $|Ft|\le j$, one fibre of $t$ on $F$ carries unused mass
at least $3/(4j)$.
Append $t$ to all prefixes and add its cost to $s$. At the
point $z$ receiving that mass set aside $1/(2j)$ units of the
unused row. The pair $(qt,z)$ occurs for at least one original
companion in a realization of this law. Thus its merge time
exceeds $H-s$.

Use [(AG2)](thm-pair-fans.md) with horizon $H-s$ and $i=m-1$ on $(qt,z)$. Append
an independent uniform choice from its $m$ words, charging
$(m-1)l$ letters. All new first images coincide. The part
set aside is now uniform on $m$ points independent through
the remaining horizon. For every allowed continuation followed
by $t$ these points still have distinct images, since
$L+|t|\le H$. At most $j$ can therefore reach $F$ before the
final $t$. This proves the required bound on the new spread
portion. The use of a common independent choice transports
the whole row and preserves all earlier bounds.

The budget permits $2hj+1$ steps, each setting aside
$1/(2j)$ unused mass, exceeding the initial mass at most $h$.
This contradiction proves (AG12). $\square$

## Quadratic cost of simultaneous exclusions

[Theorem LXXIII](#global-conditional-spreading)
improves the budget for bounded targets. Regard the companions
as $h$ units of mass. Maintain a law on prefixes with one
deterministic first image. Route it to $q$. If every such word
has a companion in $F$, the expected count there is at least
one. A portion spread uniformly over $4hj$ independent points
can contribute at most $1/(4h)$ of its mass after any further
word in budget, where $|Ft|\le j$. All spread portions together
contribute at most $1/4$. Append $t$ and find at least $1/(2j)$
unused mass at a single point. Use [(AG2)](thm-pair-fans.md) on this point and the
common first image to spread this mass, with one new common
first image. Earlier portions maintain their bounds because
the appended choice is independent of the prefix. The unused
mass runs out within $2hj+1$ steps. Only separation of each
companion from the first point enters the proof.

Thus [(AG13)](cor-quadratic-exceptions.md) replaces the polynomial of degree $k+1$ in [(AG9)](thm-many-exceptions.md)
by $h^2(n+|v|)+h|t|$ for fixed $j$. With $t$ empty the
resulting lower bound for $h$ is $n^{\xi/2-o(1)}$ in the
setting of [Theorem XLIX](thm-polynomial-relation.md). Taking $F$ itself as the destination
set recovers selection of a specified exceptional point.
The finite checks below test the local combinatorial steps.
The transport of an independent portion through all subsequent
random choices is a separate proof step in Theorem LXXIII.
