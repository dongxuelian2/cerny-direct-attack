# Stationary weights and algebraic tests

[All topics](../main.md)

## Target

Construct probability laws or positive defect balances that imply fast inverse growth. Distinguish a full-row stationary law from stationarity on an invariant subspace.

## Current Result

Let $D(w)=[Q]P_w-[Q]$. If for every singular $f$ a positive multiple of $D(f)$ plus a nonnegative combination of $D(fg)$ over original letters vanishes, [T-POSITIVE-DEFECTS](thm-positive-defects.md) extends every nontrivial set within $n$ and gives $\operatorname{rt}\le1+n(n-M)$, with $M$ the largest letter fibre. [L-PROJECTED-STATIONARITY](lem-projected-stationarity.md) gives a reset to $q$ in $(n-1)(d-1)$ from a positive original-letter average stationary on a $d$-dimensional invariant column space containing $\mathbf1,e_q$.

## Proof Routes

- **Local balances.** [Binary balance](thm-binary-balance.md) tests a defect-one letter with a permutation. [Positive defects](thm-positive-defects.md) gives a general sufficient condition. [Exact correction cost](thm-correction-cost.md) measures the price of forcing an exact negative.
- **Full-row mixtures.** [T-CERNY-STATIONARITY](thm-cerny-stationarity.md) gives minimum maximum support length $n$ on $C_n$ when some singular word has positive weight. [T-WEAK-SUPPORT](thm-weak-support.md) gives $\lceil3n/2\rceil-1$ on a family with reset length $n$.

## Obstructions

Allowing only permutations can make a stationary mixture irrelevant to synchronization. Positive singular support may itself be expensive. The projected argument in [L-PROJECTED-STATIONARITY](lem-projected-stationarity.md) requires strict positivity on the original letters and invariance of the column space.

## Next Steps

Look for small invariant spaces supporting a chosen singleton. Compare [cut stationarity](thm-head-stationarity.md) with the full-row obstruction in [T-WEAK-SUPPORT](thm-weak-support.md). Check whether the proposed law still charges every required letter.
