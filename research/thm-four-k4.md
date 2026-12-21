---
id: T-FOUR-K4
status: proved
statement: "For a strongly connected synchronizing DFA with n≥8 and |S|=n−4, c(S)≥12 excludes P₃ equal to K₄ plus isolates."
requires: [L-PEELING]
---

# Exclusion of P3=K4, including the 11-edge contradiction

[Route](main-four.md) · Uses [L-PEELING](lem-peeling.md)

**Later result.** The [exact codimension-four theorem](thm-four-exact.md) gives the final bound. The reduction below has its own hypotheses.

<a id="problem4-problem4-short-pair-peeling--4-exclusion-of-p3k4-including-the-11-edge-contradiction"></a>

**P4-K4-EXCLUSION — PROVED ON PAPER.** For n>=8, an (n-4)-subset of a
strongly connected synchronizing automaton with c(S)>=12 cannot have
P3 equal to K4 plus isolated vertices.

Use the established necessary condition tau(P5)<=3 from
`the codimension-four reduction`,
with its symbolic justification in
`the odd-cycle refinement`.
The new edge caps and letter-rank bound above are the other dependencies.

Suppose P3=K4[D], D={0,1,2,3}. A short-pair graph cannot plateau before
becoming complete in a synchronizing automaton, by the pair recurrence.
Since |P4|<=7, P4 is K4 plus exactly one edge. That edge cannot have both
ends outside D, since tau(P5)<=3 and covering K4 already costs three
vertices in D. Relabel it as 04. Put J=Q\D and O=Q\(D union {4}).

For every letter f, f^(-1)(D) is a clique of P4, including pairs with
equal images. At least two distinct D outputs are available because f
omits at most two outputs. Hence this fiber is either contained in D or
is exactly {0,4}. In the first case J maps injectively into J (all
immediate kernels lie inside D); thus it permutes J, and D must map into
D as well. Strong connectivity requires a letter of the second kind.

For any such crossing letter f, the three inputs 1,2,3 map outside D.
Their output cannot coincide with any J input output, since that would
be an immediate kernel outside D. There are |J|-1 outside inputs still
mapping to J, with distinct outputs. Thus 1,2,3 all map to the single
remaining t in J. The two D images f(0),f(4) are distinct. The pair they
form is not in P2, since its inverse 04 is not in P3. But P1 contains
the triangle on {1,2,3}, so this pair has the form {0,x}, x in {1,2,3}.

We claim t=4. Otherwise 4 has a unique preimage p in O. If f(0)=0,
the inverse of the P4 edge 04 gives 0p in P5, and 0 has degree at least
five, contradicting Delta(P5)<=4. If f(4)=0, its inverse is 4p, disjoint
from D, contradicting tau(P5)<=3. Thus t=4. If f(4)=0, pulling back 04
now gives all three edges 41,42,43 in P5, so |P5|>=10>8. Therefore
f(0)=0. Relabel x=1. We have

    f(0)=0, f(1)=f(2)=f(3)=4, f(4)=1,
    f|O = pi, a permutation of O,
    {0,1} not in P2.

These conclusions, with a potentially different x, hold for every crossing
letter. Strong connectivity also supplies a letter g and p in O with
g(p) in D union {4}. No O input can map into D, by the fiber alternatives
above; hence g(p)=4. Such a g cannot be a crossing letter, which would
merge p with 1,2,3 outside D. Thus g preserves D and permutes J.

Since 01 is not in P2 while all pairs in {1,2,3} are in P1, g(0),g(1)
are distinct and one equals 0. The option g(0)=0 would pull back 04 to
0p in P5, again exceeding degree four. Therefore g(1)=0 and 1p lies
in P5. Set q=pi^(-1)(p) and r=pi^(-2)(p). Successively pulling back under
f gives 4q in P6 and 1r,2r,3r in P7.

P7 therefore contains the explicitly specified edges

    binom(D,2), 04, 1p, 4q, 1r, 2r, 3r.

Here p,q,r all lie in O. Among these twelve displayed entries the only
possible repetition is 1p=1r. Thus |P7|>=11, contradicting |P7|<=10.
This completes this branch without any search over thirteen-state DFAs.
It is a reconstructed explicit branch, not an identification of the
unavailable earlier conversation's unnamed P7 branch.

<a id="problem4-problem4-short-pair-peeling--finite-controls-and-reproduction"></a>
## Finite controls and reproduction

The separate scripts under `scripts/problem4/upper_bound/` are supporting finite checks,
not formal verification of the uniform arguments:

- `problem4_peeling_controls.py` checks literal hole sets and the ordering
  condition for all 41,031 qualifying labeled graph/parameter instances
  through six vertices, and the K_(3,4) sharpness control on thirteen states.
- `problem4_k4_controls.py` verifies the forced inverse edges for all 40,320
  permutations of the eight outside states at n=13, with p normalized to 5.
  Exactly 10,080 configurations yield eleven distinct displayed edges and
  30,240 yield twelve. It also checks the 48 admissible local g alternatives.

Run the commands and review exact scope in the
[continuation audit](note-peeling-audit.md#problem4-problem4-continuation-audit). The paper proof,
not these finite controls, supplies the all-n statements.

## Verification sources

- [problem4_peeling_controls.py](../scripts/problem4/upper_bound/problem4_peeling_controls.py)
- [problem4_k4_controls.py](../scripts/problem4/upper_bound/problem4_k4_controls.py)
