---
id: C-WEDGE-AUDIT
status: computer-assisted
statement: "Independent finite tests check the terminal-wedge and profile claims within the enumerated ranges."
requires: [L-WEDGE-AUDIT]
---

# Separate finite adversarial checks

[Route](main-quotients.md) · Uses [L-WEDGE-AUDIT](lem-wedge-audit.md)

<a id="direct-attack-terminal-kernel-independent-audit--6-separate-finite-adversarial-checks"></a>

The separate script `audit_terminal_kernel_independent.py` imports no
terminal checker or generator. Its output is
`data/terminal_kernel_independent_audit.json`.

- All 4,306 `(G,k)` instances for every labeled simple graph at n=2..5
  and `2<=k<=n` pass the duality equality. The sequence side uses a
  coverage dynamic program; the saturation side independently enumerates
  initial edge sets and computes clique-completion closure.
- All 2,984 applicable partition/k instances for n=2..7 pass literal
  edge-by-edge checks of the reconstructed complete-partite construction,
  its initial count, and the claimed attained sequence length.
- A deterministic sample of 1,050 congruence-respecting DFAs over the
  profiles `(2,2),(2,3),(3,3),(2,2,2),(3,4),(4,4),(7)` is checked with
  one to four letters. Synchronization is not assumed. Literal subset
  BFS identifies 24,147 compressible class subsets and checks 144,882
  inequalities for `b=1,2,3,4,5,6`. The wedge ranks use distinct
  Vandermonde state vectors and modular elimination, independently of
  the original checker. These are valid ranks with general position,
  not a claim to have maximized the generic ranks.
- Every integer size profile with minimum seven, at least two classes,
  and total n<=22 passes the corresponding conditional bound. Separate
  arithmetic checks cover the inherited h=6 finite boundary.
- 30,096 uniform `(m,h)` pairs with `2<=m<=100,2<=h<=6m-1` satisfy
  the exact gap formula, with `(2,11)` the sole equality. The paper
  concavity proof establishes the all-m statement beyond this finite scope.

Reproduction from the repository root:

    python -m direct_attack.audit_terminal_kernel_independent

The audit script uses only Python's standard library. In this session
the explicitly provided bundled Python executable was used. The first
sandboxed attempt completed its calculations but could not save the JSON;
the authorized escalated replay saved the result and exited successfully.
There was no mathematical assertion failure. No pre-existing ledger or
data file was modified by these checks.

<a id="direct-attack-terminal-kernel-independent-audit--7-what-would-constitute-genuine-additional-progress"></a>
## 7. What would constitute genuine additional progress

The exact complete-partite equality closes off a stronger conclusion
derived solely from one letter kernel and unrestricted renewing sequences.
A next general result must use either several short-terminal kernels
with their union rank correctly charged, or constraints of literal DFA
trajectories beyond arbitrary set-pair sequences. Varying b also must pay
its literal b charge and should be audited on the Cerny family before it
is presented as a route to a square bound. The current tail still takes
a separate worst compression budget at every rank; no compatibility
between minimizers at different ranks has been established.

A concrete necessary distinction is that an attaining weak-saturation
sequence only supplies abstract k-cliques and witness pairs. It supplies
neither letters implementing the consecutive set images nor suffixes
pulling every witness back to one final merged pair. A future bound using
those additional constraints would be stronger than the already sharp
one-kernel combinatorial barrier. This audit supplies no such theorem
and does not upgrade finite negative searches to universal claims.

## Verification sources

- [audit_terminal_kernel_independent.py](../scripts/direct_attack/audit_terminal_kernel_independent.py)
