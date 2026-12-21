---
id: T-SELECTOR-EXTENSION
status: proved
statement: "For each p≥2 the three-level selector encoding on N=6p+3 states has an actual p-image T′ with e(T′)=(3p²+10p−4+(p mod 2))/2=N²/24+O(N)."
requires: [T-FIXED-ALPHABET]
---

# A binary encoding preserving the actual-image predicate

[Route](main-extension.md) · Uses [T-FIXED-ALPHABET](thm-fixed-alphabet.md)

<a id="direct-attack-fixed-alphabet-quadratic-image-extension--a-binary-encoding-preserving-the-actual-image-predicate"></a>

Here is a general coding lemma, proved explicitly because image reachability
and larger-parent capacity must survive the alphabet reduction. Let an
original alphabet be x_0,...,x_(h-1), h>=2, and assume union_i Qx_i=Q.
This assumption holds for every strongly connected DFA with n>=2.
On Q'=Q x {0,...,h-1} use TWO original letters

    0:(q,i) -> (q,i+1 mod h);
    1:(q,i) -> (q x_i,0).

Before the first 1, the full image is Q'. That first 1 has image Q x {0}
because of the stated union condition. Every later actual image is pure,
R x {i}, where R is an original actual image. Conversely, starting with
that first 1, codes 0^j 1 realize every original x_j on a pure selector-0
image, and trailing 0's realize every selector. Thus EXACTLY

    R_binary={Q'} union {R x {i}:R original actual, 0<=i<h}.             (11)

For a proper original actual target S, every larger binary actual source
is either full Q' or a pure R x {i} with |R|>|S|. A word from a pure
source decodes its successive 1's into an actual original word Ru contained
in S. From the full source its first 1 produces Q x {0}; the remaining
decoded word must take this larger original actual source into S. Therefore

    e_binary(S x {0})>=e_original(S).                  (12)

There is also an exact weighted characterization. Pure R x {i} is an
actual source for EVERY selector i, so the first decoded letter can be
selected with one 1 and no preceding 0. After every 1 the selector is 0;
the next x_j costs exactly j+1 original binary letters. Superfluous selector
cycles and trailing 0's cannot improve entry into selector 0. Starting
from Q' cannot beat the already eligible source Q x {0}. Consequently

    e_binary(S x {0})=
      min [1+sum_(ell=2)^m(index(x_ell)+1)],             (13)

where the minimum is over ALL original actual R with |R|>|S| and ALL
nonempty original words x_1...x_m transporting R into S. This is an exact
local phase-cost identity, not a statement about the full reset history.
It also gives e_binary<=1+h(e_original-1). All parent cardinalities in
(11)--(13) are actual; mixed nonactual selector sets are never added as sources.

<a id="direct-attack-fixed-alphabet-quadratic-image-extension--exact-fixed-binary-quadratic-obstruction"></a>
## Exact fixed binary quadratic obstruction

Apply this coding with

    h=3,       x_0=c, x_1=b, x_2=a,       N=3(2p+1)=6p+3,
    T'=T x {0}.

Equation (11) shows that the ONLY actual sources larger than |T'|=p
are Q' and Q x {0},Q x {1},Q x {2}. In (13) the original source is Q.
Every original prefix before the first b consists of permutations and
can be deleted: it preserves Q. The corresponding binary prefix can be
deleted by beginning instead at the already actual source Q x {1};
the first 1 then executes b at cost one. All subsequent a,c,b cost
3,1,2 respectively. Bounds (5),(6) therefore give

    e_binary(T') >= 3L_p+k+1.

Encode (8) starting from Q x {1}. Its first b costs one and its remaining
letters use c -> 1 and a -> 001, attaining exactly that bound. Hence

    e_binary(T')=3(p^2+3p-2)/2+ceil(p/2)+1
                =(3p^2+10p-4+(p mod 2))/2
                =N^2/24+O(N).                         (14)

T' is actual: from Q', first apply 10 and then this entering word.
The FULL reachability word has length e_binary(T')+2. The two-letter
word 10 alone reaches the actual larger source Q x {1}; these costs are
not silently erased from any whole reset construction.

For p=6, N=39 and exact e_binary(T')=82>78=2N. This is the first strict
2N violation IN THIS encoded family. No global binary minimum is claimed.
Every fixed C,d fails eventually in (14), even restricted to binary DFAs.

The binary DFA is SC: select original letters by 0's and 1, follow any
original state path, then rotate to the desired selector. A charged
whole reset is the first 1 followed by the encoded R_p, using codes
c -> 1, b -> 01, a -> 001. Its length is

    3+(3p+6)(p-1)=3p^2+3p-3 <= (N-1)^2.               (15)

Letter 0 is a permutation. After the first unary 1, its image is Q x {0},
and all further 1's act there by the permutation c. Neither unary alphabet
synchronizes; the binary family is irreducibly synchronizing. No simple
binary claim is made: its selector partition is a congruence.

<a id="direct-attack-fixed-alphabet-quadratic-image-extension--relation-to-the-open-proof-route-and-literature"></a>
## Relation to the open proof route and literature

[Kisielewicz--Szykula 2016, Section 3.1, Conjecture 1](https://arxiv.org/pdf/1608.01268)
uses precisely an actual image target and a preimage containing a larger
actual image. The primary definition was reread in this continuation.
The growing-alphabet family already refutes its unrestricted formulation;
(9),(14) remove the remaining fixed-alphabet and binary qualifications.
Two-cycle constructions and alphabet reductions are established ideas.
Priority of these precise families, exact costs and the explicit coding
identity remains OPEN; absence of a search hit is not a novelty proof.

The potential compatibility route must now tolerate QUADRATIC individual
phases even on binary SC irreducibly synchronizing inputs. This does not
prove a global policy square failure, and the actual reset words (10),(15)
leave the Cerny conjecture unthreatened. We do not promote this method
obstruction to a general reset theorem or stop the research objective here.

<a id="direct-attack-fixed-alphabet-quadratic-image-extension--verification-and-reproducibility-boundary"></a>
## Verification and reproducibility boundary

`two_cycle_image_obstruction.py` saves 69 controls, p2..65 and
p100,128,256,512,1024, through ternary n2049 and binary N6147.
`check_two_cycle_image_obstruction.py` imports neither that generator
nor any preceding policy solver. It reconstructs original rows, the
coordinate identity, C-injectivity/export boundary, and first-stall
distances by independent zero/one-cost BFS. It checks the small residue
inequality giving (5), evaluates the charged original word powers, and
checks both common resets and actual target words. Fifteen controls p2..16
add complete LETTER-BY-LETTER transformation evaluation. Larger powers
are evaluated from original-row compositions, with their full exponents
charged; they are not free new letters.

Ordinary-set full forward scopes p2..9 use 349520 ternary vertices;
independent full-preimage target BFS uses 89655 visited vertices. Binary
scopes p2..8 use 262135 full forward vertices and independently the same
count from ALL actual larger sources; pure/mixed image classification is
compared exactly. Five binary full-preimage target scopes p2..6 use 4896
vertices. All arriving subsets, including strict containment, participate
in these BFS minima. Seven deliberately corrupted fields/rows are rejected.

The arbitrary-parameter results follow from the proof, not extrapolation
of these finite scopes. The preceding 97-check record is preserved;
this independent check continues it as number 98. One deterministic
generator/replay raises the regeneration registry to 183 commands.
No full 98-check rerun, proof kernel, or unrestricted Cerny proof is claimed.

## Verification sources

- [two_cycle_image_obstruction.py](../scripts/direct_attack/two_cycle_image_obstruction.py)
- [check_two_cycle_image_obstruction.py](../scripts/direct_attack/check_two_cycle_image_obstruction.py)
