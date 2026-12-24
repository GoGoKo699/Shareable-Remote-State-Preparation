# The path from one receiver to the optimal rate

[Bridge and source](BRIDGE.md) · [Scientific account](../science/README.md) · [Project](../README.md)

The first 13 milestones assemble the language of local measurements, correlations, symmetry and entropy. The final 17 use those ideas to build a protocol, prove its optimality and interpret the two communication directions. Section numbers refer to [Watrous, 2018 draft](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf). Each linked proof supplies the project-specific step.

## Background and preliminaries

### M01 · What does Alice know?

Compare selecting a state from a description with transferring an unknown register. This distinction determines which correlations must survive.

Starting point · Watrous §2.1.3 · [Model](../science/model.md#operational-task)

### M02 · What can Bob check?

Use a partial trace to predict every measurement on one slot. This is how a larger hypothetical system describes the real output.

Builds on M01 · Watrous §2.1.3 · [Model](../science/model.md#why-the-mean-constraint-is-enough)

### M03 · How costly is a wrong block?

Relate trace distance to the best binary test. Distinguish a constraint on every site from one on the entire output.

Builds on M02 · Watrous §3.1.1 · [Model](../science/model.md#operational-task)

### M04 · Why keep the probability on a branch?

Track an effect using an unnormalized conditional state. Summing all branches must recover the state seen before the message.

Builds on M02 · Watrous §2.3 · [Converse](../science/converse.md#replicate-the-decoder)

### M05 · Where does the transpose come from?

Expand a maximally entangled vector on both sides of a density matrix. Match the two indices with the measurement effect.

Builds on M04 · Watrous §2.1.3, 2.3 · [Resource](../science/resource.md#the-shared-state)

### M06 · Which communication can be replayed?

Collapse a forward transcript into one message and a local decoder. Locate the step a reply from Bob would invalidate.

Builds on M04 · Watrous §6.1.2 · [Model](../science/model.md#operational-task)

### M07 · What is shareable?

Group tensor powers by receiver and preserve the same Alice marginal. Explain why this gives two usable decoders for a forward protocol.

Builds on M02, M06 · Watrous §6.2.2, 7.1.2 · [Resource](../science/resource.md#why-forward-distillation-fails)

### M08 · What does a bosonic occupation count?

Group ordered words into equally weighted symmetric vectors. Count the resulting basis, including the middle vector for two qubits.

Builds on M02 · Watrous §7.1.1 · [Model](../science/model.md#why-the-mean-constraint-is-enough)

### M09 · Where could a competing protocol live?

Use the two-qubit singlet projector to separate a permutation-invariant state from one supported on symmetric vectors.

Builds on M07, M08 · Watrous §7.1.1–7.1.2 · [Converse](../science/converse.md#which-symmetry-sector-is-largest)

### M10 · What does averaging a basis erase?

Explain why independent Haar averages at each site erase a chosen orientation, and why an invariant subspace still matters.

Builds on M08, M09 · Watrous §7.2.1 · [Resource](../science/resource.md#exact-preparation-of-one-target)

### M11 · What fixes an entropy maximum?

Derive the entropy bound against any positive reference distribution. Identify its equality condition and how to treat unused modes.

Builds on M08 · Watrous §5.1 · [Converse](../science/converse.md#entropy-duality)

### M12 · How can a rare event matter to coding?

Compare mass, rank and maximum eigenvalue in a long product. Relate information fluctuations to a truncation error.

Builds on M03, M11 · Watrous §5.3.1–5.3.2 · [Coding](../science/coding.md#truncate-before-rotating)

### M13 · How do these ingredients fit together?

Sketch the system before and after a message. Mark the real Bob, the hypothetical slots, the classical index, and the joint state whose entropy may lower the cost.

Builds on M05, M07, M09, M10, M12 · Watrous §2.3, 7.1 · [Model](../science/model.md#rate-theorem)

## Narrative and innovation

### M14 · Can one resource supply every basis?

Trace all but one slot from the symmetric purification. Show that the steering identity still predicts Bob’s conditional state.

Builds on M13 · Watrous §2.1.3 · [Resource](../science/resource.md#the-shared-state)

### M15 · Why does a finite list suffice for exact preparation?

Apply convexity to the averaged conjugation map. Explain why choosing a list separately for each input would hide a communication cost.

Builds on M10, M14 · Watrous §4.1.1 · [Resource](../science/resource.md#exact-preparation-of-one-target)

### M16 · Why does Bob need only one rotation?

Commute tracing out the other slots with their unitary corrections. Connect the full symmetric measurement to the actual local operation.

Builds on M14, M15 · Watrous §2.2.1 · [Resource](../science/resource.md#exact-preparation-of-one-target)

### M17 · Why can’t this scheme supply a Bell pair?

Estimate the overlap of the two candidate Bell subspaces. Translate monogamy into the three-quarter ceiling for one Bell pair.

Builds on M07, M16 · Watrous §6.2.2 · [Resource](../science/resource.md#why-forward-distillation-fails)

### M18 · How much does a reply change?

Split a symmetric vector into a particle and a remainder. Use the resulting entropies to identify the direction in which hashing is useful.

Builds on M14, M17 · Watrous §5.2, 6.2.2 · [Resource](../science/resource.md#what-reverse-communication-recovers)

### M19 · Why is the reverse yield tight?

Build the separable comparison state with a conjugate vector and test the proposed maximally entangled output. Connect its overlap to the entropy bound.

Builds on M18 · Watrous §6.1.1 · [Resource](../science/resource.md#what-reverse-communication-recovers)

### M20 · Which mixed extension should Alice prepare?

Use the one-slot mean to trade freedom in the joint state for higher entropy. Check the two-qubit weights against both marginals.

Builds on M11, M14 · Watrous §5.1, 7.1.1 · [Examples](../science/examples.md#a-mixed-qubit-that-needs-correlations)

### M21 · How does a message constrain all outputs?

Sum the unnormalized steered states after applying each decoder. Obtain one input-independent state dominating the output up to the alphabet size.

Builds on M04, M06, M13 · Watrous §2.2.1 · [Converse](../science/converse.md#replicate-the-decoder)

### M22 · How can a local test see the whole protocol?

Exponentiate a sum of commuting single-slot tests. Apply Jensen in the spectral basis and average independent target orientations.

Builds on M03, M10, M21 · Watrous §7.2.1 · [Converse](../science/converse.md#test-all-sites-at-once)

### M23 · Why can no other sector win?

Compare the averaged principal minors on a highest-weight vector to a symmetric power. Account for sectors absent from Alice’s construction.

Builds on M09, M22 · Watrous §7.1.2 · [Converse](../science/converse.md#which-symmetry-sector-is-largest)

### M24 · When does the test become sharp?

Match the test parameters to the Gibbs weights. Justify the order of limits when a spectral entry vanishes.

Builds on M11, M20, M23 · Watrous §5.1.2 · [Converse](../science/converse.md#entropy-duality)

### M25 · How do likely words become measurement effects?

Control the largest retained weight and the lost probability separately. Relate the exponent to the converse.

Builds on M12, M20, M24 · Watrous §5.3.1 · [Coding](../science/coding.md#truncate-before-rotating)

### M26 · How can one list cover a continuum?

Round each local basis at precision inversely proportional to block length. Explain how the resulting errors accumulate.

Builds on M03, M25 · Watrous §3.1.1 · [Coding](../science/coding.md#make-the-list-independent-of-the-target)

### M27 · Where does the communication saving enter?

Track the matrix norm bound, dimension factor and logarithm of the net size in the concentration estimate. Show that only the occupation term contributes to the limiting rate.

Builds on M10, M26 · Watrous §7.2.1 · [Coding](../science/coding.md#make-the-list-independent-of-the-target)

### M28 · What happens when the measurement fails?

Build the residual effect, count its message and control the unconditional global error. Combine this with the lower bound.

Builds on M16, M24, M27 · Watrous §2.3, 3.1.1 · [Coding](../science/coding.md#turn-the-list-into-a-measurement)

### M29 · Which tempting simplification gives the wrong number?

Put two independent mixed qubits in the same basis. Identify the singlet weight and compare the information cost to the symmetric solution.

Builds on M20, M23, M28 · Watrous §5.3.3 · [Examples](../science/examples.md#a-mixed-qubit-that-needs-correlations)

### M30 · What resource does knowledge of a state replace?

Explain the exact preparation protocol, the optimal vanishing-error rate and both distillation directions using the same example. Separate block limits from growing dimension and isolate the open two-way question.

Builds on M17, M19, M28, M29 · Watrous §6.2.2, 7.1.1 · [Examples](../science/examples.md#two-limits-with-different-meanings)
