---
id: T-TWELVE-STRIP
status: computer-assisted
statement: "For every r≥1, F_bin(r+12,r+8,r)=F(r+12,r+8,r)=11."
requires: [T-ELEVEN-AUDIT, T-TWO-BLOCK]
---

# Protected-block contraction and eleven steps on the entire q = 12 strip

[Route](main-entrances.md) · Uses [T-ELEVEN-AUDIT](thm-eleven-audit.md), [T-TWO-BLOCK](thm-two-block.md)

<a id="problem4-protected-collapse-strip"></a>

**2026-10-14; a new mathematical reduction method is added, based on the premise of using the complete calculation of the aforementioned thirteen states to assist in elimination.** The new conclusion regarding infinite parameters is
$$
\boxed{F_{\rm bin}(r+12,r+8,r)=F(r+12,r+8,r)=11\quad(r\ge1).}\tag{PC0}
$$
Therefore, $(13,9,1),(14,10,2),(15,11,3),\ldots$ is also included.
This formula is not derived solely from the value $F(13,9,1)=11$.
The key is to reduce the candidate set of the original problem to a smaller size.**strongly connected but not necessarily synchronized** Its thirteen-state model strictly satisfies all the necessary conditions for a complete exhaustive search.
Detailed lemmas and proofs have been included in the source code of the paper.
[papers/problem4/main.tex](../papers/problem4/main.tex),
This section presents independently readable reduction chains as well as the still-open boundaries.
In this round, the complete exhaustive search through the thirteen states was not repeated, therefore the computational auxiliary property of the theorem remains valid.

## PC1: Common pre-images of protected states in the case of equality holds

Suppose the original automaton is strongly connected and synchronizing. For $|Q|=n$ and $A\subsetneq S$,
$r=|A|$, $m=n-|S|$, $q=n-r$,
$d=|S|-r=q-m\ge3$, and assume $\operatorname{ac}(S,A)=q$.
Let $U=Q\setminus A$. Any $|w|\le q-1$ is safe, therefore $Sw=A\cup T_w$, $|T_w|=d$.

What is the maximum length of the shortest path from $S$ to any given state? $m$.
If a protected state merges with any other state within $q-1-m$ steps, then $S$ will be compressed within $q-1$ immediately after the prefix corresponding to the arrival of that state is generated, which is contradictory.
Therefore, each letter is a one-to-one function on $A$, and there is no possibility of a protected input colliding with another input.

The orbital row space $V_i=\langle\chi_SD_w:|w|\le i\rangle$ must increase strictly due to synchronization and strongly connectedness, until it spans the entire space.
The space in which the short safe row is located has only $q$ dimensions; therefore
$\dim V_i=i+1\ (0\le i\le q-1)$.
After removing the equal protected coordinates, $\{\chi_{T_w}:|w|\le q-2\}$ forms a $q-1$ -dimensional space within $\mathbb R^U$.

If a protected output $a_f$ does not receive any input from $A$, then its pre-image $B_f=f^{-1}(a_f)\subseteq U$ intersects each of the aforementioned $T_w$ exactly once. Therefore
$$
d\chi_{B_f}-\mathbf1_U
\perp\operatorname{span}\{\chi_{T_w}:|w|\le q-2\}.
$$
The orthogonal complement is one-dimensional; this vector takes the values $d-1,-1$ in both the inner and outer cases respectively.
When $d\ge3$, it is impossible for two different non-empty true sets to generate proportional vectors:
In the case of complementary relationships, the negative proportion will force $(d-1)^2=1$.
Therefore, all such letters share the same preimage $B\subsetneq U$.
Different protected outputs cannot share non-empty images; therefore, at most one protected output supplied internally by $A$ can be missing for any given letter.

Each letter falls into only two categories: those that permute within $A$ and map $U$ to $U$;
Or, send exactly one protected input to $z_f\in U$, biject the remaining protected inputs into $A\setminus\{a_f\}$, map $B$ onto $a_f$, and map $U\setminus B$ onto $U$.

## PC2: After compressing the protected set, the target length, strongly connected property, and rank difference are all preserved.

