---
id: T-SAFE-WORD-RANK
status: proved
statement: "In a strongly connected synchronizing DFA, if the s-sets staying P_h-independent of size s under all words through a have real row rank ρ<n, then every s-set compresses within h+a+ρ (s≥2,h≥1,a≥0)."
requires: [L-TRAJECTORY-RANK]
---

# Rank budgets for safe words from codimension three to four

[Route](main-short-pairs.md) · Uses [L-TRAJECTORY-RANK](lem-trajectory-rank.md)

<a id="problem4-uniform-safe-word-rank-budget"></a>

**Paper-based lemma (for any codimension and any finite alphabet).** Suppose the automaton has $n$ states, and is strongly connected as well as synchronizing.
$S\subseteq Q$ and $|S|=s\ge2$. For $h\ge1$, let $P_h$ be the short-pair graph such that the shortest merging distance between any two points does not exceed $h$. For $a\ge0$, define**common $a$ -step safe family**

$$
\mathcal F_{h,a}(s)=
\{I\subseteq Q: |I|=s,\;
  |Iu|=s\text{ and }Iu\text{ in }P_h\text{ is independent, for all }|u|\le a\}.
$$

Let \(\rho_{h,a}(s)=\dim_{\mathbb R}
\operatorname{span}\{\chi_I:I\in\mathcal F_{h,a}(s)\}\).
If $\rho_{h,a}(s)<n$, then for all such $S$,

$$
\boxed{c(S)\le h+a+\rho_{h,a}(s).}\tag{SWR1}
$$

This does not apply to the numerical bounds for unspecified automata: $\rho_{h,a}$ depend on the actual alphabet used, and the words defined in the specification must be composed of original letter words; it is not allowed to combine anonymous isolated vertex labels from different single-step specification models to form composite words.

**Proof.** Let $r=\rho_{h,a}(s)<n$ be denoted as such, and assume the contrapositive of $c(S)\ge h+a+r+1$.
For any $|w|\le r$ and $|u|\le a$, the set $Swu$ has not been compressed yet and cannot contain an edge $P_h$; otherwise, at most $h$ letters would be required to compress $S$ within $r+a+h<c(S)$ steps. Therefore, every $Sw$ belongs to $\mathcal F_{h,a}(s)$. Before compression, $\chi_S D_w=\chi_{Sw}$, and thus
$$
 V_r=\operatorname{span}\{\chi_SD_w:|w|\le r\}
 \subseteq\operatorname{span}\{\chi_I:I\in\mathcal F_{h,a}(s)\},
 \qquad\dim V_r\le r.
$$
On the other hand, $V_{i+1}=V_i+\sum_{f\in\Sigma}V_iD_f$;
As long as $V_i$ is not exhausted, a single application of the platform will leave it unchanged for all letters.
If a synchronizing automaton followed by a strongly connected path in any state can result in the final trajectory space containing $s e_q$ for all $q\in Q$, then $\mathbb R^Q$ is indeed valid.
Therefore, $\dim V_r\ge r+1$ (here $r<n$ must be used), which is contradictory.

**Only a version with modifications to the synchronization aspect is required.** In the proof of strongly connectedness in (SWR1), synchronization is only used to conclude that “an incomplete trajectory space cannot be in a plateau state”. If the row space $W$ of a common safe family does not contain any reset rows $s e_q\ (q\in Q)$, then only automaton synchronization is required:
Assuming that $V_i\subseteq W$ is already on the platform, $V_i$ remains unchanged for all letters. Any reset word will result in an $s e_q$ that falls within $V_i\subseteq W$, which is contradictory.
Therefore, in this case**reset row exclusion** The conclusion that (SWR1) and (SWR2) take the same value under certain conditions also holds for synchronizing automata that are not strongly connected. This assumption cannot be omitted.
If $W$ contains a reset row, such an event may actually occur during a single platform execution.

**Any version of the test set.** If $\mathcal W$ is any finite, non-empty set of actual words, let $a=\max_{u\in\mathcal W}|u|$ be defined as such, and quantify the above safety conditions only with respect to $u\in\mathcal W$. The rank of the resulting row space is denoted as $\rho_{\mathcal W}<n$. The same proof can then be applied.
$$
\boxed{c(S)\le h+a+\rho_{\mathcal W}.}\tag{SWR2}
$$
This enables the direct incorporation of the five-cycle and six-row families obtained from specified test words in the proof of corank three into a unified dimensional framework; the upper bound on the rank is only utilized when the symbolic classification of the families has been fully established.

