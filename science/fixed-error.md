# The fixed-error staircase

Fix d ≥ 2 and r ≥ 1. Use the [pure-word model](model.md) with L arbitrary pure targets, worst-case half trace norm of the whole word, and an r-extendible shared resource. Rates and errors are upper limits as L grows. For 0 ≤ ε ≤ 1 set m=ceil(r(1−ε)). The least forward rate is log₂ Dₘ bits per letter, where Dⱼ=binom(d+j−1,j). This permits arbitrary extension correlations. At a step boundary one can approach the error from above.

## Count simultaneous passes

Replicate the decoder as in [the converse](converse.md). For M possible messages the extended output obeys ω ≤ Mσ with σ normalized and independent of the target. Test the entire requested pure word on each slot. These projections commute. Let K count the successes. Each marginal passes with probability at least one minus the trace error, so E K ≥ r(1−error).

For any j chosen slots the Haar mean of the simultaneous test, with independent Haar states per letter and the same letter across slots, is a product of normalized symmetric projectors. Its norm is Dⱼ^(−L), since the j-fold pure tensor lies in the symmetric irreducible representation and its twirl has trace one. Thus, after averaging over targets,

    Pr(K ≥ j) ≤ binom(r,j) M / Dⱼ^L,
    E K ≤ j−1 + (r−j+1) Pr(K ≥ j).

For j=m positive, any strictly smaller rate would force limiting mean at most m−1, strictly below r(1−ε). This proves the converse, including values where the latter is an integer.

## Randomize the receivers served

Use the [vanishing-error protocol](coding.md) for m slots at rate approaching log₂ Dₘ. Construct an extension by picking a uniformly random m-subset of the r slots, putting the original m-extension there with the same Alice register, and filling the rest with fixed independent states. Mix over subsets without telling Alice. This is symmetric, and the ordinary Alice–Bob marginal is an allowed shared state. Run the same measurement and decoder. Bob belongs to the served subset with probability m/r. Convexity gives worst-case error at most 1−m/r+o(1). For m=0 no messages are needed.

For two receiver slots and qubit targets the rate drops from log₂ 3 to one bit at error 1/2. A full strong converse at the vanishing-error rate therefore fails for r > 1. This argument uses pure states, the word error and the freedom to design the shared resource.

[Run the finite check](../verification/check_fixed_error.py) · [Project home](../README.md)
