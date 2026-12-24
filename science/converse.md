# Why no collective protocol can send fewer bits

[Rate theorem](model.md) · [Coding proof](coding.md) · [Examples](examples.md)

An extension of the resource lets us run Bob's decoder in several places. Each place receives the same message. The resulting joint state can have arbitrary correlations. A positive test on all these places bounds what the message can change.

## Replicate the decoder

Let $`\tau`$ be the initial state of all $`r`$ receiver slots in some extension, with Alice traced out. For input word $`U`$, let $`s_{U,m}`$ be the unnormalized receiver state for Alice's message $`m`$. Locality gives

```math
\sum_m s_{U,m}=\tau,\qquad 0\le s_{U,m}\le\tau.
```

Apply the same message-dependent channel $`\mathcal D_m`$ separately to each full receiver register. The normalized joint output satisfies

```math
\begin{aligned}
\omega_U &= \sum_m\mathcal D_m^{\otimes r}(s_{U,m})\\
&\le M_L\,\sigma,\\
\sigma&=\frac1{M_L}\sum_m \mathcal D_m^{\otimes r}(\tau).
\end{aligned}
```

The state $`\sigma`$ is independent of the bases. Every receiver marginal of $`\omega_U`$ is the physical output. The argument does not give Bob extra systems or assume independent outputs. Normalizing individual branches before applying the inequality would lose the message probabilities.

## Test all sites at once

Choose any finite real vector $`a`$, put $`A_i=U_i\,\mathrm{diag}(a)\,U_i^\dagger`$, and sum its copies over sites and receivers to obtain $`G_U=\sum_{i,b} A_i^{(b)}`$, with $`i`$ identifying the site in register $`b`$. Each one-site marginal has trace distance at most $`\epsilon_L`$ from its target. Therefore, for $`c=\lambda\cdot a-2\epsilon_L\|a\|_\infty`$,

```math
\begin{aligned}
Lrc &\le \mathrm{Tr}(\omega_U G_U),\\
2^{Lrc}&\le\mathrm{Tr}(\omega_U\,2^{G_U})\\
&\le M_L\,\mathrm{Tr}(\sigma\,2^{G_U}).
\end{aligned}
```

The middle step is scalar Jensen applied to the spectral distribution of $`G_U`$. The last step uses positivity of the exponential. Average the bases independently with Haar measure. The exponential factors over registers and sites because the summands act on distinct factors. Regroup the slots by site and set

```math
\begin{aligned}
X&=\mathrm{diag}(2^{a_1},\ldots,2^{a_d}),\\
T&=\int (VXV^\dagger)^{\otimes r}\,dV.
\end{aligned}
```

The mean test is $`T^{\otimes L}`$, hence $`2^{Lrc}\le M_L\|T\|^L`$. Averaging was a proof device. Alice still faces arbitrary target words.

## Which symmetry sector is largest?

Write $`x_i=2^{a_i}`$. The twirl commutes with collective rotations and permutations. Schur–Weyl duality decomposes the tensor power into sectors indexed by partitions $`\mu`$ of $`r`$ with at most $`d`$ rows. The twirl is scalar on each sector. Taking the trace on its unitary-group factor gives the normalized character $`s_\mu(x)/s_\mu(1,\ldots,1)`$.

The single row $`(r)`$ dominates every such partition. [Sra, Theorem 2](https://arxiv.org/pdf/1502.04753) gives the largest normalized character there. Its occupation basis has one vector per count, hence

```math
\|T\|=\frac1D\sum_{n\in\mathcal C}2^{n\cdot a}.
```

Here is a direct check of precisely the comparison needed. For column lengths $`c_j`$ of $`\mu`$, take the tensor product of the normalized wedges $`e_1\wedge\cdots\wedge e_{c_j}`$. This vector is of weight $`\mu`$ and killed by every raising operator, since replacing a later basis vector by an earlier one repeats a wedge entry. By highest-weight decomposition it lies in the sector labeled by $`\mu`$. For $`B=VXV^\dagger`$ its expectation on the tensor power is the product of the leading principal minors of sizes $`c_j`$. Hadamard's inequality followed by weighted arithmetic–geometric mean gives

```math
\prod_j\det B_{[c_j]}
\le \prod_i B_{ii}^{\mu_i}
\le \sum_i\frac{\mu_i}{r} B_{ii}^{r}.
```

Haar averaging the right side gives the test value on $`e_1^{\otimes r}`$, a symmetric vector. This proves the upper bound even when the original extension has weight in every sector.

## Entropy duality

Taking logs and letting the block grow at fixed $`a`$ gives

```math
\begin{aligned}
\liminf_{L\to\infty}\frac{\log_2 M_L}{L}
&\ge \log_2 D+r\lambda\cdot a\\
&\quad-\log_2\sum_n 2^{n\cdot a}.
\end{aligned}
```

For any distribution of the required mean, nonnegativity of relative entropy against weights proportional to $`2^{n\cdot a}`$ bounds the right side by $`\log_2 D-H(q)`$. To attain the best bound, first restrict to modes with positive $`\lambda_i`$. An occupation involving a deleted mode must have zero probability. On the remaining face the multinomial law with parameters $`r,\lambda`$ is feasible and strictly positive. Mixing a small amount of it into any distribution missing a count increases entropy to first order with infinite slope at the missing count. Thus the maximizer is positive on that face.

Stationarity under the linear normalization and mean constraints now gives $`q_n\propto 2^{n\cdot a}`$ on that face, with finite multipliers there. Equivalently the entropy gradient is orthogonal to the null space of the constraint matrix. Equality holds in the relative entropy comparison. Sending the deleted coordinates of $`a`$ to minus infinity recovers this value from the full sum. This last limit is taken **after** the error term vanishes. The resulting lower bound is $`\log_2 D-H_*`$.
