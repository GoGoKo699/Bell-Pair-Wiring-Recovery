# Can interaction improve wiring recovery?

In the [uniform wiring problem](results.md), unrestricted rounds of local operations and classical communication give exactly the one-way score. The same upper bound holds for every separable measurement. The subtle point is to retain possible interference between different Schur sectors.

## Two bounds on the same compressed measurement

Keep the [notation](results.md) D=d^n, H=n!, p=fm/D for each present sector. The normalized input for g is the sum over sectors of √p times a unit vector ψ(g,λ). This vector is maximally entangled between the two corresponding fm-dimensional local spaces. In its multiplicity factors it always uses the same maximally entangled vector. Use conjugate Schur bases on opposite sides.

Compress each guess effect M_g to the pair of local sectors λ on the two banks. These compressions are positive separable effects and sum to identity there. Their mean success Pλ on ψ(g,λ) obeys two bounds.

* For a maximally entangled state of local dimension fm, any separable effect has expectation at most its trace divided by fm, by Cauchy–Schwarz on product vectors. The traces sum to (fm)², giving Pλ ≤ fm/H.
* All the ψ(g,λ) lie in a subspace of dimension at most f², because the multiplicity vector is fixed. Bounding each state by that projector and summing gives Pλ ≤ f²/H. This part does not need separability.

The second estimate uses a generally entangled subspace projector. We use the first estimate **before** any compression onto that subspace. Such an extra compression need not preserve separability.

## Restore every cross term

In the direct sum over guesses form the vector with components M_g^(1/2) ψ(g,λ)/√H. Its norm is √Pλ. The norm squared of the sum weighted by √p is precisely the original success probability. The triangle inequality therefore gives

    √P ≤ Σ_λ √(p f min(f,m)/H).

The [one-message ensemble](results.md) attains equality without observing the sector. This upper bound does not dephase the source. It also allows arbitrary lotteries over interactive protocols by continuity.

Consequently the [critical likelihood formula](analysis.md) applies to interactive recovery, including every finite positive subsequential limit of d^n/n!. For n=3,d=2 the two present sectors have (f,m)=(1,4),(2,2). Both caps use f², and the optimum is 3/4. The proof makes no assertion about limiting the message length or supplying external entanglement.

[Run the finite check](../verification/check_interactive_limit.py) · [Project home](../README.md)