**Prefix — suffix compatibility condition.** Write $\mathcal F_{h,0}(s)=\mathcal F$ to define a real word $u$.
$\mathcal F(u)=\{I\in\mathcal F: |Iu|=s,\ Iu\in\mathcal F\}$.
(SWR2) given by $\mathcal W=\{\varepsilon,u\}$
$$
\operatorname{rank}\operatorname{span}\mathcal F(u)
  \ge L-h-|u|
\quad\text{ if }c(S)\ge L,\ L-h-|u|\in\{1,\ldots,n-1\}.\tag{SWR3}
$$
Furthermore, if $\mathcal W$ lists all the actual original letters at the same time,
$\mathcal F_{\mathcal W}=\bigcap_{f\in\Sigma}\mathcal F(f)$;
must be dealt with**common source row family** We compute the rank instead of checking the rank of each letter individually and then adding them up.
For binary and longer actual words, the common safe family can be obtained iteratively, while preserving the identity of letters and isolated vertices.

**Substitution with codimension three.** If $P_3=3K_2\sqcup J$, then take $|S|=n-3$.
All $P_3$- independent $(n-3)$- sets each take one endpoint from each of the three non-intersecting edges and contain all isolated vertices. Their characteristic row space is spanned by a base row and the difference vectors of these three independent endpoints; hence $\rho_{3,0}(n-3)=4$. This can be derived from (SWR1).
$$
\boxed{P_3=3K_2\sqcup J\quad\Longrightarrow\quad c(S)\le3+4=7.}\tag{SWR4}
$$
This provides the analytic proof for the case where the codimension is three matching/type-8; however, other types with a codimension of three cannot be uniformly excluded solely based on the rank bounds of the full safe family that only uses $P_3$. These cases require corresponding test word domains and classifications.

**The direct substitution with codimension four and the remaining obstacles related to distance eleven.** If $c(S)\ge12$, $|S|=n-4$, $n\ge11$, and $\tau(P_7)=4$, then $\mathcal F_{7,0}(n-4)$ is the largest independent set among all possible independent sets, and (SWR1) imposes this constraint.
$$
\boxed{\rho_{7,0}\ge5,\qquad
       \rho_{7,1}\ge4,\qquad
       \rho_{7,2}\ge3,\qquad
       \rho_{7,3}\ge2,\qquad
       \rho_{7,4}\ge1.}\tag{SWR5}
$$
For example, if the six-point tight core consists of the two triangles $012$, $345$ and the bridge edge $03$, and any non-empty isolated vertex is added to it, the maximum independent set will contain exactly eight elements, and the row rank will be five.
(SWR1) takes $h=7,a=0$ and gives it only to $c(S)\le12$; there is still one more step left before achieving synchronization.
To use this unified budget to rule out this candidate, it is necessary to derive from the actual function of the letter that $\rho_{7,a}\le4-a$ contradicts (SWR5) with respect to some $0\le a\le4$.
This is not a universally proven inequality; in particular, in local letter models where a single-step rank of four can still be achieved, it is not possible to infer $\rho_{7,1}\le3$ solely based on $\rho_{7,0}=5$.

**Common isolated vertex entrance and image rank of the word.** Assume additionally that $\tau(P_h)=n-s$ holds; therefore, every independent subset of $s$ consisting of elements from $P_h$- contains all isolated vertices. Let $J$ be the set of isolated vertices of $P_h$, and $U=Ju\cap(Q\setminus J)$; further, let
$\mathcal F_U=\{I\in\mathcal F:U\subseteq I\}$.
If $c(S)\ge L$ and $t+|u|+h<L$, then $V_tD_u$ is formed by the target rows in $\mathcal F_U$. Therefore
$$
\boxed{
\operatorname{rank}\operatorname{span}\mathcal F_U
 \ge \min(t+1,n)-\bigl(n-\operatorname{rank}D_u\bigr).}\tag{SWR6}
$$
(SWR6) This holds for single letters and any corank. In the $|E(P_7)|=7$ branch of heptagonal tight layers, the corank of the letter is at most one. By taking $t=3$, it can be shown that the isolated vertex entrance has a dimension of at least three, and the permutation entrance has a dimension of at least four.
This represents another local filtering method for (GLB-hole), and it does not replace the full-letter distance measure.
For long words $u$, it is necessary to use**actual composite transformation** The corank of $D_u$;
The single-step representation of an anonymous isolated vertex cannot be used to compute $u^2$ or $uv$.

