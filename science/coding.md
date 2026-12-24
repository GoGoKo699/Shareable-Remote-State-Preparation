# A fixed list of corrections works for every input

[Model](model.md) · [Shared state](resource.md) · [Converse](converse.md) · [Examples](examples.md)

We prove the upper bound with one copy of the same shared state per target. The only randomness at run time that the construction needs comes from Alice's measurement. Random rotations are used to **prove that a fixed list exists**.

## Build a joint state with the right marginal

Let $`q`$ maximize the occupation entropy in the [rate theorem](model.md#rate-theorem). For one site put

```math
W=\sum_{n\in\mathcal C}q_n |n\rangle\langle n|.
```

Its one-slot marginal has eigenvalues $`\lambda`$ in the chosen coordinate order. Write $`V(U_i)`$ for the action of $`U_i^{\otimes r}`$ on the symmetric space. Applying this rotation gives each slot the specified state. The corresponding extension of a word is a rotated copy of $`W^{\otimes L}`$. Its support space has ambient dimension $`K=D^L`$. Tracing out all but one slot per site returns the desired product.

The [resource](resource.md#the-shared-state) is the marginal of a maximally entangled pair between Alice and this ambient space. The other receiver slots are used only to analyze the protocol. Every operation below acts on Alice's actual register or Bob's actual register.

## Truncate before rotating

For $`n`$ drawn from $`q`$ let $`Z=-\log_2 q_n`$ on its positive support. It has mean $`H_*`$ and finite variance $`v`$. Fix $`\delta\gt 0`$. Retain just those occupation words whose probability is at most $`2^{-L(H_*-\delta)}`$. Their total mass $`t`$ obeys

```math
1-t\le \frac{v}{L\delta^2}
```

by Chebyshev's inequality on the independent information values. If the positive weights are uniform, use $`\delta=0`$ and $`t=1`$ directly. Work with $`t\gt 0`$. Normalize the retained state and rotate it into the word's bases, calling the result $`W_U`$. Its trace distance to the untruncated extension is $`1-t`$, since they are diagonal in the same basis. Define

```math
B=\frac{2^{L(\log_2 D-H_*+\delta)}}{t}.
```

Then $`K\|W_U\|\le B`$ uniformly. This bound is why high-probability eigenvectors were removed. Keeping a typical collection without controlling the **largest** retained weight would be insufficient.

## Make the list independent of the target

Choose $`0\lt\eta,\alpha\le 1`$. Take an operator-norm net of radius $`\eta/L`$ in the unitary group at each site. A maximal separated set suffices. Disjoint Frobenius balls of half that radius about its points fit inside a ball of radius $`\sqrt d+\eta/(2L)`$ in real dimension $`2d^2`$. Thus the number of net words is at most

```math
N=\left(1+2\sqrt d\,L/\eta\right)^{2Ld^2}.
```

Here operator separation implies Frobenius separation. Replacing a basis by its nearest net point changes the physical single-site state by trace distance at most $`\eta/L`$, by expanding the difference of the two conjugations. Telescoping products costs at most $`\eta`$ for the entire word. Alice rounds the input first. No approximation to the rotation on a fictitious receiver needs to be communicated.

For each message $`m=1,\ldots,M`$ draw independent Haar rotations $`U_{mi}`$ on the individual $`d`$-level systems, independently across sites too. Set $`C_m=\bigotimes_i V(U_{mi})`$. For each fixed rounded word $`U`$, the independent matrices

```math
Y_m=K C_m W_U C_m^\dagger
```

are positive, bounded above by $`BI`$ and have expectation $`I`$. The last identity follows by successively averaging each irreducible symmetric representation, even though truncation correlates the sites.

The upper tail of [Tropp's matrix Chernoff bound, Theorem 1.1](https://arxiv.org/pdf/1004.4389) gives

```math
\Pr\left\{\left\|\frac1M\sum_m Y_m\right\|
\gt 1+\alpha\right\}
\le K e^{-M\alpha^2/(3B)}.
```

We used $`(1+\alpha)\ln(1+\alpha)-\alpha\ge \alpha^2/3`$ on the stated interval. A union bound over the net now gives at least one list satisfying the operator bound simultaneously for every rounded input if

```math
M=\left\lceil
3B\alpha^{-2}\big(1+\ln K+\ln N\big)
\right\rceil .
```

Fix any such list as part of the protocol. Only its index travels. The list may be large, and finding it efficiently is outside the communication claim.

## Turn the list into a measurement

For the rounded word, Alice takes the transpose in the product occupation basis and uses the effects

```math
E_m=\frac{Y_m^T}{M(1+\alpha)},\qquad
E_0=I-\sum_{m=1}^M E_m.
```

The fixed-list bound makes the residual effect positive. By the steering identity, each successful outcome has probability $`1/[M(1+\alpha)]`$ and prepares $`C_m W_U C_m^\dagger`$ on the extension. The physical receiver applies $`U_{mi}^\dagger`$ at site $`i`$. Tracing out the other slots commutes with their rotations, so this correction returns the one-receiver marginal of $`W_U`$ with no access to the discarded slots. For message zero Bob outputs any fixed state.

The protocol costs $`\lceil\log_2(M+1)\rceil`$ bits. Contractivity under partial trace, the net approximation and convexity give the finite guarantee

```math
\epsilon_L\le \eta+(1-t)+\frac{\alpha}{1+\alpha}.
```

This includes all failures. For fixed parameters take $`\eta=\alpha=L^{-1/4}`$ and, if $`v\gt 0`$, $`\delta=L^{-1/4}`$. Then $`t\to 1`$, the error tends to zero and $`\ln N=O(L\ln L)`$. The logarithm of the prefactor outside $`B`$ is only $`O(\log L)`$. Dividing by $`L`$ yields the [converse rate](converse.md#entropy-duality).

The local dimensions of the shared resource across the block are $`D^L`$ for Alice and $`d^L`$ for Bob. This proof uses no independent bank of possible output blocks. It does allow a joint measurement on Alice's side, arbitrary local precision and pre-agreed lists. None of these are computational efficiency estimates.
