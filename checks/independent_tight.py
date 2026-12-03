#!/usr/bin/env python3
"""Independent check of Theorem A of Paper B -- own implementation, q = 13.

Model: V = E (+) E, E = F_q[t]/(t^3-c), Q(X,Y) = Tr(XY).
M_A = { <(X,Y)> : X,Y != 0, Tr(XY) = 0, chi_E(Y/X) * eps(<XY>) in A },
eps(<t>) = phi_E(1 + iota t^((q^2-1)/2)), iota^2 = -1,
A = {i^j, i^(j+1)} adjacent fourth roots of unity.

Verifies |R^perp cap M_A| = x(q+1) + q^2 [R in M_A], x = (q^2-1)/2,
at every point R of Q.  Field arithmetic, characters, projective enumeration
and the count are written from scratch (nothing from the support archive).
"""
import sys
import numpy as np


def build_E(q):
    c = next(x for x in range(2, q) if pow(x, (q - 1) // 3, q) != 1)
    n = q ** 3
    i = np.arange(n)
    a = i % q
    b = (i // q) % q
    d = (i // (q * q)) % q
    AI, BI, DI = a[:, None], b[:, None], d[:, None]
    AJ, BJ, DJ = a[None, :], b[None, :], d[None, :]
    MUL = (((AI * AJ + c * (BI * DJ + DI * BJ)) % q)
           + q * ((AI * BJ + BI * AJ + c * DI * DJ) % q)
           + q * q * ((AI * DJ + DI * AJ + BI * BJ) % q)).astype(np.int32)

    def power(idx, e):
        r = np.zeros(idx.shape, dtype=np.int32)          # index of 1
        r[...] = 1
        x = idx.astype(np.int32).copy()
        while e:
            if e & 1:
                r = MUL[r, x]
            x = MUL[x, x]
            e >>= 1
        return r

    z = np.arange(n, dtype=np.int32)
    zq = power(z, q)
    zq2 = power(z, q * q)
    TRACE = ((z + zq + zq2) % q).astype(np.int64)        # a-coefficient
    NORM = MUL[MUL[z, zq], zq2] % q                       # a-coefficient
    return dict(q=q, c=c, n=n, MUL=MUL, TRACE=TRACE, NORM=NORM.astype(np.int64))


def quartic_log(q):
    """log_g(x) mod 4 on F_q (0 for x=0)."""
    for g in range(2, q):
        if len({pow(g, k, q) for k in range(q - 1)}) == q - 1:
            break
    lg = np.zeros(q, dtype=np.int64)
    x = 1
    for k in range(q - 1):
        lg[x] = k % 4
        x = x * g % q
    return lg


def main(q=13):
    F = build_E(q)
    MUL, TRACE, NORM, n = F['MUL'], F['TRACE'], F['NORM'], F['n']
    lg = quartic_log(q)
    e = (q * q - 1) // 2
    iota = next(x for x in range(2, q) if (x * x) % q == q - 1)

    # t^e, then 1 + iota*t^e, then eps = (-1)^lg(N(1+iota t^e))
    z = np.arange(n, dtype=np.int32)
    te = np.zeros(n, dtype=np.int32); te[...] = 1
    base = z.copy(); ee = e
    while ee:
        if ee & 1:
            te = MUL[te, base]
        base = MUL[base, base]
        ee >>= 1
    ta = (te % q).astype(np.int64)
    tb = ((te // q) % q).astype(np.int64)
    td = ((te // (q * q)) % q).astype(np.int64)
    add = ((1 + iota * ta) % q) + q * ((iota * tb) % q) \
        + q * q * ((iota * td) % q)
    Nsum = NORM[add.astype(np.int64)]
    eps = np.where(lg[Nsum] % 2 == 0, 1, -1).astype(np.int8)
    print(f"q={q}: c={F['c']}, iota={iota}, eps splits "
          f"{int((eps[1:]==1).sum())}/{int((eps[1:]==-1).sum())}")

    # ---- projective points of PG(E^2) = PG(5,q)
    tot = q ** 6
    vec = np.arange(tot, dtype=np.int64)
    coord = [(vec // (q ** k)) % q for k in range(6)]
    first = np.full(tot, 6, dtype=np.int8)
    for k in range(5, -1, -1):
        first = np.where(coord[k] != 0, k, first)
    ok = first < 6
    inv = np.zeros(q, dtype=np.int64)
    for zz in range(1, q):
        inv[zz] = pow(int(zz), q - 2, q)
    fpos = np.clip(first, 0, 5)
    fval = np.ones(tot, dtype=np.int64)
    for k in range(6):
        fval = np.where(first == k, coord[k], fval)
    scale = inv[np.clip(fval, 0, q - 1)]
    norm = np.zeros(tot, dtype=np.int64)
    for k in range(6):
        norm += ((coord[k] * scale) % q) * (q ** k)
    pts = np.unique(norm[ok])
    print(f"   projective points of PG(5,{q}): {len(pts)}")

    X = pts % (q ** 3)
    Y = pts // (q ** 3)
    sing = TRACE[MUL[X, Y]] == 0
    print(f"   points on Q: {int(sing.sum())}")

    # fourth-root-of-unity exponent of chi_E(Y/X) = chi(N(Y))/chi(N(X))
    ex = (lg[NORM[Y]] - lg[NORM[X]]) % 4
    bad = (eps[X % n].astype(int) * 0)          # eps is a function of the point <XY>
    XY = MUL[X, Y]
    epsv = eps[XY].astype(np.int64)
    ex2 = np.where(epsv == 1, ex, (ex + 2) % 4)

    x_par = (q * q - 1) // 2
    total_ok = True
    for j in range(4):
        A = {j % 4, (j + 1) % 4}
        mask = sing & (X != 0) & (Y != 0) & np.isin(ex2, list(A))
        size = int(mask.sum())
        want = x_par * (q * q + q + 1)
        mi = np.nonzero(mask)[0]
        XM, YM = X[mi], Y[mi]
        fails = 0
        for r in np.nonzero(sing)[0]:
            Xr, Yr = X[r], Y[r]
            cnt = int(np.count_nonzero(
                (TRACE[MUL[XM, np.full_like(XM, Yr)]] +
                 TRACE[MUL[np.full_like(YM, Xr), YM]]) % q == 0))
            target = x_par * (q + 1) + (q * q if mask[r] else 0)
            if cnt != target:
                fails += 1
                if fails <= 3:
                    print(f"   FAIL A={A} R={r} count={cnt} target={target}")
        print(f"   A={{i^{j},i^{(j+1)%4}}}: |M|={size} (want {want})  "
              f"tightness failures: {fails}")
        total_ok &= (fails == 0) and (size == want)
    print("RESULT:", "PASS" if total_ok else "FAIL")


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 13)