Replace the entire $A$ with the single point $*$, such that
$\bar Q=U\cup\{*\}$, $\bar S=(S\setminus A)\cup\{*\}$.
For the first type, the letter $*$ remains fixed while all other points continue with their original actions; for the second type, the letters $*\mapsto z_f$ and $B\mapsto *$ are sent, while all other external points continue with their original actions.
For the corresponding safe sets $A\cup T\leftrightarrow\{*\}\cup T$, the criteria for determining success or safety after applying the same letter are exactly the same.
In particular, the security of the second type of letter is equivalent to both sides having $|B\cap T|=1$ and $f$ being injective on $T\setminus B$, and also to $z_f\notin (T\setminus B)f$.
Therefore, it can be deduced word by word that the first successful outcome was obtained in this way.
$$
\boxed{\operatorname{ac}_{\bar{\mathcal D}}(\bar S,\{*\})
       =\operatorname{ac}_{\mathcal D}(S,A)=q,}
\quad
\operatorname{rank}(f)=\operatorname{rank}(\bar f)+r-1.\tag{PC1}
$$
Contracting the letter graph will only remove some of the self-loops within the protected blocks, but the automaton will still remain strongly connected.
**This lemma does not prove that synchronization is maintained after contraction, nor does it prove that the new initial set is reachable.**

## PC3: The shortest merging short-pair graph corresponds exactly to the first seven layers.

If we take $m=4,q=12,d=8$ now, then both $|\bar Q|=13,|\bar S|=9$ and $\operatorname{ac}(\bar S,\{*\})=12$ must hold.
Every point in the original $A$ and the contracted $*$ are isolated vertices within their respective $P_7$ s: any other point can be reached from the initial set within four steps; at that point, the protected state must lie within the image. However, the subsequent seven-step merging process would violate the eleven-layer safety requirement.

For any two points $x,y\in U$, a merging process with a length of at most seven cannot enter a protected block before the final collision occurs; otherwise, the remaining length will result in the merging of a pair of states that involve protected states.
Both sides use the same transition at $U$; in the final step, the collision results in either falling at the same point in $U$, or falling at $a_f$ and $*$ respectively.
therefore
$$
\boxed{P_h(\bar{\mathcal D})
=P_h(\mathcal D)[U]\sqcup\{*\}\quad(1\le h\le7).}\tag{PC2}
$$
It is possible to first**original synchronizing automaton** Here, the three-point cover core involving $\tau(P_6)=3$, $P_3$, and /, as well as the graph structure and restrictions on the number of short edges in $P_1$, are applied and then transmitted to the contraction model.
The theorem of synchronization was not arbitrarily applied to contraction models that might not be synchronizing.
The original rank bound $\operatorname{rank}f\ge n-2$ is also given simultaneously.
$\operatorname{rank}\bar f\ge11$.

## PC4: Synchronization can still be reconstructed without the need for contraction, allowing the reconstruction of a complete flag.

The original safe row removes the redundant $r-1$ duplicate protected coordinates, resulting in a safe row for the contracted model that also satisfies the condition of being a linear injective function.
Therefore, $\dim\bar V_i=i+1\ (0\le i\le11)$.
The hyperplane $\bar V_{11}$ is equal to $h^\perp$, where
$h=9e_*-\mathbf1$.
If the twelfth layer does not increase in size, then each letter must satisfy $D_fh=\lambda_fh$; since the coordinates can only take values from $8,-1$, it follows that $\lambda_f=1$ must also be true, which in turn implies $f^{-1}(*)=\{*\}$. However, this contradicts the property of strongly connectedness. Therefore, $\bar V_{12}=\mathbb R^{13}$ must not hold.

Let $H_i=\langle D_wh:|w|\le i\rangle$.
The eleven-layer security mechanism results in $H_i\subseteq\bar V_{11-i}^\perp$.
Any premature platform would result in $H_i$ remaining invariant with respect to letters, thereby erroneously concluding that words of any length are orthogonal to the initial set, which contradicts the fact that $\bar V_{12}$ covers the entire space. By comparing the dimensions, it can be seen that
$$
\boxed{H_i=\bar V_{11-i}^\perp,\quad
\dim H_i=i+1\ (0\le i\le11),\quad H_{12}=\mathbb R^{13}.}\tag{PC3}
$$
This reconstructs the complete Boolean preimage, the supply conditions for the actual new direction at each layer, and the rank of the set of nine points.

