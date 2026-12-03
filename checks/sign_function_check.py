#!/usr/bin/env python3
"""Independent check of the sign function of Paper B (Definition 2.1 / the proposition
that identifies it with the kappa-cocycle) at a given q.

Two descriptions of the sign on PG(T_0), T_0 = ker Tr in E = F_{q^3}:

    eps(<t>) = phi_E(1 + iota * t^((q^2-1)/2))                (Definition 2.1)
    kappa(P,R) = phi(2 N(y) Tr(y)),  y in E*,  y^2 in F_q^* Z W   (geometric)

The check is that eps(P) eps(R) = kappa(P,R) for every pair of distinct points
P = <Z>, R = <W> of PG(T_0) -- pointwise, not merely up to a global sign -- that
kappa is independent of the admissible y, and that kappa is a cocycle.

usage: python3 sign_function_check.py 25
"""
import sys

import numpy as np

import independent_q25 as M


def main(q):
    p, f = (q, 1) if all(q % d for d in range(2, q)) else (int(round(q ** 0.5)), 2)
    F = M.Field(p, f)
    E = M.Ext(F)
    print(f"q={q}: c={E.c}, iota={F.IOTA}")

    allz = np.arange(q ** 3, dtype=np.int64)
    NORM = E.power(allz, 1 + q + q * q)
    POW = E.power(allz, (q * q - 1) // 2)

    # ---- points of PG(T_0): T_0 = { b t + d t^2 }, normalised
    T0 = []
    seen = set()
    for bb in range(q):
        for dd in range(q):
            if bb == 0 and dd == 0:
                continue
            if bb != 0:
                iv = int(F.INV[bb])
                key = E.enc(np.array([0]), np.array([1]),
                            np.array([F.MUL[dd, iv]]))[0]
            else:
                key = E.enc(np.array([0]), np.array([0]), np.array([1]))[0]
            if key not in seen:
                seen.add(key)
                T0.append(int(key))
    T0 = np.array(T0)
    print(f"   |PG(T_0)| = {T0.size}  (want q+1 = {q+1})")
    assert T0.size == q + 1

    # ---- eps by Definition 2.1
    rho = POW[T0]
    ra, rb, rd = E.dec(rho)
    zz = E.enc(F.ADD[F.MUL[ra, F.IOTA], 1], F.MUL[rb, F.IOTA], F.MUL[rd, F.IOTA])
    eps = np.where(F.LG4[NORM[zz]] % 2 == 0, 1, -1).astype(int)
    print(f"   eps fibres: +1 x {int((eps==1).sum())}, -1 x {int((eps==-1).sum())}")

    # ---- square table of E (q^3 = 15 625 entries at q = 25)
    sq = E.mul(allz, allz)
    root = {}
    for x in range(1, q ** 3):
        root.setdefault(int(sq[x]), []).append(x)
    # scalar multiplication table c * z (c in F_q^*, z in E)
    SCAL = np.zeros((q, q ** 3), dtype=np.int64)
    for c in range(1, q):
        za, zb, zd = E.dec(allz)
        SCAL[c] = E.enc(F.MUL[za, c], F.MUL[zb, c], F.MUL[zd, c])

    def is_square(z):
        if z == 0:
            return True
        return int(E.power(np.array([z]), (q ** 3 - 1) // 2)[0]) == 1

    def phi(a):
        """quadratic character of an F_q element given by its index."""
        a = int(a)
        if a == 0:
            return 0
        return 1 if int(F.LOG[a]) % 2 == 0 else -1

    def tr(y):
        """Tr(a + bt + dt^2) = 3a, with 3 * a computed in F_q."""
        return int(F.MUL[3, int(y) % q])

    def fq2(a, b):
        return int(F.MUL[a, b])

    ZWcache = {}

    def zw(p_, r_):
        key = (p_, r_)
        if key not in ZWcache:
            ZWcache[key] = int(E.mul(np.array([int(T0[p_])]),
                                     np.array([int(T0[r_])]))[0])
        return ZWcache[key]

    def kappa(P, R):
        """all values of phi(2 N(y) Tr(y)) over admissible y, for P = <Z>, R = <W>."""
        ZW = zw(P, R)
        vals = set()
        for c in range(1, q):
            delta = int(SCAL[c][ZW])
            for y in root.get(delta, []):
                vals.add(phi(fq2(2, fq2(int(NORM[y]), tr(y)))))
        return vals

    n = T0.size
    bad_pair = []
    ambiguous = []
    for i in range(n):
        for k in range(n):
            if i == k:
                continue
            v = kappa(i, k)
            if len(v) != 1:
                ambiguous.append((i, k, sorted(v)))
                continue
            kv = v.pop()
            if eps[i] * eps[k] != kv:
                bad_pair.append((i, k, int(eps[i]), int(eps[k]), kv))
    print(f"   pairs checked: {n*(n-1)}   eps(P)eps(R) != kappa: {len(bad_pair)}   "
          f"ambiguous kappa: {len(ambiguous)}")
    if bad_pair[:3]:
        print("   first:", bad_pair[:3])
    if ambiguous[:3]:
        print("   first ambiguous:", ambiguous[:3])

    # ---- cocycle identity on triples
    kap = {}
    for i in range(n):
        for k in range(n):
            if i != k:
                v = kappa(i, k)
                kap[(i, k)] = v.pop() if len(v) == 1 else None
    bad_tri = 0
    for i in range(n):
        for j in range(i + 1, n):
            for l in range(j + 1, n):
                vals = [kap[(i, j)], kap[(j, l)], kap[(l, i)]]
                if None in vals or vals[0] * vals[1] * vals[2] != 1:
                    bad_tri += 1
    print(f"   cocycle failures on triples: {bad_tri}  (of {n*(n-1)*(n-2)//6})")

    ok = not bad_pair and not ambiguous and bad_tri == 0
    print("RESULT:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(int(sys.argv[1]) if len(sys.argv) > 1 else 25))
