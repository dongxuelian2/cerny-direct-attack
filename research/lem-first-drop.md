---
id: L-FIRST-DROP
status: proved
statement: "In a strongly connected synchronizing DFA let S be a proper reachable k-set. Every phase attaining e(S) from a larger reachable T drops to size ≤k on its first letter. For B_k={Tx:T reachable, |T|>k, x a letter, |Tx|≤k}, e(S)=1+min{|v|:Uv⊆S for some U∈B_k}."
requires: [D-IMAGE-EXTENSION]
---

# First-drop normal form and exact singleton policy propagation

[Route](main-extension.md) · Uses [D-IMAGE-EXTENSION](def-image-extension.md)

<a id="direct-attack-first-drop-image-policy"></a>
<a id="direct-attack-first-drop-image-policy--first-drop-normal-form-and-exact-singleton-policy-propagation"></a>

**PROVED on paper for every SC synchronizing DFA with n>=2, every finite alphabet.**
These are structural equalities for actual reachable images and the all-tie
image policy. No new n-only reset upper bound or Cerny proof follows.
Priority of the precise policy equalities remains OPEN. One-step inverse
seeds themselves are established, not a new algorithmic idea.

Use right actions, R={Qv}, and delta(T,S)=min{|w|: T w subset S}.
Assume n=|Q|>=2 throughout. At n=1, rt=P=0 and Cerny's bound is trivial;
the seed set is empty, so none of the nonempty-seed formulas is asserted.
For proper S in R, k=|S|, let e(S)=min_(T in R, |T|>k) delta(T,S).
G(S),W(S) use the minimum/maximum future tail over every T attaining e(S),
with G(Q)=W(Q)=0. Rank jumps and strict terminal subsets are permitted.

<a id="direct-attack-first-drop-image-policy--every-shortest-phase-crosses-the-target-rank-in-its-first-letter"></a>
## Every shortest phase crosses the target rank in its FIRST letter

If |T|>k and w=xv attains e(S), then |T x|<=k. Otherwise T x is another
ACTUAL image of size >k, and its suffix v transports it into S in e(S)-1
letters, contradicting the definition of e(S). Thus x is nonpermutational
on T. All cardinality losses after that first drop are still allowed.

Define the boundary family

    B_k={U=T x: T in R, |T|>k, x a letter, |U|<=k}.

Put d(U,S)=min{|v|: U v subset S}. Then

    e(S)=1+min_(U in B_k) d(U,S).                       (1)

Indeed, every shortest phase has this boundary form, and every listed
boundary edge is an actual larger-image witness. If d(U,S)=e(S)-1, then
EVERY parent T of that boundary edge is an allowed policy endpoint:
delta(T,S)<=1+d=e(S), and global minimality excludes strict inequality.
Conversely every allowed endpoint supplies such an edge. Consequently
G/W tails are exactly min/max over the parents of winning boundary images.
This is a universal characterization, not merely a selected normal word.

<a id="direct-attack-first-drop-image-policy--singleton-seeds-and-exact-nearest-seed-formulas"></a>
## Singleton seeds and exact nearest-seed formulas

Let H={p: T x={p} for some T in R, |T|>=2, letter x}. H is nonempty:
the last letter of a shortest reset merges its preceding actual image.
Let D(p,q) be ordinary state-graph distance and

    d(q)=min_(p in H) D(p,q),
    N(q)={p in H: D(p,q)=d(q)}.

Boundary (1) for k=1 gives e({q})=1+d(q). In particular H is EXACTLY
the set of singleton targets with e=1; an ordinary fiber with two states
is not sufficient without a reachable image inside that fiber.

All shortest extension endpoints into q are precisely the actual images
merged in one letter to some p in N(q). Therefore

    G({q})=d(q)+min_(p in N(q)) G({p}),
    W({q})=d(q)+max_(p in N(q)) W({p}).                 (2)

At a seed p, e=1 and G/W are 1 plus min/max tail over its one-letter
merged images; substitution proves both equalities with every tie included.
This implies the global normal form

    P=min_(q in Q) G({q})=min_(p in H) G({p})
     =1+min{G(T): T in R, |T|>=2, T x singleton}.       (3)

Thus an optimal image policy ALWAYS starts with a one-letter phase.
Longer initial singleton phases are unnecessary for the global minimum.
This does not make later image phases optimal reset prefixes or prove a
square budget. It explains why C_n's larger worst singleton values come
from initial state distance, while allowing independent future-tie losses.

In particular a POLICY square failure is equivalent to G(T)>=(n-1)^2
for EVERY actual image T merged by one letter. An actual Cerny counterexample
must satisfy this condition because rt<=P. The converse for rt is not
asserted. This isolates the missing budget on actual kernel-contained images;
it does not make their ordinary reach words or G tails free.

