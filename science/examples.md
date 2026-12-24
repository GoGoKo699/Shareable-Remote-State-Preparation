# Computing the cost

[Model](model.md) · [Proof of optimality](converse.md) · [Finite checks](../verification/README.md)

## Pure states and flat spectra

For a pure target all $`r`$ particles must occupy one mode. The maximizing distribution is a point mass, so the rate is $`\log_2 D`$. The qubit case gives $`\log_2(r+1)`$. This protocol uses a classical specification. A single unknown physical copy does not supply it.

More generally let the target be the maximally mixed state on an arbitrary $`k`$-dimensional subspace. Every occupation using a mode outside that subspace has probability zero. The uniform distribution on the remaining occupations has mean $`r/k`$ on each active mode and maximizes entropy. Thus

```math
R_r=\log_2\frac{\binom{d+r-1}{r}}
                       {\binom{k+r-1}{r}} .
```

For $`k=d`$ no message is needed. For $`r=1`$ the occupations are single letters and the general formula gives $`\log_2 d-H(\lambda)`$, the entropy increase from a fixed spectrum to its uniform basis average.

In the maximally mixed symmetric state the number $`j`$ of slots in a chosen rank-$`k`$ subspace has distribution, for $`1\le k\lt d`$,

```math
p_j=\frac{\binom{k+j-1}{j}
\binom{d-k+r-j-1}{r-j}}{\binom{d+r-1}{r}}.
```

The two factors count occupations inside and outside the subspace. The [enumeration check](../verification/check.py) compares every entry with direct counting. The rate is $`-\log_2 p_r`$, the information cost of the event that all slots lie inside.

## A mixed qubit that needs correlations

Take $`r=d=2`$ with eigenvalues $`(5/7,2/7)`$. The symmetric basis consists of $`|00\rangle`$, $`(|01\rangle+|10\rangle)/\sqrt 2`$ and $`|11\rangle`$. Give them weights $`(4,2,1)/7`$. The mean count of zeroes is $`10/7`$, so both one-qubit marginals have the specified spectrum. These weights are proportional to two raised to that count. The dual vector $`a=(1,0)`$ makes them entropy maximizing.

```math
\begin{aligned}
R_2&=\log_2 3-H(4/7,2/7,1/7)\\
&=10/7-\log_2(7/3)\\
&\simeq 0.206179\ \text{bits}.
\end{aligned}
```

The twirl of the tensor square of $`\mathrm{diag}(2,1)`$ has eigenvalue $`7/3`$ on the symmetric space. On the singlet its eigenvalue is the determinant, $`2`$. This independently explains the denominator in the [test bound](converse.md#which-symmetry-sector-is-largest).

Suppose instead that the two outputs were required to be independent copies. The joint product would put weight $`w=10/49`$ on the singlet. Its orbit average has eigenvalues $`w`$ and three copies of $`(1-w)/3`$. Its Holevo information in bits, with $`h_2`$ denoting binary entropy, is

```math
h_2(w)+(1-w)\log_2 3-2h_2(2/7)
\simeq 0.265276.
```

This is a lower bound for preparing the prescribed joint products, by data processing of classical information through a forward message. In detail, the pre-message receiver state is independent of the word. A classical message increases mutual information by at most its entropy. Exact independent Haar inputs give the sum of the single-site Holevo informations. Vanishing global trace error changes either entropy per site by a vanishing amount by entropy continuity at fixed local dimension. The stricter prescription therefore costs more than the physical marginal task.

## Two limits with different meanings

For fixed $`r`$ and growing $`d`$, the pure-state rate is $`r\log_2 d-\log_2(r!)+O_r(1/d)`$. This expansion is taken after the long-block limit. Separately, the [one-input protocol](resource.md#exact-preparation-of-one-target) proves exact logarithmic communication at fixed $`r`$ without any block limit.

For a particularly sharp single-input comparison, set $`r=\lfloor d/\log_2 d\rfloor`$ as $`d`$ grows. The elementary estimate $`D\le [e(d+r-1)/r]^r`$ gives exact communication of order at most $`d\log\log d/\log d=o(d)`$. For each such resource, [two-way distillation](resource.md#what-reverse-communication-recovers) yields only $`\log_2(1+(d-1)/r)=O(\log\log d)`$ ebits per resource copy in its own many-copy limit. Forward distillation stays zero. The shared state still has large local dimension. This comparison gives no general equivalence between preparation and two-way distillability.
