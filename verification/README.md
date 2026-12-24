# Finite checks

[Overview](../README.md) · [Communication model](../science/model.md) · [Shared state](../science/resource.md)

Run [check.py](check.py) from the repository root with Python and NumPy. The checks use no random draws or downloaded data. The tested versions are Python 3.12.16 and NumPy 2.3.5.

```sh
OPENBLAS_NUM_THREADS=1 python3 -B verification/check.py
```

## Why correlations matter

For a qubit with eigenvalues 5/7 and 2/7, the symmetric pair carries weights 4/7, 2/7 and 1/7 on its three occupation states. Tracing out one qubit gives the target. The script averages over the 24 rotations of the cube. These rotations permute the three coordinate axes with signs, so their first and second angular moments agree with the uniform spherical moments needed here.

| Check | Expected bits per target |
| --- | ---: |
| Entropy gain for the symmetric pair | 0.206179007235 |
| Dual bound from the largest averaged eigenvalue | 0.206179007235 |
| Entropy gain for the product pair | 0.265276258893 |

The product pair has the correct marginal but occupies the antisymmetric sector too. Its larger entropy gain illustrates the cost of forcing independence.

## What else is tested

- **Counting.** Enumerate occupations for 168 triples of dimension, particle count and subspace rank. Compare the complete histogram with the product of the two subspace dimensions and verify the mean exactly.
- **Steering.** Discard the second particle before Alice measures. Check positivity and completeness of her 24 effects, then verify Bob’s corrected state and probability for every outcome. Two targets in a complex basis exercise both pure and mixed inputs. The 24 outcomes provide a finite example, with no claim of minimum message count.
- **Distillation.** For dimensions 2 through 4 and particle counts 1 through 4, build the receiver marginal and comparison state using symmetric particle splitting. Check the latter’s action on the former’s support and the reverse coherent information. Separability follows from the mixture of product states in the [resource proof](../science/resource.md).

Floating-point equalities use absolute tolerance 10⁻¹². These tests check finite identities. The asymptotic rate and the bound for arbitrary extensions require the proofs in the [scientific account](../science/model.md).
