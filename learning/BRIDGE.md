# From the symmetric subspace to a message Bob can use

[30 milestones](MILESTONES.md) · [Scientific account](../science/README.md) · [Project](../README.md)

The starting text is John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/). The links below use the author's **2018 pre-publication draft**. Printed pages and PDF page numbers differ. Start with two qubits and a single three-level register.

## 1. See the receiver that is never sent

Read [§2.1.3, reductions and purifications](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf#page=75) and [§7.1.1, symmetric vectors](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf#page=399). Corollary 7.3 counts those vectors. The book's number of tensor factors becomes $`r`$, and the dimension of its single space becomes $`d`$. Here $`L`$ counts separate targets.

For two qubits the symmetric vectors are

```math
|00\rangle,\quad
|s\rangle=\frac{|01\rangle+|10\rangle}{\sqrt2},
\quad |11\rangle .
```

Entangle Alice's three basis labels with these vectors at equal amplitudes. Then discard the second qubit. Alice and Bob now have the resource used in the [exact protocol](../science/resource.md). Imagining the discarded qubit again is legitimate when proving a limit because it reproduces their actual joint state. Bob never has to retrieve it.

Section 7.1.2 also explains the language of permutation-invariant operators. The projector onto the antisymmetric singlet is invariant under swapping its two qubits, even though its range contains no symmetric vector. This is why a converse that only counts the three displayed vectors would leave a gap.

## 2. Turn a measurement outcome into a rotation

Read [§2.3, measurements](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf#page=108). Label Alice's basis in the same order as the three vectors above. When she applies an effect $`E`$, the matrix element with row $`i`$ and column $`j`$ on the two-qubit extension is $`\langle j|E|i\rangle/3`$. The probability is its trace. For example, projecting Alice onto $`(|0\rangle+i|1\rangle)/\sqrt2`$ prepares the normalized vector $`(|00\rangle-i|s\rangle)/\sqrt2`$ on that extension. The change of sign is the transpose at work.

Read [§7.2.1, Haar measure](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf#page=416). Vary a rotation applied to both qubits. The mean of a rotated symmetric density matrix is the identity on its three-dimensional space divided by three. The [finite list argument](../science/resource.md#exact-preparation-of-one-target) turns that identity into a complete measurement. Alice can tell Bob which rotation to undo by sending a label.

## 3. Use the freedom in a mixed target

Read [§§5.1–5.3, entropy and coding](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf#page=258). In the displayed basis, choose probabilities $`4/7,2/7,1/7`$. Bob sees a zero with probability

```math
\frac47+\frac12\frac27=\frac57.
```

The symmetric pair stores uncertainty about **which occupation** occurred, even at fixed eigenbasis. Uniform rotation raises its entropy to $`\log_2 3`$ bits. Subtracting its initial entropy leaves about 0.206179 bits. A pure target would leave no initial uncertainty. The [worked comparison](../science/examples.md) also explains why putting two independent qubits in the same basis is more expensive.

Two arguments are needed beyond this entropy calculation. The [positive test](../science/converse.md) compares every symmetry sector, while the [fixed correction list](../science/coding.md) converts an entropy difference into a protocol valid for all input words. The finite net and matrix concentration estimate account for that uniformity.

## 4. Reverse the message

Read [§§6.1–6.2, local operations and distillation](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf#page=318). Imagine sending Alice's message to both qubits. Each can be corrected to the specified pure target. They could never both form perfect Bell pairs with the same qubit at Alice.

With the message reversed, the two receivers would each have to tell Alice what to do. A single operation on Alice's register need no longer serve both transcripts. The [reverse-rate proof](../science/resource.md#what-reverse-communication-recovers) gives $`\log_2(3/2)`$ ebits per copy for this example. Keep that quantity separate from the classical bits paid per target.

Proceed to the [milestone map](MILESTONES.md) or run the [matrix checks](../verification/README.md).