The nearest-seed constraint in (2) is essential. An unrestricted minimum
min_p[G(p)+D(p,q)] is a valid reset-to-q upper witness but can be smaller
than G(q). The retained n4 state-edge obstruction has G(0)=2,G(1)=4 and
D(0,1)=1, while 1 is itself a closer seed. Thus ordinary weighted shortest
state paths do not equal the restricted policy recurrence.

<a id="direct-attack-first-drop-image-policy--largest-seed-is-a-stronger-refuted-optimality-restriction"></a>
## Largest seed is a stronger, refuted optimality restriction

Let kappa=max{|T|: T in R, T x singleton}. Define

    F_kappa=1+min{G(T): T merged by a letter, |T|=kappa}.

Always P<=F_kappa, but equality is REFUTED at state-minimal n4 over ANY
alphabet, already ternary:

    a=[0,0,0,3], b=[3,0,1,2], c=[3,0,1,3].

Here kappa=3, P=rt=2, F_kappa=4. Qac={3}; its first actual image is
{0,3}, a one-letter merge source. The only maximum source is {0,1,2},
merged by a. It has G=3, so insisting on it pays 4. Full actual reachability,
all distances and words are checked. At n<=3, either a constant letter
gives kappa=n and both costs 1, or every merged image has size 2, so (3)
gives equality. This proves arbitrary-alphabet state minimality.

The binary first failure is n5:

    a=[0,0,0,0,1], b=[4,1,1,2,3], kappa=3,
    P=rt=2, F_kappa=3.

Complete distinct-letter binary covers through n4 exclude earlier binary
failures; unary/duplicate letters cannot be SC synchronizing at n>=2.
Largest-seed square existence F_kappa<=(n-1)^2 remains OPEN. It is stronger
than the original global policy square conjecture, not a proved reduction
preserving optimality.
[An unbounded penalty for insisting on a largest seed](thm-largest-seed.md#direct-attack-maximum-seed-penalty-theorem) strengthens this to an unbounded additive
and multiplicative penalty: rt=P=2 but F_kappa=n-2 for every n=6h.
[Inclusion-maximal seeds and antitone policy tails both fail](fail-antitone-tail.md#direct-attack-seed-inclusion-obstructions) refutes the weaker inclusion-maximal
restriction at arbitrary-alphabet state minimum n5, and antitonicity of G
at state minimum n4. Neither negative statement refutes a square guarantee.

Nor can all future ties be ignored: the retained binary n6 extremal

    a=[0,1,2,4,3,3], b=[1,3,5,0,2,4]

has kappa=2, the ONLY seed target 3, P=rt=25 but W({3})=26. Thus even
largest one-letter seeds can exceed the square under worst ties. This
strengthening is binary-minimal n6 by the complete covers through n5.
The best-policy square conjecture remains intact. A concrete worst-tie
word and phase chain are independently checked, not just a scalar value.

<a id="direct-attack-first-drop-image-policy--attribution-and-limits"></a>
## Attribution and limits

The image-extension proposal and singleton inverse-search seed convention
are known from [Kisielewicz--Szykula, Sections 3.1 and 4](https://arxiv.org/pdf/1608.01268).
Their ordinary inverse seed definition and the present actual-image
capacities are not silently identified. The exact all-tie formulas above
are proved here; priority remains OPEN. No new Lean theorem. Complete and
sampled search scopes are recorded separately in the accompanying audit.

## Open problems for shortest phases

<a id="direct-attack-literature-and-bottlenecks--sharpened-open-target"></a>
## Sharpened open target

**Ferens--Szykula (2025 manuscript revision).**
[Primary manuscript](https://arxiv.org/html/2208.05956v5), Lemma 3.2 and
Theorem 5.7, gives union transfer and a quadratic reaching bound when
all sets larger than the target are reachable. This is a known
conditional/class result. [Local rank potential and union transfer](fail-local-potential.md#direct-attack-local-image-potential-obstruction) identifies
the unreachable inverse fiber piece defeating direct capacity transfer.
No completeness hypothesis is removed. The circular policy formula and
finite policy obstructions retain OPEN priority.

The missing statement is a compatibility theorem: choose useful images,
kernel words and prefix/suffix histories together, while charging the FULL
transport and word lengths. It must bypass the prescribed-kernel quadratic
obstruction and permit non-greedy choices. No inequality closing that global
cost at (n-1)^2, or even at o(n^3), has been proved here.

Per-image rank potential, capacity union transfer, singleton averaging
and one-edge singleton policy transport are now separately refuted.
Allowing arbitrary phase lengths makes the recurrence equal the original
exact shortest-word problem and supplies no bound in n.
