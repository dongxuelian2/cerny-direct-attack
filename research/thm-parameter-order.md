---
id: T-PARAMETER-ORDER
status: proved
statement: "For fixed m, q≥m+1,r≥1 the arbitrary-alphabet maximum F(q+r,q−m+r,r) is nondecreasing in each of q,r separately."
requires: [D-AVOID-COMPRESS]
---

# Monotonicity in both parameters at fixed codimension

[Route](main-protection.md) · Uses [D-AVOID-COMPRESS](def-avoid-compress.md)

<a id="problem4-parameter-monotonicity"></a>

**Analytic proof: For any finite alphabet** write

$$
G_m(q,r)=F(q+r,q-m+r,r),\qquad q\ge m+1,\ r\ge1.
$$

Then, for all valid parameters,

$$
\boxed{G_m(q',r')\ge G_m(q,r)\quad(q'\ge q,\ r'\ge r).}\tag{PSC14}
$$

First, prove the extension lemma for instances with a high target length. Suppose an instance of the original problem satisfies ac=L≥m+3, has a protection size of r, and an upper bound on the exit value of J≤r. If the protection block is expanded to any value greater than R>r, and all independent input/output rearrangements as well as protection permutations of (PSC9) are used, the resulting instance will still maintain strongly connectedness, synchronization, and an accuracy of ac=L:
The condition for the backup protected state is R>J, and it still holds that all states can be avoided in a manner that corresponds one-to-one with the safe states for each individual letter.

At this point, the reachability of S does not require a unified threshold for either R≥m+J or (PSC10a).
Following the original arrival word, if h protected states are missing, the number of exits occupied, which is e, already satisfies the condition e≤r−h.
Therefore, e≤R−h, and j−e≤h, which do not occupy any exits, can also be retained; the gradual rearrangement of (PSC10) is thus directly feasible.
This proves**Expansion from the original r to any larger R** Reachability can always be preserved; the unified threshold approach is aimed at classifying original r of any size into the same category as R, and the two should not be confused.

