---
id: L-STAR-EXIT
status: proved
statement: "For a graph with t centres having two private leaves each, arbitrary centre edges and isolates, let R be leaves plus isolates, |R|≥3. If each letter of a strongly connected synchronizing DFA is injective on R, every independent (|R|−1)-set exits that family within five letters."
requires: [L-PREFIX-GROWTH]
---

# Four exit sets for the private-leaf equality core

[Route](main-short-pairs.md) · Uses [L-PREFIX-GROWTH](lem-prefix-growth.md)

<a id="problem4-star-core-four-row-domain"></a>

**Analytic proof.** More generally, let G denote a graph consisting of t centers, each with two private leaves; edges can be added arbitrarily between the centers, and any isolated vertex J can also be included. Let R represent all the leaves and isolated vertices, and let |R|≥3, ℱ denote all the independent sets of size |R|−1. In a strongly connected synchronous automaton, if each symbol is injective on R, then the shortest word length for any member of ℱ to “leave” the graph ℱ is at most five. Here, “leaving” includes the possibility of the size of the set decreasing.

**Proof.** R is the unique maximum independent set. Strong connectivity supplies a letter a with Ra≠R. By injectivity Ra has the same size as R and hence contains an edge uv of G. Write x,y for its unique preimages in R.
All members of ℱ are still general t versions of (LCS3). If (R\{z})a∈ℱ, one endpoint of uv must be deleted; therefore, in z∈{x,y}, there can be at most two such rows. If X_i a∈ℱ, the (R\B_i)a that is initially included must also be independent; thus, in B_i∩{x,y}≠∅, private leaf pairs do not intersect with each other, so there can also be at most two such rows. Hence

$$
 |\{T\in\mathcal F:Ta\in\mathcal F\}|\le4.\tag{LCS4}
$$

Let D={T∈ℱ: act on all letters b, Tb∈ℱ}; then |D|≤4. Synchronization and |R|−1≥2 ensure that every set in ℱ will eventually leave. Before the last transition, except for the last ℱ vertex, all other vertices on the shortest exit path belong to D and are distinct from each other. Therefore, the exit length is ≤|D|+1≤5.
For G=P_h and h≥1, it is automatically true that each letter has a one-to-one correspondence on R. After exit, at most h steps are required for compression to obtain c(S)≤h+5.

**The remaining precise domain for the thirteen-step equality holds.** At the aforementioned nine branches P₈, the distance at which c(S)=13 causes ℱ to exit is exactly five, |D|=4. For a letter a that moves away from R, (LCS4) must equality hold.
Therefore, different values for i,j, x∈B_i, and y∈B_j can be selected to achieve this goal.

$$
 \boxed{D=\{R\setminus\{x\},R\setminus\{y\},X_i,X_j\}.}\tag{LCS5}
$$

All the actual S images of length ≤3 belong to D. Their number is at least four; if the growth of the row family had stopped earlier, they would have closed under all letters and could not have achieved synchronization. Therefore, these short images precisely cover D.
If leaving D is considered the exit condition, then the shortest exit distances for the four members are precisely a permutation of 1,2,3,4.
These are the shortest five-step ℱ exit paths for four different vertices in D.
All isolated vertices belong to each member of D; in the first three layers, no variant that omits any isolated vertex is allowed.
This conclusion retains the identity of the actual letter and the true state, without using composite anonymous isolated vertices as representations.

The joint test below checks compatibility of this four-set distance chain with the P₈ pair distances and excludes the nine-vertex branch. Smaller low-cover cores still require separate treatment. (LCS4) alone does not give a uniform twelve-step bound.

**Independently finite control.**`check_low_cover_support.cpp` Check a total of 33867 simple labeled graphs of type 1–6 points to verify the classification based on inequality supports and positive defect equality holds (for 410 graphs where equality holds).
Also verify the 27 parameters of the star family, as well as the 16 label selections for the two types of kernels with zero to three isolated vertices each.
For all the central graphs of t=1 with zero to two isolated vertices, as well as those of t=2 with zero to one isolated vertex, the 1743806 actual mappings were thoroughly examined. Among them, 259956 mappings are injective on R and remove R; all of them satisfy condition (LCS4). For the 1024 mappings involving four rows, the respective support sets all satisfy the form specified by (LCS5). The fact that the identity mapping preserves the anti-control structures involving more than four rows indicates that the condition “remove R ” cannot be omitted. These controls support the aforementioned analytic proof and do not constitute a complete exclusion for the nine-point automaton.

```sh
python3 run.py script scripts/problem4/check_low_cover_support.cpp
```

## Verification sources

- [check_low_cover_support.cpp](../scripts/problem4/check_low_cover_support.cpp)
