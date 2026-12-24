# The cost of preparing a known spectrum

[Scientific overview](README.md) · [Converse](converse.md) · [Construction](coding.md) · [Examples](examples.md)

## Operational task

Alice knows a classical description of each desired state. The dimension $`d\ge 2`$ and probability vector $`\lambda`$ are public. The input is any word of $`L`$ unitary bases $`U=(U_1,\ldots,U_L)`$. Bob must produce

```math
\begin{aligned}
\rho_i&=U_i\,\mathrm{diag}(\lambda)\,U_i^\dagger,\\
\rho(U)&=\rho_1\otimes\cdots\otimes\rho_L.
\end{aligned}
```

An eigenbasis is sufficient classical input. If only the matrices are given, Alice can choose any diagonalization locally. No input register entangled with a reference must be transmitted. Bob need not be ignorant of the description after the protocol.

Before seeing the word, Alice and Bob share an arbitrary finite-dimensional state. It may depend on the block length. It must have an extension $`\omega_{AB_1\cdots B_r}`$ such that all Alice–slot marginals equal the resource under fixed identifications. The integer $`r\ge 1`$ **counts Bob**. The condition is imposed on the entire shared resource. Averaging over permutations makes the extension permutation invariant. This symmetry of a density matrix does not require its support to lie in the symmetric subspace.

Alice chooses a local instrument and sends one classical message from an alphabet of size $`M_L`$. Bob applies a channel determined by the message. Several forward messages with no replies can be combined into one transcript by postponing Bob's operations. Classical randomness shared in advance can be included in the extension. There is no feedback, quantum communication or additional unaccounted entanglement. Local operations and storage are unrestricted.

Write $`\widehat\rho(U)`$ for Bob's output averaged over **all** outcomes, including failure. The error is

```math
\epsilon_L=\sup_U \tfrac12
\|\widehat\rho(U)-\rho(U)\|_1 .
```

This tests a whole block. Good individual marginals alone would not meet the requirement. Define $`R_r(\lambda)`$ as the infimum of $`\limsup_{L\to\infty} L^{-1}\log_2 M_L`$ over protocols with $`\epsilon_L\to0`$. Rounding a message length up costs at most one bit per block. All rate statements keep $`d,r,\lambda`$ fixed unless a separate limit is specified. Entropies and logarithms use base two, with $`\ln`$ reserved for the natural logarithm.

## Rate theorem

An occupation $`n`$ is a vector of nonnegative integers with sum $`r`$. Let $`\mathcal C`$ be their set, of size $`D=\binom{d+r-1}{r}`$. For distributions $`q`$ on this set define

```math
H_*=\max_{\mathbb E_q n=r\lambda} H(q).
```

**The optimal communication rate is**

```math
R_r(\lambda)=\log_2 D-H_*.
```

The [converse](converse.md) allows resources correlated across sites and arbitrary collective decoders. The [upper bound](coding.md) uses **one copy per site** of the same resource on local dimensions $`D`$ and $`d`$. A deterministic list of rotations works for all inputs of that length. Alice may measure collectively. Bob needs only a local rotation per site on success.

For $`r\ge 2`$ every admissible resource has zero forward distillable entanglement. The [one-input protocol](resource.md) uses the same resource to give exact preparation with at most $`D^4+1`$ messages. This separate finite bound need not achieve the block rate.

## Why the mean constraint is enough

In a symmetric tensor of $`r`$ slots, $`|n\rangle`$ denotes the normalized equal superposition of words with those counts. On tracing out all but one slot, off-diagonal entries vanish because the remaining words then have different counts. The diagonal is $`n/r`$. A mixture with probabilities $`q`$ thus has marginal $`\mathrm{diag}(\lambda)`$ precisely at the required mean. Rotating all slots supplies the target basis.

The mean is feasible by placing probability $`\lambda_i`$ on the occupation with all slots in mode $`i`$. Compactness gives an optimizer and strict concavity gives uniqueness. The [dual proof](converse.md#entropy-duality) explains how to find it. Maximizing this joint entropy reduces the information Alice needs to convey about the chosen bases. The main difficulty is ruling out less expensive extensions outside this construction.
