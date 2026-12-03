#!/usr/bin/env python3
"""Lemma 3.6 in C: H(lambda) = J(chi, chi) * sum_{u^2 = lambda} phi(1 - u), for every lambda.

H(lambda) = sum_{x in F_q} chi(x(x-1)(x-lambda)) with the quartic character chi,
J the Jacobi sum sum_{t != 0,1} chi(t) chi(1-t), phi the quadratic character.

Everything is exact: chi takes values in {1, i, -1, -i} and the sums are Gaussian integers
(pairs of Python ints), so a "deviation" is an exact inequality, not a tolerance.

Fields: F_q for q = 5, 13, 17, 37 (prime) and q = 25, 49 (quadratic extensions of F_5, F_7), with
F_25 = F_5[t]/(t^2 + t + 1). The quartic character is defined by chi(g) = i for g the least
generator of F_q*. Runs on the standard library only.  Usage: python3 checks/lemma36_check.py

This file is the instrument behind row N6 of VERIFICATION.md, rewritten for publication: the
scratch script of the 2026-12-03 run was not kept, so it was reconstructed and re-run, and its
output is identical to the recorded log, deviations and Jacobi sums. The identity itself is exact
(Gaussian-integer arithmetic), so the reconstruction cannot hide a failing case.
"""
import sys

I = (0, 1)
ONE = (1, 0)
ZERO = (0, 0)


def cmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def cadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


# ---- fields -----------------------------------------------------------------

class PrimeField:
    def __init__(self, p):
        self.p = p
        self.q = p

    def add(self, a, b):
        return (a + b) % self.p

    def sub(self, a, b):
        return (a - b) % self.p

    def mul(self, a, b):
        return (a * b) % self.p

    def elems(self):
        return list(range(self.p))

    def zero(self):
        return 0


class QuadField:
    """F_{p^2} = F_p[t]/(t^2 + a t + b), elements u + v t as pairs."""

    def __init__(self, p, a, b):
        self.p = p
        self.q = p * p
        self.a = a % p
        self.b = b % p

    def add(self, x, y):
        return ((x[0] + y[0]) % self.p, (x[1] + y[1]) % self.p)

    def sub(self, x, y):
        return ((x[0] - y[0]) % self.p, (x[1] - y[1]) % self.p)

    def mul(self, x, y):
        u, v = x
        s, t = y
        # (u + v T)(s + t T) = us + (ut + vs) T + vt T^2, T^2 = -a T - b
        return ((u * s - v * t * self.b) % self.p,
                (u * t + v * s - v * t * self.a) % self.p)

    def elems(self):
        return [(u, v) for u in range(self.p) for v in range(self.p)]

    def zero(self):
        return (0, 0)


def is_irreducible(p, a, b):
    """t^2 + a t + b has no root in F_p."""
    return all((x * x + a * x + b) % p != 0 for x in range(p))


def make_field(q):
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53):
        if p * p == q:
            # F_25 is F_5[t]/(t^2 + t + 1), the field of the recorded run; otherwise the first
            # irreducible quadratic in lexicographic order.
            for a, b in [(1, 1)] + [(a, b) for a in range(p) for b in range(p)]:
                if is_irreducible(p, a, b):
                    return QuadField(p, a, b)
            raise SystemExit(f"no irreducible quadratic over F_{p}")
    return PrimeField(q)


def factor(n):
    fs, d = [], 2
    while d * d <= n:
        if n % d == 0:
            fs.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        fs.append(n)
    return fs


def generator(F):
    """Least generator of the multiplicative group of F (as a field element)."""
    q1 = F.q - 1
    fs = factor(q1)
    for g in F.elems():
        if g == F.zero():
            continue
        if all(pow_f(F, g, q1 // r) != ONE_ELEM(F) for r in fs):
            return g
    raise SystemExit("no generator")


def ONE_ELEM(F):
    return 1 if isinstance(F, PrimeField) else (1, 0)


def pow_f(F, g, n):
    r = ONE_ELEM(F)
    b = g
    while n:
        if n & 1:
            r = F.mul(r, b)
        b = F.mul(b, b)
        n >>= 1
    return r


def classify(F, log, x):
    """chi(x) and phi(x) from the discrete log; 0 at 0."""
    if x == F.zero():
        return ZERO, 0
    e = log[x]
    chi = [ONE, I, (-1, 0), (0, -1)][e % 4]
    phi = 1 if e % 2 == 0 else -1
    return chi, phi


def check(q):
    F = make_field(q)
    g = generator(F)
    # discrete logs to base g
    log, e = {}, 0
    cur = ONE_ELEM(F)
    while cur not in log:
        log[cur] = e
        cur = F.mul(cur, g)
        e += 1
    assert len(log) == q - 1

    chi = {x: classify(F, log, x)[0] for x in F.elems()}
    phi = {x: classify(F, log, x)[1] for x in F.elems()}

    # Jacobi sum J(chi, chi) = sum_{t != 0,1} chi(t) chi(1-t)
    J = ZERO
    for t in F.elems():
        if t == F.zero() or t == ONE_ELEM(F):
            continue
        J = cadd(J, cmul(chi[t], chi[F.sub(ONE_ELEM(F), t)]))

    bad = 0
    for lam in F.elems():
        # H(lambda)
        H = ZERO
        for x in F.elems():
            v = F.mul(F.mul(x, F.sub(x, ONE_ELEM(F))), F.sub(x, lam))
            H = cadd(H, chi[v])
        # sum over the square roots u of lambda
        S = 0
        for u in F.elems():
            if F.mul(u, u) == lam:
                S += phi[F.sub(ONE_ELEM(F), u)]
        if H != cmul(J, (S, 0)):
            bad += 1
    print(f"q={q}: J(chi,chi)={J[0]:.4f}{J[1]:+.4f}j, "
          f"lambda in F_q with a deviation: {bad}/{len(F.elems())}")
    return bad


def main():
    total = 0
    for q in (5, 13, 17, 37, 25, 49):
        total += check(q)
    if total:
        print(f"RESULT: FAIL ({total} deviations)")
        return 1
    print("RESULT: PASS (0 deviations at every lambda in every field)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
