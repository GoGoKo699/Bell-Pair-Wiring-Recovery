# The critical scale

Let $`d/n\to c\in(0,\infty)`$. Under Plancherel law h put $`R=p/h`$, with zero on absent blocks. The [exact formulas](results.md) become the squares of the expectations of

```math
\sqrt R,\qquad \sqrt{R\min(1,u_nR)},\qquad u_n=d^n/n!.
```

Indeed $`m/f=u_nR`$. By the hook-length and hook-content formulas,

```math
R=\prod_{b\in\lambda}(1+C_b/d),
```

where the content is column minus row. Diagrams with more than d rows have a zero factor.

## Limiting likelihood

We detail the fluctuation terms to keep the scale explicit. In the standard Young basis the sum of transpositions swapping j with a smaller index has eigenvalue the content of the box containing j (the Jucys–Murphy content rule). Under h the scalar of a central group algebra element has moments given by identity coefficients of powers, by normalized trace in the regular representation.

1. The sum of contents divided by $`\sqrt{\binom n2}`$ converges to a standard normal by the [transposition character theorem](../references/README.md). Equivalently the content sum is the class sum of all transpositions.
2. The sum of squared contents is $`\binom n2`$ plus the scalar of the sum of all 3-cycles. Indeed squaring each transposition sum counts diagonal terms and both orders of each triple with its greatest index fixed. The 3-cycle sum has mean zero and variance $`2\binom n3`$ by inverse pairs. Hence the square sum divided by $`n^2`$ tends to 1/2 in probability.
3. Maximum absolute content is $`o_{\mathrm P}(n)`$. A box with absolute content at least δn would force order n boxes of content magnitude at least δn/2 along its row or column, contradicting the square-sum bound with high probability.

Taylor expansion on this high-probability event has remainder bounded by a constant times maximum absolute normalized content times the normalized square sum. Therefore

```math
\log R\ \Longrightarrow\ Z\sim N(-1/(4c^2),1/(2c^2)).
```

Possible zero likelihoods have vanishing probability. Both amplitude variables are uniformly integrable because their squared expectations in the sense of second moments are at most $`\mathbb E_h R=1`$. Thus global success tends to $`(\mathbb E e^{Z/2})^2=\exp(-1/(8c^2))`$.

## Separation and crossover

Stirling gives $`\log u_n=n\log(ed/n)-\tfrac12\log(2\pi n)+o(1)`$. Above $`1/e`$ the multiplicity cap disappears asymptotically and one-way processing achieves the global limit. Below it the separable upper bound tends to zero. At $`c=1/e`$ use subsequences with $`u_n\to u`$ in the extended nonnegative half-line. One-way success tends to

```math
\left(\mathbb E\sqrt{e^Z\min(1,u e^Z)}\right)^2.
```

This gives zero at u = 0 and the global value at infinity. For finite positive u, the [separable measurement bound](interactive-limit.md) proves that the one-way value is optimal even with interaction. The limiting global failure even above the local threshold reflects the fixed source overlap. Preparing optimized labels before the shuffle would change that constraint.

[Main theorem](results.md) · [Sources](../references/README.md) · [Overview](../README.md)
