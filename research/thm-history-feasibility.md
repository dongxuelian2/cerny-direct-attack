---
id: T-HISTORY-FEASIBILITY
status: proved
statement: "A distinct singleton-to-Q history is realizable as a globally shortest inverse history iff nonempty subsets admit monotone integer labels in [lo,hi], zero on singletons, and each step has a realizing map a with f(T)≤1+f(Ta) for every nonempty T."
requires: [L-BOOLEAN-CAPACITY]
---

# FH1: global shortcut inequalities and an exact alphabet feasibility reduction

[Route](main-history.md) · Uses [L-BOOLEAN-CAPACITY](lem-boolean-capacity.md)

<a id="direct-attack-fh1-global-shortcut-labels"></a>

**Paper lemma; finite candidate check.** The objective is the full
shortest-history inequality `L <= (n-1)(d-1)`, with the dimension of
the real span of every inverse suffix indicator, including both
endpoints. The general inequality remains open.

Let a globally shortest reset word have length L and full inverse
history S_0,...,S_L, with S_0={q}, S_L=Q. Write r(T) for the minimum
length of a word sending a nonempty set T to any singleton. Then

    r(S_i)=i.

Indeed the length-i suffix resets S_i. The complementary prefix sends
Q into S_i; any reset of S_i of length less than i would shorten the
global reset. In particular, for every original word u,

    S_j u ⊆ S_i  =>  j <= i+|u|,                         (FH-A)

and if S_j u is a singleton, j <= |u|. These inequalities include
words whose intermediate inverse images leave the history span.
They also show that S_j ⊆ S_i forces j <= i.

**Exact finite feasibility theorem.** Fix Q and a candidate sequence
of distinct nonempty sets S_0,...,S_L with singleton S_0 and S_L=Q.
For every nonempty T define

    lo(T)=max({0} ∪ {i:S_i ⊆ T}),
    hi(T)=min({L} ∪ {i:T ⊆ S_i}).

The candidate is the full inverse history of a globally shortest
reset in some DFA on Q with arbitrary finite alphabet if and only if
there is an integer labeling f of all nonempty subsets satisfying:

1. lo(T) <= f(T) <= hi(T), and f({p})=0 for every p;
2. f is monotone under inclusion;
3. for each i<L there exists an actual map a_i:Q→Q with
   a_i^{-1}(S_i)=S_{i+1} and, simultaneously for every nonempty T,

       f(T) <= 1+f(T a_i).                              (FH-B)

For necessity use f=r, which is monotone, bounded by L, and satisfies
(FH-B) by concatenation. Its history labels equal the indices by the
preceding lemma. For sufficiency take the alphabet consisting of the
selected maps. The reverse-order word a_{L-1}...a_0 sends Q into S_0
and has the prescribed full inverse history. From (1), f(Q)=L.
Telescoping (FH-B) along any reset word, ending at a singleton of
label zero, gives length at least L. This proves exact feasibility.
For fixed f each step admits an independent single-map feasibility
test; the common label f enforces compatibility for every mixed word.
The theorem allows all DFAs; strong connectivity is a separate
constraint if required for a restricted version.

**History-space graph.** For a fixed DFA and a real space W containing
a shortest full history, use the nonempty Boolean vertices of W as
nodes. Insert a unit edge X→Y whenever Y ⊆ a^{-1}(X) for an original
letter a. Start at all singleton vertices of W. The shortest graph
distance to Q equals the reset threshold: a path gives an actual
reset by reverse-order concatenation and containment, and the actual
shortest history supplies an equality path. In particular, a shortcut
may use a preimage outside W through a contained Boolean vertex.
For a partition space with blocks B, this edge test uses the
universal block preimage: B is admitted precisely when every state
of B maps into the target union. The finite alphabet action is then
a set-valued block relation with at most |B| destination blocks per
source block. Exact historical edges require the whole preimage to
equal the prescribed union. This keeps both containment shortcuts
and actual source-block capacities in the reduction.

**Mixed-letter obstruction in the first balanced proper-rank case.**
Take n=6, d=5, the balanced space x0+x1=x2+x3, and q=4.
The refined capacity bound leaves the single problematic length 21.
Use six-bit masks (bit p denotes state p). One candidate saturation
order, obtained by searching orders compatible with individual
letter-power inequalities, is

    16,5,6,10,48,9,37,41,21,25,38,42,22,26,58,57,53,15,54,47,31,63.

It uses every nonzero balanced Boolean vertex except the unused
singleton 32. Its span has dimension five: the three core vectors
5,6,9 are independent, and 16 and 48 supply the two free coordinates.

For a map a impose (FH-A) for u=a^k, 1<=k<=7, at all history
vertices and also at every singleton seed (with label zero).
Exhausting all 6^6=46656 actual maps leaves 115 maps satisfying these
conditions. The numbers realizing the successive exact inverse steps
are

    1,1,11,8,4,1,7,9,7,4,6,7,7,1,1,11,8,4,3,3,2.

Every step therefore has a witness under the individual-power
relaxation. The first two steps force, respectively,

    a=(4,1,4,0,0,1),  b=(4,2,0,5,3,1).

But S_11={1,3,5} and S_8={0,2,4}, and

    S_11 ab={2,4} ⊆ S_8.

This contradicts 11<=8+2. Thus this particular saturation order is
impossible over any alphabet, despite passing all the stated
individual-power tests. The exact finite check enumerates every
six-state map and verifies the forced maps and the mixed shortcut:

    python3 run.py script scripts/direct_attack/check_fh1_shortcuts.py

The next proof target is to control the common label in (FH-B) from
the geometry of W, or to exclude every remaining candidate in the
first proper-rank case by the mixed-word condition. The finite check
above covers one specified history order, while the feasibility
theorem applies to arbitrary dimensions and histories.

## Verification sources

- [check_fh1_shortcuts.py](../scripts/direct_attack/check_fh1_shortcuts.py)
