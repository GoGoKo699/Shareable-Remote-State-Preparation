# Remote state preparation with shareable entanglement

**Can Alice prepare a state for Bob if their shared resource cannot yield even one reliable Bell pair by forward communication?** Yes. Alice knows the state she wants Bob to receive. She can use that knowledge to choose a measurement and send Bob the index of a rotation to undo.

Suppose the shared state admits $`r`$ interchangeable receiver slots, including Bob. Only Bob needs to be present. For $`r\ge 2`$, Alice cannot distill Bell pairs with messages going only to Bob. Yet for arbitrary pure states in dimension $`d`$, the optimal asymptotic cost in forward classical bits per target is

```math
R_r=\log_2\binom{d+r-1}{r}.
```

For a qubit and two slots this is **log₂ 3 ≈ 1.585 bits**. Two identical pure qubits live in a three-dimensional symmetric space. Alice can exploit that space even though Bob has just one qubit.

## The fixed-error staircase

For r interchangeable receivers, tolerating whole-word trace error ε reduces the pure-state rate to log₂ binom(d+m−1,m) with m=ceil(r(1−ε)).

[Read the argument](science/fixed-error.md) · [Check the example](verification/check_fixed_error.py)

Run `python3 verification/check_fixed_error.py` from the repository root.

## What changes for mixed states?

Fix the eigenvalues and let Alice choose an arbitrary eigenbasis at each site. The most economical joint state of the receiver slots can have correlations. For two qubit slots the following rates illustrate the effect.

| Target eigenvalues | Bits per target | Reason |
| --- | ---: | --- |
| 1, 0 | 1.584963 | The two slots must agree on a pure state. |
| 5/7, 2/7 | 0.206179 | Symmetric occupations have probabilities 4/7, 2/7, 1/7. |
| 1/2, 1/2 | 0 | The target is independent of the basis. |

The [rate theorem](science/model.md) holds for fixed dimension, extension order and spectrum as the block grows. Error is the worst-case trace distance on the **whole product** and tends to zero. For a single input there is also an [exact protocol](science/resource.md) with logarithmic communication in the dimension at fixed extension order. Its finite message bound need not be optimal.

## How the protocol works

1. Share one [symmetric-space resource](science/resource.md) per target. Alice holds the purifying register of the full extension and Bob retains one slot.
2. Alice chooses a distribution of occupation numbers with the desired mean and maximum entropy. She rotates this mixture into each target basis and uses its likely block outcomes to build a joint measurement.
3. Alice sends one index from a fixed list. Bob uses it to undo one local rotation on each output. The [coding proof](science/coding.md) counts the failure outcome and establishes a uniform error bound.

The rate charges communication. The shared resource, measurement synthesis and classical description of the list can be expensive. The task supplies classical descriptions and does not transmit an unknown input. The example [allows distillation in reverse](science/resource.md#what-reverse-communication-recovers).

## Reading routes

| Start with a question | Read |
| --- | --- |
| Why does the communication direction matter? | [Physical picture](science/README.md) and [distillation proof](science/resource.md) |
| What prevents a better collective strategy? | [Converse](science/converse.md) and [coding theorem](science/coding.md) |
| How do I compute a rate? | [Examples and limiting cases](science/examples.md) |
| Which results are inherited? | [Related work](references/related-work.md) and [bibliography](references/references.bib) |
| Where should I start learning? | [Bridge](learning/BRIDGE.md) and [30 milestones](learning/MILESTONES.md) |
| Where are the definitions and tests? | [Reading guide](llms.txt) |

## Reproduce the examples

From the repository root, with Python and NumPy, run

```sh
OPENBLAS_NUM_THREADS=1 python3 -B verification/check.py
```

The [verification guide](verification/README.md) explains the occupation counts, the two-qubit rate, all 24 steering outcomes and the reverse distillation checks.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
