# One resource, two directions of communication

[Overview](../README.md) · [Model](model.md) · [Block coding](coding.md) · [Related work](../references/related-work.md)

Alice can steer a state that **every receiver can correct with the same message**. This explains why the construction works with a shareable resource. A Bell pair between Alice and one receiver would preclude that same relationship with another receiver.

## The shared state

Write $`D_j=\binom{d+j-1}{j}`$ for the dimension of the symmetric subspace of $`j`$ copies of a $`d`$-level system, with $`D_0=1`$ and $`D=D_r`$. Its occupation basis consists of normalized symmetric vectors $`|n\rangle`$ with $`|n|=\sum_i n_i=j`$. Start with

```math
|\Omega\rangle
=\frac{1}{\sqrt D}\sum_{|n|=r}
|n\rangle_A |n\rangle_{B_1\cdots B_r}.
```

The resource $`\rho_{AB}`$ is the marginal on Alice's $`D`$-dimensional register and **one** $`d`$-dimensional slot $`B=B_1`$. The other slots can be discarded before the target is chosen. The displayed vector certifies the required extension. Every permutation of the receiver slots fixes it.

On this extension, an effect $`E`$ on Alice leaves the unnormalized state $`E^T/D`$ on the symmetric subspace. This follows by expanding the two sums in the density matrix. The transpose uses the occupation basis. Tracing out the other slots commutes with applying Alice's instrument.

## Exact preparation of one target

Let $`V(U)`$ be the restriction of $`U^{\otimes r}`$ to the symmetric subspace. This representation of the unitary group is irreducible. Indeed, diagonal phases separate the occupation vectors, and the infinitesimal rotations between pairs of modes connect all occupations by moving one particle at a time. Schur's lemma therefore makes the Haar average of conjugation by $`V(U)`$ the completely depolarizing map.

Choose a finite set of rotations $`U_m`$ and probabilities $`p_m`$, independently of the target, such that for every density matrix $`W`$ on this subspace,

```math
\sum_m p_m V(U_m) W V(U_m)^\dagger=I_D/D.
```

Such a set exists with at most $`D^4+1`$ elements. Conjugation is a real linear map on a space of $`D^2`$ Hermitian coordinates. The Haar average lies in the convex hull of the compact set of these maps, so Carathéodory's theorem applies.

For a desired pure state $`\psi=|x\rangle\langle x|`$, take $`W=\psi^{\otimes r}`$. Alice measures the effects

```math
E_m=D p_m\big(V(U_m)W V(U_m)^\dagger\big)^T.
```

They are positive and sum to the identity. Outcome $`m`$ occurs with probability $`p_m`$. Bob receives $`U_m\psi U_m^\dagger`$ and applies $`U_m^\dagger`$. This is exact on every outcome. The same construction works for a mixed target by taking any density matrix supported on the symmetric subspace with that marginal, for example a mixture of tensor powers of its pure eigenstates with their eigenvalue weights.

The message needs at most $`\lceil\log_2(D^4+1)\rceil`$ bits. For fixed $`r`$ this is $`O(\log d)`$. This finite bound establishes the separation on a single input. The [coding theorem](coding.md) obtains the optimal asymptotic rate with vanishing error. Neither argument bounds the gate count for synthesizing Alice's measurement.

A qubit check illustrates why the twirl acts on all slots. For $`r=2`$ the Pauli rotations of $`|0\rangle`$ give a uniform one-qubit average. The tensor squares of these rotated states miss the symmetric vector proportional to $`|01\rangle+|10\rangle`$. The resulting effects would fail to sum to the identity on Alice's three-dimensional register.

## Why forward distillation fails

Suppose $`r\ge 2`$. Every tensor power of the resource has two equivalent Bob registers, obtained by grouping the first and second slots across copies. A protocol using only forward classical communication can be run on this extension. Alice sends the same transcript to both receivers, who apply their local decoders separately. Each final Alice–receiver marginal is the intended output.

For a proposed maximally entangled pair of local dimension $`K`$, let $`P`$ and $`Q`$ project onto that pair with the first and second receiver, respectively, tensored with identity on the other receiver. Contracting the two normalized maximally entangled vectors gives $`PQP=P/K^2`$. Thus $`\|PQ\|=1/K`$ and $`\|P+Q\|=1+1/K`$. The latter identity follows by taking the Gram matrix of the two range inclusions, whose diagonal blocks are identities and whose off-diagonal block has norm $`1/K`$.

The common overlap $`f`$ with the desired pair therefore satisfies

```math
2f\le 1+1/K.
```