**Parametric enhancement when the maximum matching reaches the vertex cover number.** Let $\nu(P_h)=\tau(P_h)=m$, where $\nu$ represents the maximum matching number, $|S|=n-m\ge2$, and also $n>m+1$.
Fix a set of $m$ pairwise disjoint matching edges $\{x_i,y_i\}$; an independent set of size $n-m$ must select exactly one endpoint from each matching edge and include all unmatched vertices; otherwise, at least $m+1$ vertices will be omitted.
Therefore, its characteristic row consists of a fixed base row plus at most $m$ independent endpoint difference vectors.
$$
 \rho_{h,0}(n-m)\le m+1<n,\qquad
 \boxed{c(S)\le h+m+1.}\tag{SWR7}
$$
It is not required that the entire $P_h$ be an exact matching graph; additional graph edges between matching edges are allowed. The row space of the \n matching cross-section family does not contain any reset rows: a single-point reset row cannot simultaneously \n satisfy the condition that the coordinates of each matching edge are equal, and at the same time, the coordinates of the unmatched points equal this common sum. \n Therefore, (SWR7) and the following (SWR8)  **Only synchronization is required** Strong connectivity is not required.
If the row rank of the actual independent set family is at most $m$, then further it is $c(S)\le h+m$.

**Saturation rank flag for extremely slow trajectories.** Under the assumption of (SWR7), if there exists $|S|=n-m$ that satisfies $c(S)\ge h+m+1$, then since all actual images of length $\le m$ still fall within the matching row family,
$$
\dim V_m=m+1,\qquad V_m=
\operatorname{span}\mathcal F_{h,0},\qquad
\boxed{\dim V_i=i+1\quad(0\le i\le m).}\tag{SWR8}
$$
The last formula is based on the fact that the dimension strictly increases in each step, whereas in the first $m$ steps, the dimension can only increase from 1 to $m+1$. In other words, in each step**happily** Add one more direction;
The direction moduli $V_i$ newly added to all original letters at each $V_i$ must all lie within the same one-dimensional space. This represents a restriction that applies across all letters, and it is more stringent than merely requiring each letter to maintain a certain number of safe rows independently.

For $m=3,h=3$, (SWR7) recovers $c(S)\le7$ in the matching branch.
In the case of $m=4,h=7$, it uniformly applies to all graphs in $P_7$ that have four edges pairwise disjoint and a vertex cover number of four, thus yielding $c(S)\le12$.
In particular, among the seven eight-point cores in the classification of seven-edge tight cores, all seven have a matching of size four. Therefore, any assumed candidate for twelve-word compression must satisfy the complete saturation flag condition of $\dim V_0,\ldots,\dim V_4=1,2,3,4,5$ on these graphs.
This still does not force $c(S)\le11$; it is necessary to continue combining (SWR8) with the common safe family $\mathcal F_{7,a}$, the supply of edges in the later layer, and the actual letters.

**Lemma on the Early Increase in Trajectory Rank (for any codimension).** Let us assume again
$W=\operatorname{span}\mathcal F_{h,0}(s)$, $R=\dim W<n$.
Fix the initial set $s$- and the set $S$, and let
$$
V_t(S)=\operatorname{span}\{\chi_SD_u:|u|\le t\},\qquad d_t=\dim V_t(S).
$$
Under the assumption of strongly connected synchronization, if $c(S)>h+t$, then all real trajectories with a length at most $t$ are independent sets $s$- with respect to $P_h$-. Therefore, $V_t\subseteq W$ and $d_t\le R$ hold, and furthermore
$$
\boxed{c(S)\le h+t+R-d_t+1.}\tag{SWR10}
$$
Even if only synchronization is assumed, and $W$ does not contain any reset rows $s e_q$, the conclusion still holds.

**Proof.** Assume the contrapositive $c(S)\ge h+t+R-d_t+2$ and take $q=t+R-d_t+1$. All trajectories with a length at most $q$ remain an independent $s$- set with respect to $P_h$-, because of $q+h<c(S)$, it follows that $V_q\subseteq W$. Starting from depth $t$, no trajectory space that is not full can reach a plateau: if $V_i=V_{i+1}$, then $V_i$ remains unchanged for all original letters; in a strongly connected synchronizing automaton, a path starting with a reset word followed by any state will force $V_i=\mathbb R^Q$; in the version where reset rows are excluded, using only the reset word leads to a contradiction in $s e_q\in W$.
therefore
$$
\dim V_q\ge d_t+(q-t)=R+1>\dim W,
$$
Contradiction. $t=0,d_0=1$ should be restored to (SWR1).
Growth at an early stage that is faster than the one-dimensional growth at each step will significantly reduce the compression budget.