It is also necessary to reconstruct independent ten-point families such that their corank is at least three. For any independent ten-point set $R$ within $P_6$, let $W_i=\langle\chi_RD_w:|w|\le i\rangle$ be defined accordingly.
If $\dim W_2\le2$, then strongly connectedness forces $W_1=W_2$ to be a two-dimensional invariant space.
Consider different sets of ten points $R,T=Rg$. Among the affine lines determined by the characteristic vectors of ten-point zero-one, only $\chi_R,\chi_T$ contains two vectors that belong to the ten-point zero-one class;
Every letter must interact with each other.
Therefore, $R\cup T$ is an independent set. The property of being strongly connected forces it to consist of all the points corresponding to the number 13, resulting in an intersection set of seven points.
If a letter maps both to the same ten-set, its rank is at most ten, contradicting the lower bound eleven. Otherwise each letter permutes $R,T$ and is injective on both. Their seven-point intersection is then invariant, again contradicting strong connectivity.
Therefore, $\dim W_2\ge3$.
The image of $Rw$ of depth two and any letter $f$ appended thereafter is always an independent set of ten points $P_3$; thus, we obtain
$$
\boxed{\operatorname{rank}
\{\chi_T:T\in\mathcal F_{10},\
|Tf|=10,\ Tf\in\mathcal F_{10}\}\ge3.}\tag{PC4}
$$
This is precisely the rank filtering of the auxiliary ten-point family that is required for a complete exhaustive search.

## PC5: An enumeration of thirteen states is sufficient to rule out the entire boundary where the q=12 equality holds.

Through the complete classification of short-pair cores that has already been proven for the original synchronizing model using (PC1)--(PC4), as well as the strongly connected nature of the reduced model itself and the safety of all eleven-layer short words, we have successively established the necessary conditions required for [Thirteen-state complete exclusion](thm-eleven-audit.md#problem4-eleven-audit). Existing calculations allow for the use of any finite alphabet, the first / and second entrances from points one to three, K4, all Boolean pre-images, and also enable the examination of the availability, distance, and composition of short words within the common letter pool.
The final rejection decision of the program does not require the separate entry of a synchronizing certificate; therefore, it is applicable to these contraction candidates that are strongly connected but not necessarily synchronized.
this step**To clearly establish the correctness of the existing computational aids and the completeness of their necessary conditions**.
It is impossible for the contraction candidate to exist; therefore, the original model cannot achieve the value of twelve.

The lower bound for matching comes from [two-piece construction](thm-two-block.md#problem4-two-block-proof); taking $t=3,p=r+5$: binary, strongly connected, synchronized, and $S$ reachable. Furthermore, $\operatorname{ac}(S,A)=\min(12,11)=11$ is provided to prove (PC0).

## PC6: Two new necessary conditions for the next q=13 boundary

For $n\ge13,|S|=n-4,c(S)\ge12$, define
$J_{11}(S)=\bigcap_{|w|\le11}Sw$.
If $|J_{11}(S)|\ge n-12$, then selecting $n-12$ protected states from the intersection set means that it is neither possible to avoid nor compress these states within eleven layers, which violates (PC0). Therefore
$$
\boxed{|J_{11}(S)|\le n-13.}\tag{PC5}
$$
Furthermore, let $n=r+13,|S|=r+9,|A|=r\ge1$, assume $\operatorname{ac}(S,A)=13$.
It must be $A\subseteq J_{11}(S)$, therefore $J_{11}(S)=A$.
If the common first entrance is a single point $B=\{b\}\subseteq U$, select a letter $f$ that can be used to protect and output the complete image through this point.
Since $|uf|\le12$ is safe for all $|u|\le11$, each $Su$ must contain $b$; this forces $b\in J_{11}(S)=A$ to be in contradiction with $b\in U$. Together with the fact that the original rank is at least $n-2$, it follows that
$$
\boxed{J_{11}(S)=A,\qquad |B|\in\{2,3\}}
\tag{PC6}
$$
As a necessary condition for being considered as a candidate for the equality holds q=13.
The structural conditions in this section only provide a lower bound of eleven and an upper bound of twelve; the precise value of eleven has now been determined in [complete coverage](thm-thirteen-strip.md#problem4-q13-exact-eleven).
In the next section, the first entrance will be further tightened to exactly two points.

Small-scale verification: For the three instances $m=3,q=8$, $r=2,3,4$ constructed using the original unified two-part method, and the independent subset BFS resulting in the original /, the contraction lengths in all cases were eight. This confirms that the short-pair graph behaves consistently within the allowed number of layers. This is a program implementation check, which does not replace the general proof mentioned above, nor does it involve running the complete exhaustive search for q=12 again.
