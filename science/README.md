# Why a shareable state can still be useful

Imagine that Alice's link to Bob is one marginal of a state with two interchangeable receivers. Alice could broadcast any forward message. If the message produced a Bell pair with Bob, the very same procedure would produce one with the other receiver. Monogamy forbids that. A classical description changes the task. Two receivers can both end up holding the state that Alice describes.

**The cost is controlled by how little the joint state has to reveal about the chosen basis.** For two qubits, the symmetric space has three directions. If Bob must receive a pure state then the joint output is fixed. For a mixed target Alice can place probability on several directions while keeping exactly the same one-receiver state. More entropy in that mixture means fewer bits to select the basis. The lower bound proves that no other sector or correlation across sites does better.

## The fixed-error staircase

For r interchangeable receivers, tolerating whole-word trace error ε reduces the pure-state rate to log₂ binom(d+m−1,m) with m=ceil(r(1−ε)).

[Read the argument](fixed-error.md) · [Check the example](../verification/check_fixed_error.py)

## Follow the argument

1. [Model and theorem](model.md) defines the physical receiver, the extension and the global error criterion.
2. [A resource with unequal communication directions](resource.md) constructs an exact measurement for one input and computes its distillable entanglement in both directions.
3. [The converse](converse.md) tests every decoder on all slots. Averaging the bases reveals the largest symmetry sector for the test.
4. [The coding proof](coding.md) converts a maximum-entropy mixture into a valid measurement with a fixed correction list and a finite error estimate.
5. [Examples](examples.md) give the subspace formula, an exactly solvable mixed qubit and a limit in which the reverse yield grows much more slowly than the logarithm of the dimension.

The [finite tests](../verification/README.md) reconstruct the qubit result in matrices. The [literature comparison](../references/related-work.md) places the result beside existing preparation and broadcasting protocols. For a first encounter with the symmetric space, start with the [learning bridge](../learning/BRIDGE.md).

[Return to the project](../README.md)