**Vertex bound of equiworthy Boolean trajectories.** If the dimension of the real linear space formed by $\{0,1\}$ rows, each with weight $s>0$, is $d$, then there can be at most $2^{d-1}$ different boolean rows in this space whose weights are $s$. Therefore, as long as $c(S)>t$ ...
$$
\boxed{\#\{Su:|u|\le t\}\le 2^{d_t-1}.}\tag{SWR11}
$$
**Proof.** All rows have the same coordinate sum $s$, so their affine dimension is one less than the dimension of their linear span. In any $k$-dimensional affine space choose $k$ coordinates whose projection is injective there, using a nonzero $k\times k$ minor of the direction space. The projected Boolean rows take at most $2^k$ values. Thus a two-dimensional linear space contains at most two distinct Boolean rows of the same positive weight, and a three-dimensional space at most four. Equality in the latter case realizes all four Boolean patterns on two coordinates. Each remaining coordinate, affine in those two and Boolean on every pattern, is constant, one of the two coordinates, or its complement. Consequently we may order the four sets as $A,B,C,D$ so that
$\chi_A+\chi_D=\chi_B+\chi_C$;
The flipping of the two independent sets occurs in non-overlapping coordinate blocks.

**The one-step double-exit theorem.** When $3\le R=\rho_{h,0}(s)<n$, there exist two original letters $a,b$ such that $S,Sa,Sb$ is a set of three distinct pairs $s$-. Then, $d_1\ge3$ can be derived from (SWR10).
$$
\boxed{c(S)\le h+R-1.}\tag{SWR12}
$$
If $c(S)\le h+1$, then this equation also holds, because of $R\ge3$.
In general, if $d_t\ge t+2$ and $c(S)>h+t$, then $c(S)\le h+R-1$ also holds.

**Direct contraction with corank seven and codimension four.** For the seven classified 8.7-edge tight cores, $m=4,h=7,R=5$.
Once the same slow image $S$ has two different one-step non-trivial images, then $c(S)\le11$ is obtained. Any assumed twelve-letter candidate will satisfy these conditions simultaneously.
$$
\dim V_i=i+1\quad(0\le i\le4),\qquad
\#\{Su:|u|\le i\}\le2^i.
$$
In a single step, all letters can either leave $S$ unchanged or send it together to some other destination.
**the same** Non-trivial successor $S_1$; strongly connectedness and $S\ne Q$ ensure the existence of at least one non-trivial successor. A maximum of four safe images may appear within two steps;
Exactly when there are four of them, they must form the aforementioned non-overlapping flipping rectangles.
This is a necessary condition for extreme trajectories that are independent of the size of the alphabet.
It is still necessary to use the short-pair distance supply, the edge entrances of the last layer, and the combination of original letters in order to handle the twelve-step candidates that have only a common exit; an analytic proof covering the entire domain has not yet been obtained.

**Boolean constraint rank formula for matching row families.** Fix $m$ edges that do not intersect with $M=\{\{x_i,y_i\}\}_{i=1}^m$, and let $J$ represent the unmatched vertices. If $\nu(P_h)=\tau(P_h)=m$, then each independent set $(n-m)$- contains all elements of $J$, and exactly one vertex is selected from each matched pair.
Denote taking $y_i$ by $z_i\in\{0,1\}$, convert the remaining graph edges into unary or binary prohibition configurations for these boolean variables, and let $X\subseteq\{0,1\}^m$ represent all feasible assignments.
due to
$$
\chi_{I(z)}|_{\{x_i,y_i\}}=(1-z_i,z_i),\qquad
\chi_{I(z)}|_J=\mathbf1_J,
$$
This affine mapping preserves the affine dimension, and the row rank of its image is one more than the affine dimension:
$$
\boxed{\rho_{h,0}(n-m)=1+\operatorname{affdim}_{\mathbb R}X.}
\tag{SWR13}
$$
In particular, if the unmatched vertex $j\in J$ is not adjacent to any matched endpoint, then the corresponding matching coordinate remains fixed, i.e., $\rho_{h,0}\le m$.
(SWR1) is given directly as $c(S)\le h+m$.
For $m=4,h=7$, that is, the eleven-letter boundary, the four matching edges involving seven eight-point tight cores cover all the cores, and all external points are isolated vertices. Therefore, this unary condition does not directly exclude them; further screening is required using the common entrance condition of (SWR10).

**Related checks.** [check_paper_rank_reductions.py](../scripts/problem4/check_paper_rank_reductions.py)
