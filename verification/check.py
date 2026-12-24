"""Finite checks of the occupation law, the coding example and its resource."""

from collections import Counter
from itertools import combinations_with_replacement
from math import comb, log2, sqrt

import numpy as np


def close(actual, expected):
    np.testing.assert_allclose(actual, expected, rtol=0, atol=1e-12)


def dim(d, r):
    return comb(d + r - 1, r)


def occupations(d, r):
    for word in combinations_with_replacement(range(d), r):
        yield tuple(word.count(i) for i in range(d))


def check_counts():
    cases = 0
    for d in range(2, 9):
        for r in range(1, 7):
            states = list(occupations(d, r))
            for k in range(1, d):
                # Count particles in a chosen k-dimensional subspace.
                hist = Counter(sum(n[:k]) for n in states)
                counts = [dim(k, j) * dim(d - k, r - j) for j in range(r + 1)]
                if ([hist[j] for j in range(r + 1)] != counts
                        or sum(counts) != dim(d, r)
                        or d * sum(j * hist[j] for j in hist) != k * r * dim(d, r)):
                    raise AssertionError((d, r, k))
                cases += 1
    print(f"Occupation histograms passed for {cases} triples (d, r, k)")


def qubit_rotations():
    # The image of Z has six choices. A quarter turn about it has four.
    eye = np.eye(2)
    x = np.array([[0, 1], [1, 0]])
    z = np.diag([1, -1])
    h = np.array([[1, 1], [1, -1]]) / sqrt(2)
    s = np.diag([1, 1j])
    return [u @ v for u in (eye, x, h, z @ h, s @ h, s.conj() @ h)
            for v in (eye, s, z, s.conj())]


ROTATIONS = qubit_rotations()
TRIPLET = np.array([[1, 0, 0, 0], [0, 1/sqrt(2), 1/sqrt(2), 0], [0, 0, 0, 1]]).T


def twirl(pair):
    out = np.zeros((4, 4), complex)
    for u in ROTATIONS:
        w = np.kron(u, u)
        out += w @ pair @ w.conj().T
    return out / len(ROTATIONS)


def entropy(state):
    return -sum(p * log2(p) for p in np.linalg.eigvalsh(state) if p > 1e-14)


def check_rate():
    tilt = np.diag([2, 1])
    moments = np.linalg.eigvalsh(twirl(np.kron(tilt, tilt)))
    close(moments, [2, 7/3, 7/3, 7/3])
    marginal = np.diag([5/7, 2/7])
    pair = TRIPLET @ np.diag([4/7, 2/7, 1/7]) @ TRIPLET.T
    close(np.trace(pair.reshape(2, 2, 2, 2), axis1=1, axis2=3), marginal)
    dual = 2 * marginal[0, 0] - log2(moments[-1])
    achieved = entropy(twirl(pair)) - entropy(pair)
    close(achieved, dual)
    # The product has the same marginal but also occupies the singlet.
    product = np.kron(marginal, marginal)
    independent = entropy(twirl(product)) - entropy(product)
    if independent - achieved < 0.05:
        raise AssertionError("The product comparison lost its strict gap")
    print(f"Qubit rate {achieved:.12f} bits, dual {dual:.12f} bits")
    print(f"Product extension Holevo information {independent:.12f} bits")


def check_steering():
    # Start with a maximally entangled qutrit and the two-qubit triplet.
    # Bob receives just the first qubit. Trace away the second before encoding.
    ket = TRIPLET.T.reshape(3, 2, 2) / sqrt(3)
    ab = np.einsum('ibk,jck->ibjc', ket, ket.conj())
    v = np.array([[1, -2+1j], [2+1j, 1]]) / sqrt(6)
    close(v.conj().T @ v, np.eye(2))
    for p, weights in [(1, [1, 0, 0]), (5/7, [4/7, 2/7, 1/7])]:
        target = v @ np.diag([p, 1-p]) @ v.conj().T
        total = np.zeros((3, 3), complex)
        for u in ROTATIONS:
            w = np.kron(u @ v, u @ v)
            t = TRIPLET.T @ w @ TRIPLET
            effect = (3 / len(ROTATIONS)) * (t @ np.diag(weights) @ t.conj().T).T
            total += effect
            close(effect, effect.conj().T)
            if np.linalg.eigvalsh(effect)[0] < -1e-12:
                raise AssertionError("A steering effect failed positivity")
            bob = np.einsum('ji,ibjc->bc', effect, ab)
            close(u.conj().T @ bob @ u, target / len(ROTATIONS))
        close(total, np.eye(3))
    print("All 24 steering outcomes passed for both complex-basis targets")


def split(d, r):
    """Isometry from r symmetric particles to r-1 symmetric particles and one."""
    basis = {n: i for i, n in enumerate(occupations(d, r-1))}
    matrix = np.zeros((len(basis), d, dim(d, r)))
    for j, n in enumerate(occupations(d, r)):
        for b, count in enumerate(n):
            if count:
                m = list(n)
                m[b] -= 1
                matrix[basis[tuple(m)], b, j] = sqrt(count / r)
    return matrix


def check_reverse():
    for d in range(2, 5):
        for r in range(1, 5):
            size = dim(d, r)
            # Purify the symmetric state and retain one particle.
            psi = split(d, r).reshape(dim(d, r-1), d * size) / sqrt(size)
            rho = psi.T @ psi  # B then A, real in the occupation basis
            close(np.trace(rho.reshape(d, size, d, size), axis1=0, axis2=2),
                  np.eye(size) / size)
            # Construct the separable comparison by partial transpose of
            # the maximally mixed (r+1)-particle symmetric state.
            w = split(d, r+1).reshape(d * size, dim(d, r+1))
            mixed = w @ w.T / dim(d, r+1)
            sigma = mixed.reshape(size, d, size, d).transpose(3, 0, 1, 2)
            sigma = sigma.reshape(d * size, d * size)
            close(np.trace(sigma), 1)
            if np.linalg.eigvalsh(sigma)[0] < -1e-12:
                raise AssertionError("Invalid comparison state")
            close(sigma @ rho, rho / size)
            close(log2(size) - entropy(rho), log2((r+d-1)/r))
    print("Reverse coherent information and comparison state passed for 12 pairs")


if __name__ == "__main__":
    check_counts()
    check_rate()
    check_steering()
    check_reverse()