Even a single Bell pair has $`f\le 3/4`$ for every block length. This is the symmetric-extension obstruction to forward distillation, using the two-receiver argument of [Bennett et al., Fig. 12](https://arxiv.org/abs/quant-ph/9604024). It applies to every resource in the model for $`r\ge 2`$. Alice's exact preparation protocol uses a classical description to choose a measurement. It has no requirement to preserve entanglement with an unknown reference.

## What reverse communication recovers

For the particular $`\rho_{AB}`$ above, the reverse and two-way distillable entanglements coincide. In ebits per copy they are

```math
\begin{aligned}
E_{B\to A}=E_{\leftrightarrow}
&=\log_2\frac{D_r}{D_{r-1}}\\
&=\log_2\!\left(1+\frac{d-1}{r}\right).
\end{aligned}
```

To see this, let $`a_i`$ lower the occupation of mode $`i`$ with coefficient $`\sqrt{n_i}`$. Define an operator from the symmetric space of $`r-1`$ particles to $`A\otimes B`$ by

```math
\begin{aligned}
J&=\sum_i a_i^\dagger\otimes |i\rangle_B,\\
J^\dagger J&=\sum_i a_i a_i^\dagger=(r+d-1)I.
\end{aligned}
```

Write $`e_i`$ for the unit occupation of mode $`i`$. Splitting one slot from a symmetric basis vector gives coefficients $`\sqrt{n_i/r}`$ on $`|i\rangle|n-e_i\rangle`$, omitting zero terms. Grouping the expansion of $`|\Omega\rangle`$ by the occupations of the remaining slots gives

```math
\rho_{AB}=\frac{JJ^\dagger}{rD}
=\frac{\Pi}{D_{r-1}},
\qquad \Pi=\frac{JJ^\dagger}{r+d-1}.
```

Here $`\Pi`$ is an orthogonal projector. Alice's entropy is $`\log_2 D`$, and the joint entropy is $`\log_2 D_{r-1}`$. The [Devetak–Winter hashing inequality, Theorem 10](https://arxiv.org/abs/quant-ph/0306078) achieves their difference with messages from Bob to Alice.

For an upper bound, take a Haar unit vector $`x`$ and define $`v_x=|x\rangle^{\otimes r}\otimes |\bar x\rangle`$, with complex conjugation in the mode basis. The average $`\sigma=\int |v_x\rangle\langle v_x|\,dx`$ is separable across Alice and Bob. We have

```math
J^\dagger v_x=\sqrt r\,|x\rangle^{\otimes(r-1)}.
```

In component $`i`$ of Bob's slot, this gives

```math
\begin{aligned}
(I\otimes\langle i|)\sigma J
&=\int (|x\rangle\langle x|)^{\otimes r}
    a_i^\dagger\,dx\\
&=a_i^\dagger/D.
\end{aligned}
```

The first equality uses $`a_i|x\rangle^{\otimes r}=\sqrt r\,x_i |x\rangle^{\otimes(r-1)}`$. The second uses the same symmetric twirl as before. Thus $`\sigma J=J/D`$, so the relative entropy of $`\rho_{AB}`$ against $`\sigma`$ equals $`\log_2(D/D_{r-1})`$.

For completeness, apply any two-way distillation protocol to $`L`$ copies of each state, then test for the desired pair of local dimension $`K`$. The separable input gives overlap at most $`1/K`$ because local operations and classical messages preserve separability. If the resource gives overlap $`f`$, data processing for relative entropy and the binary entropy bound give

```math
L\log_2(D/D_{r-1})\ge f\log_2 K-1.
```

Taking $`f\to 1`$ proves the matching converse. This is the separable comparison method of [Vedral and Plenio](https://arxiv.org/abs/quant-ph/9707035).

For $`d=r=2`$, forward distillation gives zero while the reverse rate is $`\log_2(3/2)`$ ebits per copy. The example leaves open whether efficient preparation requires any two-way distillability in general.

## Relation to cloning

With Bob as the reference and Alice as the output, $`\rho_{AB}`$ is the normalized Choi state of [Werner's universal one-to-many cloner, Eq. (3.3)](https://arxiv.org/abs/quant-ph/9804001). Indeed, the cloner sends $`|i\rangle\langle j|`$ to $`d\,a_i^\dagger a_j/(rD)`$ on the symmetric subspace. Inserting these blocks into its normalized Choi matrix gives $`JJ^\dagger/(rD)`$. For channel capacity results see [Brádler et al.](https://arxiv.org/abs/0909.3297) and [Jochym-O'Connor et al.](https://arxiv.org/abs/1103.0286). The operational question here charges messages in the opposite direction, from Alice to Bob.