Within the expanded complete protected block B ( |B|=R ), any non-empty subset A' of size r' can be selected; it is also satisfied that r'≤R. All words with a length less than L are retained B without compression S*, and of course, A' is also preserved.
Take the first unsafe word of length L. If its compression results in a length of S*, then ac(S*,A')≤L has already been proven;
Otherwise, it will omit some point from B. By changing the order of the protected outputs of the last letter, this omitted point can be placed within A' without increasing the word length or altering the external image. All such rearranged versions already belong to the alphabet. Therefore, no matter which A' is chosen, there will always be a corresponding ac(S*,A')=L.

Given q'≥q and r'≥r, select R=r'+q'−q. If R=r is satisfied, then neither parameter changes; otherwise, expand according to the above lemma and then select |A'|=r'. The resulting parameters will be exactly

$$
n'=q+R=q'+r',\qquad s'=q-m+R=q'-m+r'.
$$

Therefore, the original instance of each L≥m+3 provides a lower bound on the matching length of (PSC14).
When m≥4 and q≥3m are given, the unified lower bound 3m−1≥m+3 is already known. Therefore, this lemma can be applied to extreme value instances.
The remaining parameters are determined by existing exact values: it is always equal to one when m=0 is used; and it equals min(q,3m) when 1≤m≤3 is used.
When it is m≥4 or q≤3m−1, it becomes q; moreover, the target value when transitioning into q'≥3m also has a lower bound of 3m−1≥q.
All these values are independent of r and do not decrease as q increases, thus completing the proof of the monotonicity of all parameters.

This proves the ordering of the extrema only. The unknown values remain open. Expansion may add letters, so the same monotonicity for the binary case does not follow. For four two-block instances an independent test on the fully expanded alphabets checks strong connectivity, synchronization, the reaching words and ac directly. All ten smaller marked subsets also agree with the length-preservation claims.

Combining the arbitrary alphabet splits of (PSC13), q=13, and m=4, it can be further expressed in two forms:
Either all r must take the value eleven; or there must exist a unique threshold r0∈{1,2,3,4} that takes the value twelve for the first time, such that r<r0 equals eleven and r≥r0 equals twelve. This arrangement eliminates any possible interleaving in terms of the size of the protected states, but it is not yet determined which of these two scenarios applies, nor has r0 been specified.

For twelve constructions, `check_protected_slack.py` checks the exact ac, the first avoidance time from the full state set and mergeability of every pair in (PSC9). It checks contraction and the uniform expansion lifts of (PSC10) and (PSC10a) letter by letter over 1,693 letter actions.
Each step verifies the external image, the number of missing protected states, and the rank difference; the final result is exactly S*.
Another four-state periodic model was used to verify that the absence of a protected state does not preclude synchronization. After adding the spare state and performing independent rearrangements, all ten five-state pairs could be combined.
The verification of the assumption that “the entire state set can avoid protected blocks” using the pure permutation model cannot be omitted.
These are independent implementations of control mechanisms and do not replace the aforementioned analytic proofs.

## Dual-space growth controlled by k

Let s'=|S'|, take column $h_p=s'e_p-\mathbf1$ from p∈A', and let
$H_i=\operatorname{span}\{D_w h_p:p\in A',\ |w|\le i\}$.
These initial columns are independent, hence dim H0=r'. The first L−1 layers of safety ensure the formation of $H_i\subseteq V_{L-1-i}^{\perp}$. These safe orbit spaces are precisely the image of the original orbit space after removing redundant and duplicate protected coordinates; therefore, dim V_j≥j+1 is obtained.
If H_i=H_(i+1) lies within the safe range, then H_i remains unchanged for all letter matrices, and the initial row χS' will be orthogonal to any D_w h_p. This ensures that the trajectory count for each protected coordinate always equals one, which contradicts the new model just proven. Therefore…

$$
\boxed{r'+i\le\dim H_i\le r'+i+k\quad(0\le i\le L-1).}\tag{PSC6}
$$

Each additional dimension added results in an overall increase of at most k. k=0 restores the complete unidirectional flag;
In the case of k=1, at most one layer among all the safe layers will increase by two dimensions, while each of the remaining layers will increase by one dimension.
This represents a unified structural constraint on candidates for the near-equality symbol, which is applicable to the reduced non-synchronous model. It ensures that the current flag program, which only supports k=0, is not mistakenly interpreted as a proof for k=1.

The additional dimension of the orbital space should also be recorded at the same time. Define the two sets below.
$\epsilon_i=\dim H_i-r'-i$, $\delta_j=\dim V_j-j-1$.
Within 0≤i,j≤L−1, both columns consist of non-decreasing integer sequences starting from zero and taking values from {0, … ,k}.
The non-decreasing property ensures that each layer within the safe range increases by at least one dimension; the upper bound is determined by the orthogonal relationship and the minimum increase of another column.
Substituting $H_i\subseteq V_{L-1-i}^{\perp}$ yields

$$
\boxed{\epsilon_i+\delta_{L-1-i}\le k.}\tag{PSC8}
$$

When k=1, if the additional growth in the dual space occurs first at σ and the additional growth in the orbital space occurs first at τ, and both are within the safe range, then $\boxed{\sigma+\tau\ge L}$.
Otherwise, if i=σ is chosen, two ones will appear simultaneously to the left of (PSC8).
When no additional increase is observed in a certain column within the safe range, it is not permissible to forcibly assign it a finite jumping layer.

For the single-entry category of q=13 and L=12, if σ exists, it belongs to {2, … ,11};
If both ε_i and δ_(11−i) are zero, there is still one dimension difference between the orthogonal complements of H_i and V_(11−i). In this case, the row space of the complete family of counting sets does not necessarily coincide with the actual orbital space, and therefore the precise rank used for categorizing the first layer cannot be applied for filtering. Only when one of the two columns equals one does the number of orthogonal dimensions become saturated.
`check_protected_slack.py` Using the aforementioned 12 constructions, perform integer elimination on both columns simultaneously to verify their dimensionality, monotonicity, and all diagonal constraints; these finite verifications serve as a support for implementation but do not replace the derivation in (PSC8).

## The support of a short-layer Boolean basis is equal to the reverse reach set of its protected set.

This conclusion also holds for general m, q, L. Let
$R_i=\bigcup_{|w|\le i}w^{-1}(A')$,
That is, the state set can be reached in at most i steps.
In H_i, select the actual short pre-images F1, … ,Ft⊂U such that their count columns, together with H0, form a basis; here is t=dim H_i−r'.
If i≤L−m−1 and t≤d−2, then

$$
\boxed{R_i=A'\cup\bigcup_{j=1}^{t}F_j.}\tag{PSC7}
$$

The proof is as follows: For any protected preimage of length at most i, it occurs exactly once in each of the first L−1−i layers.
The depth is at least m; therefore, in general cases, the number of steps required to reach the target changes to m steps. This ensures that either the pre-image is a protected single point or it entirely lies within U. After removing the protected coordinates, the column $d\chi_X-\mathbf1_U$ of the external pre-image X falls within
$\operatorname{span}\{d\chi_{F_j}-\mathbf1_U\}_{j=1}^{t}$.
This can also be directly verified by eliminating H0: for any full-state sequence h, use the linear mapping
$h\mapsto h_U+d^{-1}(\sum_{p\in A'}h_p)\mathbf1_U$,
Its kernel is precisely H0, and the image of the actual external count column is a common non-zero multiple of the aforementioned external columns.

On $U\setminus\bigcup_j F_j$, each basis column is always equal to −1; therefore, χX is a constant in this lattice, and it can either be entirely zero or entirely one.
In general parameters, the initial external nine points are defined as point d, and each of them intersects precisely with one of the points Fj.
Therefore, the complement lattice must contain at least d−t≥2 initial points. If all of them are taken, it would violate |X∩S'|=1; hence, X must be zero in the complement lattice. This indicates that all short pre-images are contained on the right side.
The reverse inclusion holds because Fj itself is an actual short-pair graph image, thus proving (PSC7).

The right-hand side remains a proper subset of the full state set. Strong connectivity ensures that the reverse reach set cannot stagnate before covering the entire graph; therefore, in each consecutive layer where the above conditions hold, the Boolean basis support must be strictly expanded layer by layer.
It can be uniformly applied using t≤k+i and d=q−m.

$$
1\le i\le L-m-2
$$

In this range, when only one external base direction is added at each layer, the new preimage of that layer must necessarily contain at least one state that did not appear in the support of the old base; it is impossible to add only linear directions without adding any support at all.
This is not a special argument for the pre-image of a single point, nor is it necessary to perform contraction model synchronization.
For the twelve constructions above, `check_protected_slack.py` independently generates every actual short preimage layer by layer and selects an integer linearly independent basis. The supports agree at every layer with reverse BFS on the letter graph and grow strictly.

## Effect on Existing Gaps and Independent Control

For m=4, q=13, the target L=12, and any candidate with a protection size of r, it is possible to map them all to $r'\le2,n'\le15$. This reduces the twelve-step candidate set along the entire parameter boundary into two models: either a fourteen-state single protected state model or a fifteen-state double protected state model. In both cases, all letters share at most two external protection entrances.
In the dual space, there is at most one additional dimension increase; these models still need to be excluded separately, and (PSC1) itself does not provide proof for the upper bound of eleven.
In general, after fixing m, q, and L, the maximum size of the protection that needs to be considered is at most q−L+1, and it no longer increases indefinitely with the original r.

The reduction domain can be further narrowed down based on the actual number of exits for each letter. Let $J=\max_f |f(A)\setminus A|$ denote this set. Since strongly connectedness implies J≥1, the above construction actually allows us to directly retain all J protected states, and the entire proof remains valid in this case.
Therefore, the complete remaining domains of q=13 and L=12 can be divided into:

- J=1: Fourteen states, a starting set of ten elements, and one protected state. All letters share one or two external entrances. If there are two different entrances, H1 becomes two-dimensional; subsequently, each additional safe layer must add only one dimension.
  If there is only one such case, the additional increase may be delayed, and it cannot be excluded using the equality holds criterion.
- J=2: Fifteen states, an initial set of eleven elements, and two protected states. It is possible for the same letter to use both external entrances B,C simultaneously; therefore, B,C does not intersect with either of them, and no other letter has a third external entrance.
  The rank of the letter set is at least n−2, and |B|+|C|≤4 is given; the possible unordered sizes are only (1,1), (1,2), (1,3), and (2,2). These two entrances provide two independent zeroing columns externally, hence dim H1=4; based on (PSC6), dim H_i=i+3, and 1≤i≤11.
  The corresponding safe trajectories satisfy dim V_j=j+1 ( 0≤j≤10 ).

In the first case, the independence of the two entrance columns is directly determined by their values on T or some other external coordinate. If they are proportional, since both use the same T coordinate that is omitted to obtain −1, the proportion can only be 1, which means their entrances are the same. In the second case, since B,C and d=9>2 do not intersect, their independence is also established by the arguments based on (PSC4).
These two options cover all candidates, rather than restricting the choice to only certain binary constructions. Later on, (S1.2) has already excluded the entire J=2 category as well as those categories in J=1 that have two different starting entrances; therefore, only the category with a single starting entrance is still available for selection.

```sh
python3 run.py script scripts/problem4/check_protected_slack.py
```

Reconstruct 12 instances within the two-piece family using small-scale independent control, covering m=3,4, k=0,1,2, and r=4,5.
For the ordinary subset BFS, check whether the precision remains the same before and after contraction ac, as well as the initial length avoided. Verify the strongly connected property for the letter graph. For the independent pair graph BFS, check all the short distances in (PSC3); additionally, verify the rank difference for each letter. Use integer elimination to check all the safe layers in (PSC6), and remove duplicates from the entrance set to verify (PSC5).
For 11,710, the comparison of sets and letters one by one also includes a single-letter control that simultaneously outputs two protected states.
All these checks have been passed. They are only used for verification purposes and do not replace the proof of all parameters presented in this section.

Furthermore, the existing construction of restricted odd kernels is extended to the first equality gap in m=5 and q=15:

```sh
python3 run.py script scripts/problem4/probe_odd_core.cpp 16 5 15 "$PWD/build/m5-odd-core-partitions.json" all-partitions
```

Fix a seven-cycle and take all thirty cycle partitions on the nine exterior points. The other letter is an involution on ten points with one redirected arrow. The full domain has 25,639,200 transformations, 4,113,028 strongly connected synchronizing candidates and 518,241,528 subset tests, with maximum value fourteen. Independent ordinary subset BFS on the reported candidate gives ac=14, shortest reaching length fifteen for S and shortest reset length 115.
This is consistent with the existing unified lower bounds for both cases. Although a fifteen-step construction method is not provided, it does not rule out the existence of other construction methods.
This restricted search does not close m=5 and q=15 itself; the global exact value is now determined by [complete fifteen-step elimination](thm-five-exact.md#problem4-five-exact-fourteen), and failures in the restricted search are not considered as upper bounds.

## Verification sources

- [check_protected_slack.py](../scripts/problem4/check_protected_slack.py)
- [probe_odd_core.cpp](../scripts/problem4/probe_odd_core.cpp)
