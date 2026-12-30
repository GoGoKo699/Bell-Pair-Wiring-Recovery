# Recovering a uniform permutation

Write $`D=d^n`$ and $`H=n!`$. Alice and Bob receive the normalized maximally entangled vector of dimension D with a uniform permutation g acting on Bob's tensor factors. There is no external entanglement, advice or extra copy. Compare a global POVM with one-way classical communication from Alice, allowing joint measurements within each bank. Charge success on every attempt. Relabelling Bob's slots using uniform shared randomness equalizes success over permutations if desired.

In Schur–Weyl notation each bank decomposes into $`\bigoplus_\lambda V_\lambda\otimes W_\lambda`$, where the symmetric group acts irreducibly on V of dimension f and W has dimension m. Sum over partitions of n, setting m to zero for too many rows. Let $`p=fm/D`$ and $`h=f^2/H`$, each a probability law (partition subscripts suppressed).

**Exact optima.**

```math
P_{\rm global}=\left(\sum_\lambda\sqrt{ph}\right)^2,
\qquad
P_{\rightarrow}=\left(\sum_\lambda\sqrt{p f\min(f,m)/H}\right)^2.
```

## The pure orbit calculation

For a unit vector ψ and its uniform group orbit let R be the averaged density matrix. For a powered inverse restrict to its support. The measurement vectors $`R^{-1/2}U_g\psi/\sqrt H`$ resolve that support, and may be completed arbitrarily elsewhere. As R commutes with the group, all quantities $`\langle U_g\psi,R^{-1/2}U_g\psi\rangle`$ equal their average $`\mathrm{Tr}\sqrt R`$. The resulting success is $`(\mathrm{Tr}\sqrt R)^2/H`$. This is optimal since $`(\mathrm{Tr}\sqrt R)\sqrt R/H`$ dominates every prior-weighted orbit projector by Cauchy–Schwarz after conjugation with the inverse square root of the dominating operator. Its trace equals the score.

By Schur orthogonality, a component of squared norm q contributes $`q I_V/f\otimes\tau_W`$ to R, with τ the normalized reduced state. Thus it contributes $`\sqrt{q f}\,\mathrm{Tr}\sqrt\tau`$ to the amplitude before division by $`\sqrt H`$. Its trace factor is at most $`\sqrt{\min(f,m)}`$ by Schmidt rank, attained by a flat Schmidt distribution on this many terms.

Globally Alice is part of the multiplicity register. Bob's marginal is maximally mixed, so the weights are p and each carrier V is maximally mixed even conditional on its sector. This attains trace factor $`\sqrt f`$. Substitution proves the first expression.

## Why Alice cannot choose free labels

Refine Alice's measurement to rank one and report the refinement. Before Bob's unknown permutation, she remotely prepares a pure ensemble averaging to $`I/D`$, since her marginal action cannot signal. Her outcomes carry no permutation information. Conversely any such ensemble with probabilities u and vectors ψ is realizable by effects $`Du|\bar\psi\rangle\langle\bar\psi|`$ in the shared basis.

For given sector weights q the orbit bound uses the original dimensions f and m. The square of a positive weighted sum of square roots of q is concave by expansion into linear and geometric mean terms. Hence averaging Alice's messages bounds the score by the value at the average weights p.

To attain this, take one template with weights p and maximally entangled components of ranks $`\min(f,m)`$. Randomize relative sector signs independently and apply independent unitary error bases on each V and W (cyclic shifts and clock phases suffice). This ensemble removes cross terms and averages each block to its scalar identity with the required weight. All members retain their Schmidt data, so every conditional optimum attains the same value. This constructs a finite classical message protocol. No short-message or efficient basis-change claim is made.

For any interactive local measurement, the effect assigned to each guess is separable. Its expectation on the corresponding maximally entangled vector is bounded by its trace divided by D, first on product vectors by Cauchy–Schwarz and then by summing. Completeness gives the upper bound $`D/H`$ on average success.

[The critical scale](analysis.md) · [Sources](../references/README.md) · [Overview](../README.md)
