# Which part of the result is new?

[Scientific account](../science/README.md) · [Bibliography](references.bib) · [Learning bridge](../learning/BRIDGE.md)

## Preparation and distillation

[Bennett, Hayden, Leung, Shor and Winter](https://arxiv.org/abs/quant-ph/0307100) study the communication and entanglement resources of remote preparation. [Berry and Sanders](https://arxiv.org/abs/quant-ph/0209093) connect the asymptotic communication cost for mixed-state ensembles to Holevo information. [Bab Hadiashar, Nayak and Renner](https://arxiv.org/abs/1802.07795) analyze approximate one-shot preparation with prior entanglement. These results provide the preparation framework and the unrestricted benchmark. Here the restriction is on which initial states can be shared, even if their local dimensions are arbitrarily large.

[Kundu and Lalonde, v2, Theorems 1.1 and 1.2](https://arxiv.org/pdf/2602.09428v2) consider maximally mixed states on specified rank-k subspaces. Their communication lower bound applies with mixed assistance. Their main entanglement implication uses a **pure shared state**. Section 1.3.1 asks about extending distillation bounds to mixed assistance and discusses conditional smooth min-entropy. The distinction between a mixed **target** and mixed **assistance** matters here.

Our [one-input protocol](../science/resource.md#exact-preparation-of-one-target) prepares arbitrary pure targets exactly with logarithmic communication in the dimension at fixed extension order. Its mixed resource admits a second Bob and has zero distillable entanglement in the direction of the message. This rules out a general forward-distillation necessity of the proposed kind. The example permits distillation with reverse communication. It leaves open whether resources with no two-way distillable entanglement can accomplish the same efficient preparation. The [growing-order example](../science/examples.md#two-limits-with-different-meanings) further distinguishes sublinear communication from a large two-way yield.

## Broadcasting and the marginal constraint

[Hillery et al.](https://arxiv.org/abs/2204.10272) broadcast restricted qubit and qutrit families, including equatorial qubits to multiple receivers. [Kumar and Pathak](https://arxiv.org/abs/2305.00389) connect broadcasting known states to multiparty remote preparation. We use the same operational distinction between knowing a description and receiving an unknown quantum register. Sending the same transcript to several decoders is a proof tool here. A single receiver gets the physical output.

[Cheng, Gao and Berta](https://arxiv.org/abs/2304.12056) give a simulation theorem for a specified quantum broadcast channel with entanglement assistance. Here the basis word is classical, the message is common and only the individual receiver state is prescribed. A simulation bound that fixes the joint output still leaves an optimization over possible correlations. Treating all receivers as one laboratory also permits joint corrections they could not perform separately. The [mixed qubit example](../science/examples.md#a-mixed-qubit-that-needs-correlations) gives different costs for independent and correlated extensions. The [construction](../science/coding.md) uses only single-site corrections on Bob's side.

## Tools and scope of the claim

- The [converse](../science/converse.md) applies [Sra's normalized Schur inequality, Theorem 2](https://arxiv.org/pdf/1502.04753) to bound a positive test on every representation sector. The occupation entropy follows from finite-dimensional convex duality. The same test controls arbitrary correlations across letters.
- The [coding proof](../science/coding.md#make-the-list-independent-of-the-target) uses [Tropp's matrix Chernoff theorem](https://arxiv.org/pdf/1004.4389). Symmetric steering, randomness in the existence proof and a finite net make a single pre-agreed list work for the entire orbit with one shared resource per site.
- The [distillation calculation](../science/resource.md) uses the [two-receiver obstruction](https://arxiv.org/abs/quant-ph/9604024), [hashing inequality](https://arxiv.org/abs/quant-ph/0306078) and [relative entropy comparison](https://arxiv.org/abs/quant-ph/9707035). The state is a normalized Choi state of [Werner's cloner](https://arxiv.org/abs/quant-ph/9804001). [Brádler et al.](https://arxiv.org/abs/0909.3297) and [Jochym-O'Connor et al.](https://arxiv.org/abs/1103.0286) analyze cloning channel capacities.

The contribution is the preparation cost under a receiver-extension constraint, its attainment with one specified resource per target and its separation from forward distillation. The symmetric state, the general entropic tools and the cloning transformation are established ingredients. This comparison is scoped to the cited results.
