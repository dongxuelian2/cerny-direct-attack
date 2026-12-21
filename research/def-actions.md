---
id: D-ACTIONS
status: proved
statement: "In a finite complete DFA (Q,Σ), words act on the right, S(uv)=(Su)v, and w⁻¹T={q:qw∈T}. Rank is |Qw| and corank is n−|Qw| for n=|Q|. A reset has rank one. Its minimum length rt counts original letters."
requires: []
---

# Actions, images, kernels and reset time

[Route](main-compression.md)

The empty word has length zero and acts as the identity. A letter is a total map on $Q$. For a subset $S$, $Sw=\{qw:q\in S\}$ and $w^{-1}S=\{q:qw\in S\}$. Inverse images are defined without invertibility. The kernel of $w$ partitions $Q$ into the nonempty fibres of this map. An image is reachable if it equals $Qv$ for some word $v$. Compression means $|Sw|<|S|$.

A DFA is **synchronizing** if some word resets it. It is **strongly connected** if there is a word sending $p$ to $q$ for every ordered pair $p,q$. A binary DFA has two letters. Unless a result specifies another cost model, a composite transformation costs its original word length. A row $x$ is pushed forward by $(xM_w)_q=\sum_{pw=q}x_p$, so multiplicities are retained.

The common convention for $C_n$ is a rotation $i\mapsto i+1\bmod n$ and a fold $n-1\mapsto0$ fixing all other states. Several proofs conjugate this action or swap the letter names. Use their stated transition tables when evaluating a literal word.
