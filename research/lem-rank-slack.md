---
id: L-RANK-SLACK
status: proved
statement: "For any word the loss at each step is at most its letter corank. When total corank equals the actual loss, every prefix step saturates that bound."
requires: [T-SATURATION-TRANSFER]
---

# Actual images and full inverse cuts: an exact general slack lemma

[Route](main-history.md) · Uses [T-SATURATION-TRANSFER](thm-saturation-transfer.md)

<a id="direct-attack-optimal-saturation-transfer--actual-images-and-full-inverse-cuts-an-exact-general-slack-lemma"></a>

**PROVED.** For ANY reset word w=u v to q, put

    C(w)=sum_(letters f of w) c(f), delta=C(w)-(n-1).

Let S=Qu be its actual prefix image and T={q}v^-1 its full suffix
preimage. Then S is contained in T, and

    0 <= |T|-|S| <= delta.

The lower subset-image bound gives |S|>=n-C(u). The fiber bound
|Xf^-1|<=|X|+c(f), obtained by summing all fiber excesses and subtracting
missing target points, gives |T|<=1+C(v). Subtraction proves the claim.
It also proves delta>=0 for every reset word. This applies to arbitrary
alphabets and strict arrivals, without actual-image heredity.

When delta=0, S=T at EVERY cut, so every full inverse cut is actual.
This equality alone does NOT prove that a multiletter phase is locally
shortest or that greedy choices are globally compatible. Permutation
letters may still cost positive length with zero corank. The next
specialization removes that problem by saturating ORIGINAL LETTER COSTS.

<a id="direct-attack-optimal-saturation-transfer--corank-one-specialization-all-optimal-policy-cuts-are-forced"></a>
## Corank-one specialization: all optimal policy cuts are forced

**PROVED.** If every original letter has rank n or n-1 and rt=n-1,
every shortest reset has n-1 strictly reducing rank-(n-1) letters.
The total corank is n-1. By the cut-gap lemma, EVERY forward prefix
equals the corresponding full inverse suffix preimage. Those sets are
actual, with cardinalities n,n-1,...,1, and every inverse stage has e=1.
Thus P=rt=n-1.

Moreover EVERY optimal actual-image policy has one-letter phases and
these same letter-level cut histories. Compose its phase words to a
length-(n-1) reset word. For each nominal edge T->S of length ell,
the corank bound implies |T|-|S|<=ell. Summing over the chain gives
n-1<=sum ell=n-1, forcing equality on every edge, exact arrivals and
one-point loss at every original letter. At the singleton end, the first
inverse letter's full preimage is actual by the preceding cut lemma,
so e=1. Its parent must equal this one-point-larger preimage. Repeating
forces each subsequent one-letter cut. Therefore adjoining permutations
preserves ALL optimal endpoint-set policy histories too, despite changing
the ambient actual-image family. This is a precise restricted invariance;
general image-policy monotonicity under adding letters remains REFUTED.
