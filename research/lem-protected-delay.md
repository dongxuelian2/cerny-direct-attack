---
id: L-PROTECTED-DELAY
status: proved
statement: "Given a∈S with first finite omission time t from S, inserting a state v with af⁺=v, vf⁺=af and other arrows unchanged gives ac(S∪{v},{v})=min(c(S),t+1)."
requires: [D-AVOID-COMPRESS]
---

# One-step delay and the ten-layer intersection

[Route](main-protection.md) · Uses [D-AVOID-COMPRESS](def-avoid-compress.md)

<a id="problem4-universal-protected-delay"></a>

**Paper-based reduction, and the dependence of the intersection boundary on the existing thirteen states is used to assist in eliminating possible errors.** First, we present a general construction that does not require synchronization. Let a∈S be the sequence, and let t be the finite integer representing the length of the first segment that avoids a. Let c(S) be the compression length; if no compression word can be obtained, it is denoted as infinity.
Add a new state v and define it for each original letter f.

$$
f^+(a)=v,\qquad f^+(v)=f(a),\qquad f^+(x)=f(x)\ (x\ne a).
$$

Take S+=S∪{v}, and the protected state is v. Then

$$
\boxed{\operatorname{ac}(S^+,\{v\})=\min\{c(S),t+1\},
\qquad \operatorname{rank}f^+=\operatorname{rank}f+1.}\tag{PD1}
$$

If the original model is strongly connected, then the new model is also strongly connected.
Proof: For any preimage of length less than t, it contains a. Therefore, by induction on individual letters, we can conclude S+·w=(S·w)∪{v} ( |w|≤t ). This not only preserves the compression criterion within this range but also ensures that v always exists.
Select a word over the original alphabet w with a word length of t that avoids a. The new image S+·w does not contain a, and the unique pre-image of each new letter pair v is a; therefore, appending any letter after w will result in a sequence that avoids v.
This proves the length formula. Since the full-state image is Qf∪{v}, the rank formula is also proved.
Each a outgoing edge in the original letter graph is replaced by a two-step path that passes through v; therefore, the property of strongly connectedness is preserved.

**Synchronization may not be preserved.** The original three-state letters f=[0,2,0] and g=[1,2,0] are strongly connected, while f² is in the reset state; after delaying a=0, the desired result is obtained.
f+=[3,2,0,0], g+=[3,2,0,1].
In each step of the construction of the new graph, the binary parts {0,1} and {2,3} are exchanged, so synchronization is impossible.
Therefore, the following argument utilizes the complete necessary condition based on the exclusion of thirteen states, and it cannot be merely applied by substituting the value of F.

## When c(S)≥12, at most n−12 states appear simultaneously in the first ten layers.

Suppose the original automaton is strongly connected and synchronizing. Let n≥12, |S|=n−4, c(S)≥12, and denote $J_{10}(S)=\bigcap_{|w|\le10}Sw$. Then

$$
\boxed{|J_{10}(S)|\le n-12.}\tag{PD2}
$$

The contrapositive assumptions A⊆J10 and |A|=ρ=n−11 are acceptable. The original upper bound was avoided or reduced to eleven.
The first ten layers are all safe, and no compression occurs within the eleventh layer; therefore, ac(S,A)=11 must be avoided in order to succeed.
By applying the common protected pre-image and protected block contraction under q=11 and d=7, a strongly connected model with twelve states is obtained. The initial set R consists of eight elements, along with the protected state * and ac(R,{*})=11.

It is also necessary to ensure that “compression is not performed up to eleven layers”; this requirement is more stringent than the ac equality hold.
For any source set A∪T that contains the entire A, the difference in the size of the images of letters applied before and after the contraction is always equal to ρ−1, even if the protected output is missing in the subsequent step.
Letters fixing the protected block clearly satisfy this equality. For a letter with one protected output supplied from outside, the original and contracted models have ρ−1 and zero internally supplied protected outputs respectively. Meeting the common exterior entrance adds one output in both. The exterior images coincide. Thus before the final step of any word of length at most eleven, both models still contain their corresponding full protected blocks. The contracted model likewise has no compression through layer eleven.
Thus, c(R)≥12, and the first length at which * avoids this pattern is exactly eleven.

Now, applying (PD1) to * and then adding v, we obtain a system with thirteen states and an initial independent set of nine elements, R+, along with ac(R+,{v})=12. By checking each item individually, we can confirm that all necessary exclusion conditions have been satisfied:

- The new model is strongly connected. The rank of the original letter set is at least n−2; after contraction, it is at least ten, and after relaxation, it is at least eleven.
- Both the original A, the contracted *, and the final * and v are isolated within their respective P7.
  These points exist in at least the first ten layers, and any other point can be reached in four steps. Subsequent mergers that take at most seven steps would contradict the fact that layer eleven remains uncompressed.
  Therefore, the merging trajectories of two external points within seven steps cannot enter these points before the final collision occurs.
  The external transitions and the final entrance collisions remain unchanged. P1, … ,P7 are transmitted accurately, along with τ(P6)=3 of the original model, all the core elements of P3, P1 patterns, and the short-pair boundaries.
- The first eleven layers of the final model are safe, and there are twelve steps involved in avoiding certain words. Therefore, the orbit row space must include dim V_i=i+1 and 0≤i≤12, and the dual space provides a complete one-way flag indication.
  In this case, the platform avoids actual words, so there is no need for synchronization of the final model.
- For the ten-point P6 case, the ranks of the first two layers of the independent set are at least three. This property can still be established using the argument about the invariant sets of the two subsets under PC4. It provides all the necessary auxiliary information regarding the ranks of the ten-point family that need to be excluded.

These are precisely the candidates that were excluded by [Domain of Complete Necessary Conditions for Thirteen States](thm-eleven-audit.md#problem4-eleven-audit).
This calculation includes the first entrance at a single point; in this construction, the first entrance is precisely $\{*\}$, and it should not be overlooked just because it is at a single point.
Therefore, there is a contradiction, which proves (PD2). This argument does not assert that the two intermediate models are synchronizing or that the initial set is reachable.

## Consequences of choosing one candidate from the remainder of q=13

If ac(S,A)≥12, n−|S|=4, and n−|A|=13 are three different single-letter entrances, and both of them belong to J10, then adding any letter that can form an entrance after any ten-step prefix will still result in a protected output.
If we add the original A again, we will get |J10|≥|A|+2=n−11, which violates (PD2). Therefore

$$
\boxed{\text{ Two distinct first entrances cannot both be singletons. }}\tag{PD3}
$$

This restriction is applied to the original synchronizing automaton model and is then transmitted during contraction; it does not directly refer to the non-synchronizing contraction model (PD2). It does not rule out the possibility of a candidate with only a single initial entrance at a single point.

`check_protected_slack.py` Use 63 additional reconstruction instances to verify the exact length formula of (PD1), as well as the set identity equations that were avoided initially, the rank increment, and the property of strongly connectedness. This also includes cases where the synchronization fails.
These finite instances were checked for correctness of implementation; it was confirmed that the computation of (PD2) still relies on the completeness and necessity of the thirteen states as a prerequisite.

## Verification sources

- [check_protected_slack.py](../scripts/problem4/check_protected_slack.py)
