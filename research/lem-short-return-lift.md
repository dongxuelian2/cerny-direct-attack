---
id: L-SHORT-RETURN-LIFT
status: proved
statement: "For a strongly connected synchronizing DFA, quotient reset u to T and minimum class C of size h, rt≤|u|+dist(T,C)+(n−h+1)H(h), where H bounds thresholds on h states."
requires: [T-SHORT-CLASS-RETURNS]
---

# General conditional quotient lift

[Route](main-quotients.md) · Uses [T-SHORT-CLASS-RETURNS](thm-short-class-returns.md)

<a id="direct-attack-short-return-quotient-lift--3-general-conditional-quotient-lift"></a>

Let theta have m>=2 classes, let h be its smallest class size, and let
u reset the quotient into a class T. Choose a smallest class C and a
shortest quotient-state path from T to C, of length at most m-1. The
concatenation sends all Q into C. Then (2) gives the general bound

    rt(A) <= |u| + dist_(A/theta)(T,C) + (n-h+1) H(h).         (4)

This theorem applies to ANY SC synchronizing DFA and any finite alphabet;
it pays the quotient reset and class routing exactly once. With a square
quotient, and any h for which its square is established, it yields

    rt(A) <= m(m-1) + (n-h+1)(h-1)^2.                       (5)

For h<=5 the small-state square used here is known; no new finite
small-state theorem is claimed. For a state-minimal counterexample,
the h-state reduced automaton is smaller than A, so the square in (5)
also follows from minimality itself, for arbitrary h. No circular
assumption about the n-state square is used.

<a id="direct-attack-short-return-quotient-lift--4-every-class-of-a-state-minimal-counterexample-has-size-at-least-six"></a>
## 4. Every class of a state-minimal counterexample has size at least six

The conditional square lifts STRICTLY when h<=5, for EVERY class-size
profile and every n. This improves the repository's former h<=3 exclusion.

For h=1 the quotient reset and routing already reset A. For h=2,3,4,
compare (5) with the square at the smallest possible n=hm. The gaps are

    h=2: 3m^2-5m+2;
    h=3: 8m^2-17m+9;
    h=4: 15m^2-43m+28.

Each is strictly positive for m>=2 (the h=4 gap is 2 at m=2).
The gap only increases with n>=hm: its increment when n increases by
one is `2n-1-(h-1)^2>0` in these ranges.

For h=5 and m>=3 the minimum-n gap is `24m^2-89m+65`, positive at
m=3 (14) and increasing thereafter. At m=2, (5) is already strict
for n>=14. It remains to cover the profiles `(5,t)`, t=5,6,7,8.

Here use a fiber version of the standard Frankl argument. A shortest
word compressing a k-set within a congruence class has a renewing
sequence of pairs and k-sets. Split that sequence by its current class.
Within a class of size s, Frankl bounds its length by
`binom(s-k+2,2)`. The original renewal condition holds on each
subsequence. Thus EVERY k-set inside a class compresses within

    sum_(classes D, |D|>=k) binom(|D|-k+2,2).               (6)

More explicitly, along a shortest compressing word, all preterminal
images S_i have size k. Pull back its final merged pair uniquely along
the injective prefixes to obtain P_i subset S_i. If P_i were contained
in an earlier S_j, that earlier prefix followed by the suffix at i
would compress the initial set sooner. This is exactly the renewing
condition needed for each class subsequence. Summing the bounds proves
(6), including paths that move to other classes.

After routing Q into a smallest h-class, apply (6) at most once per
rank k=h,h-1,...,2. With `J_h(s)=sum_(k=2)^h binom(s-k+2,2)`, this gives
another general bound

    rt(A) <= |u|+dist(T,C)+sum_D J_h(|D|).                  (7)

For the four leftover profiles, the coarse bound `2+J_5(5)+J_5(t)` is
42,56,74,96, respectively, strictly below 81,100,121,144. This completes
the all-profile h<=5 proof.

Consequences: a state-minimal Cerny counterexample cannot have a
nontrivial congruence with ANY class of size <=5. A square-extremal SC
automaton also cannot have such a congruence when its quotient obeys
the square. Simple automata, larger classes, and unrestricted
hereditariness are not settled.

For h=6 the two bounds (5)/(7) ALONE are inconclusive at `(6,14)` and `(6,15)`.
These are arithmetic gaps, not automaton counterexamples. The remaining
profiles with minimum six are strictly excluded by (5)/(7): for m>=4,
the minimum-n gap is `35m^2-161m+126>0`; for m=3 only n=18..21 require
(7); for m=2 only n=12..21 require (7), leaving those two profiles.
Convexity of J_6 concentrates fixed excess size in one class, so checking
`(6,...,6,n-6(m-1))` bounds every other size profile at that n,m.
These h=6 assertions use `H(6)=25`, as supplied by state minimality (or
a separately known six-state square); they are not derived from a
quotient-square assumption alone. The subsequent profile-sensitive
first-compression theorem repairs both gaps; see [Sharp profile-sensitive compression of a minimum congruence class](thm-minimum-class.md#direct-attack-profile-class-compression).
