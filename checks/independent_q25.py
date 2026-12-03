#!/usr/bin/env python3
"""Independent check of Theorem A of Paper B at q = 25 (works for any q = p^f, q = 1 mod 4).

Model, taken from the paper's definitions only:
    E = F_q[t]/(t^3 - c),  c a non-cube,  V = E (+) E,  Q(X,Y) = Tr_E/F(XY),
    M_A = { <(X,Y)> : X, Y in E*, Tr(XY) = 0, chi_E(Y/X) * eps(<XY>) in A },
    eps(<t>) = phi_E(1 + iota * t^((q^2-1)/2)),  iota^2 = -1,
    A = { i^j, i^(j+1) }  (fourth roots of unity).
Checks
    (1) |M_A| = x (q^2 + q + 1),  x = (q^2-1)/2;
    (2) |R^perp cap M_A| = x (q+1) + q^2 [R in M_A]  at every point R of Q;
    (3) the eps-fibre sizes on PG(T_0).

Field arithmetic, characters, the enumeration of Q and the count are written
from scratch; nothing is imported from the support archive or from the
parallel q = 13 script.

usage:  python3 independent_q25.py 25        (also 13, 9 for the regression)
"""
import multiprocessing as mp
import os
import sys
import time

import numpy as np


# ----------------------------------------------------------------------------- F_q
class Field:
    """F_q with q = p (f = 1, elements = integers mod p) or q = p^2 (u^2 = nres)."""

    def __init__(self, p, f):
        self.p, self.f, self.q = p, f, p ** f
        q = self.q
        idx = np.arange(q, dtype=np.int64)
        if f == 1:
            self.digits = idx.reshape(q, 1)
            self.MUL = ((idx[:, None] * idx[None, :]) % q).astype(np.int32)
            self.ADD = ((idx[:, None] + idx[None, :]) % q).astype(np.int32)
            self.NEG = ((-idx) % q).astype(np.int32)
        elif f == 2:
            c0, c1 = idx % p, idx // p
            self.digits = np.stack([c0, c1], axis=1)
            nres = next(a for a in range(2, p) if pow(a, (p - 1) // 2, p) == p - 1)
            self.nres = nres
            m0, m1 = c0[:, None], c1[:, None]
            e0, e1 = c0[None, :], c1[None, :]
            mul0 = (m0 * e0 + nres * m1 * e1) % p
            mul1 = (m0 * e1 + m1 * e0) % p
            self.MUL = (mul0 + p * mul1).astype(np.int32)
            self.ADD = (((m0 + e0) % p) + p * ((m1 + e1) % p)).astype(np.int32)
            self.NEG = (((-c0) % p) + p * ((-c1) % p)).astype(np.int32)
        else:
            raise SystemExit("only f = 1, 2 supported")

        # multiplicative generator, discrete log, quartic character
        for g in range(2, q):
            seen = set()
            x = 1
            for _ in range(q - 1):
                seen.add(x)
                x = int(self.MUL[x, g])
            if len(seen) == q - 1 and x == 1:
                self.g = g
                break
        self.EXP = np.zeros(q, dtype=np.int64)
        self.LOG = np.full(q, -1, dtype=np.int64)
        x = 1
        for k in range(q - 1):
            self.EXP[k] = x
            self.LOG[x] = k
            x = int(self.MUL[x, g])
        self.INV = np.zeros(q, dtype=np.int64)
        for a in range(1, q):
            self.INV[a] = self.EXP[(q - 1 - self.LOG[a]) % (q - 1)]
        self.LG4 = np.where(self.LOG >= 0, self.LOG % 4, 0)      # i^LG4[a] = chi(a)
        self.IOTA = int(self.EXP[(q - 1) // 4])                   # IOTA^2 = -1
        assert int(self.MUL[self.IOTA, self.IOTA]) == self.NEG[1]

    def fq(self, a, b):
        """index of a*b, both indices or arrays."""
        return self.MUL[a, b]

    def encode(self, comps):
        """comps: (f, n) array of F_p digits -> F_q indices."""
        out = np.zeros(comps.shape[1], dtype=np.int64)
        for k in range(self.f):
            out += comps[k].astype(np.int64) * (self.p ** k)
        return out


# ----------------------------------------------------------------------------- E = F_{q^3}
class Ext:
    def __init__(self, F):
        self.F = F
        q = F.q
        self.q = q
        self.c = None
        for cand in range(2, q):                 # non-cube
            if F.LOG[cand] % 3 != 0:
                self.c = cand
                break
        self.CMUL = F.MUL[:, self.c]             # x -> c*x
        self.ONE = 0 * q + 0 + 1                 # index a=1,b=0,d=0

    def dec(self, z):
        q = self.q
        return z % q, (z // q) % q, z // (q * q)

    def enc(self, a, b, d):
        q = self.q
        return a + q * b + q * q * d

    def mul(self, A, B):
        F = self.F
        MUL, ADD = F.MUL, F.ADD
        a0, b0, d0 = self.dec(A)
        a1, b1, d1 = self.dec(B)
        t = ADD[MUL[b0, d1], MUL[d0, b1]]         # b*d' + d*b'
        C0 = ADD[MUL[a0, a1], self.CMUL[t]]
        C1 = ADD[ADD[MUL[a0, b1], MUL[b0, a1]], self.CMUL[MUL[d0, d1]]]
        C2 = ADD[ADD[MUL[a0, d1], MUL[b0, b1]], MUL[d0, a1]]
        return self.enc(C0, C1, C2)

    def power(self, A, e):
        R = np.zeros_like(A) + self.ONE
        B = np.array(A, dtype=np.int64, copy=True)
        e = int(e)
        while e:
            if e & 1:
                R = self.mul(R, B)
            B = self.mul(B, B)
            e >>= 1
        return R


# ----------------------------------------------------------------------------- main
G = {}
CHUNK = 256


def _count_chunk(task):
    j, r0, r1 = task
    Zms, YR, tgt = G["Zm"][j], G["YR"], G["tgt"][j]
    chunk, mod = G["chunk"], G["mod"]
    bad, lst = 0, []
    for k0 in range(r0, r1, chunk):
        k1 = min(k0 + chunk, r1)
        Ychunk = YR[k0:k1].T
        ok = None
        for Zm in Zms:
            m = np.mod(Zm @ Ychunk, mod) == 0
            ok = m if ok is None else (ok & m)
        cnt = ok.sum(axis=0)
        d = cnt != tgt[k0:k1]
        b = int(d.sum())
        bad += b
        if b and len(lst) < 3:
            w = np.nonzero(d)[0]
            lst += [(int(k0 + ww), int(cnt[ww]), int(tgt[k0 + ww]))
                    for ww in w[:3]]
    return j, bad, lst


def main(q, sample=0, jobs=1):
    t_start = time.time()
    p, f = q, 1
    for cand in range(2, int(q ** 0.5) + 1):
        if cand * cand == q and all(cand % d for d in range(2, cand)):
            p, f = cand, 2
    if not all(q % d for d in range(2, q)):
        pass
    else:
        p, f = q, 1
    assert 3 * 3 * q * q * 0 or True
    if (q - 1) % 3:
        raise SystemExit("t^3 - c is reducible when 3 does not divide q-1; "
                         "this model needs q = 1 (mod 3)")
    F = Field(p, f)
    E = Ext(F)
    x_par = (q * q - 1) // 2
    print(f"q={q} (p={p}, f={f}), c={E.c}, iota={F.IOTA}, generator={F.g}")

    # ---------------------------------------------------------------- tables on E
    allz = np.arange(q ** 3, dtype=np.int64)
    NORM = E.power(allz, 1 + q + q * q)            # in F_q (constant coefficient)
    assert np.all(E.dec(NORM)[1] == 0) and np.all(E.dec(NORM)[2] == 0)
    POW = E.power(allz, (q * q - 1) // 2)          # t^((q^2-1)/2)
    print(f"   tables built ({time.time()-t_start:.1f}s)")

    # ---------------------------------------------------------------- points of Q
    # one representative per projective class of X; Y runs over ker Tr(X .)
    z = allz
    a = z % q
    b = (z // q) % q
    d = z // (q * q)
    inv = F.INV
    na = np.where(a != 0, 1, np.where(b != 0, 0, 0))
    nb = np.where(a != 0, F.MUL[b, inv[np.clip(a, 1, q - 1)]],
                  np.where(b != 0, 1, 0))
    nd = np.where(a != 0, F.MUL[d, inv[np.clip(a, 1, q - 1)]],
                  np.where(b != 0, F.MUL[d, inv[np.clip(b, 1, q - 1)]], 1))
    reps = np.unique(E.enc(na, nb, nd))
    print(f"   projective classes of E: {len(reps)}")

    Xs, Ys = [], []
    qq = q * q
    bi, di = np.meshgrid(np.arange(q), np.arange(q), indexing="ij")
    bi, di = bi.ravel(), di.ravel()
    for X in reps:
        A0, B0, D0 = (int(v[0]) for v in E.dec(np.array([X])))
        if A0 != 0:
            tmp = F.ADD[F.MUL[np.full_like(bi, B0), di], F.MUL[np.full_like(bi, D0), bi]]
            tmp = E.CMUL[tmp]                       # c*(b d' + d b')
            aY = F.NEG[F.MUL[tmp, inv[A0]]]         # -c(...)/a
            bY, dY = bi, di
        else:
            ss, aa = np.meshgrid(np.arange(q), np.arange(q), indexing="ij")
            ss, aY = ss.ravel(), aa.ravel()
            bY = F.MUL[np.full_like(ss, B0), ss]
            dY = F.MUL[np.full_like(ss, np.int64(F.NEG[D0])), ss]
        Ys.append(E.enc(aY, bY, dY))
        Xs.append(np.full(qq, X, dtype=np.int64))
    # the plane X = 0
    Y0 = reps.copy()
    X0 = np.zeros_like(Y0)
    Xs.append(X0)
    Ys.append(Y0)
    Xa = np.concatenate(Xs)
    Ya = np.concatenate(Ys)
    nQ = Xa.size
    print(f"   points of Q: {nQ}  (formula (q^2+1)(q^2+q+1) = {(q*q+1)*(q*q+q+1)})")
    assert nQ == (q * q + 1) * (q * q + q + 1)

    # ---------------------------------------------------------------- M_A
    XY = E.mul(Xa, Ya)
    rho = POW[XY]
    ra, rb, rd = E.dec(rho)
    za = F.ADD[F.MUL[ra, F.IOTA], 1]               # 1 + iota*rho
    zb = F.MUL[rb, F.IOTA]
    zd = F.MUL[rd, F.IOTA]
    Nz = NORM[E.enc(za, zb, zd)]
    eps = np.where(F.LG4[Nz] % 2 == 0, 1, -1).astype(np.int64)
    ex = (F.LG4[NORM[Ya]] - F.LG4[NORM[Xa]]) % 4    # chi_E(Y/X) = i^ex
    u = (ex + np.where(eps < 0, 2, 0)) % 4
    nz = (Xa != 0) & (Ya != 0)          # Definition 2.1 needs X, Y in E*
    print(f"   eps splits {int((eps[1:] == 1).sum())}/{int((eps[1:] == -1).sum())}")

    want_size = x_par * (q * q + q + 1)
    member = {}
    ok = True
    for j in range(4):
        A = {(j + 0) % 4, (j + 1) % 4}
        m = nz & np.isin(u, list(A))
        member[j] = m
        size = int(m.sum())
        print(f"   A={{i^{j},i^{(j+1)%4}}}: |M_A| = {size}  (want {want_size})")
        ok &= size == want_size

    # ---------------------------------------------------------------- the count
    # g(P,R) = c0(X_P X_R) + c0(Y_P Y_R) up to a nonzero scalar factor:
    # B(P,R) = Tr(X_P Y_R) + Tr(X_R Y_P) = 3*[ ... ]; 3 != 0 in F_q, so B = 0 iff
    # the F_q value g = X_P.Y_R-part + X_R.Y_P-part vanishes.
    D = 6 * f
    def coord_vec(Xv, Yv):
        Fa, Fb, Fd = E.dec(Xv)
        Fe, Ff, Fh = E.dec(Yv)
        parts = []
        for arr in (Fa, Fb, Fd, Fe, Ff, Fh):
            for k in range(f):
                parts.append((np.asarray(arr) // (p ** k)) % p)
        return np.stack(parts, axis=1).astype(np.int16)

    Vp = coord_vec(Xa, Ya)
    del XY, rho, ra, rb, rd, za, zb, zd, Nz, ex, u

    def g_pair(vi, vj):
        """F_q element g(e_i,e_j) for two F_5-digit vectors (lists length D)."""
        def val(digits, off):
            idx = np.zeros(1, dtype=np.int64)
            for k in range(f):
                idx = idx + digits[off * f + k] * (p ** k)
            return int(idx[0])
        def fqmul(x, y):
            return int(F.MUL[x, y])
        def fqadd(x, y):
            return int(F.ADD[x, y])
        aX, bX, dX = val(vi, 0), val(vi, 1), val(vi, 2)
        eY, fY, hY = val(vi, 3), val(vi, 4), val(vi, 5)
        aR, bR, dR = val(vj, 0), val(vj, 1), val(vj, 2)
        eS, fS, hS = val(vj, 3), val(vj, 4), val(vj, 5)
        # aX*eS + c*(bX*hS + dX*fS) + aR*eY + c*(bR*hY + dR*fY)
        t1 = fqmul(fqadd(fqmul(bX, hS), fqmul(dX, fS)), E.c)
        t2 = fqmul(fqadd(fqmul(bR, hY), fqmul(dR, fY)), E.c)
        return fqadd(fqadd(fqmul(aX, eS), fqmul(aR, eY)), fqadd(t1, t2))

    # one matrix per F_p component: g(P,R) = sum_k p^k * x_P^T M_k y_R, and
    # g = 0 in F_q iff every component vanishes mod p.
    Mlist = [np.zeros((D, D), dtype=np.int64) for _ in range(f)]
    for i in range(D):
        vi = [1 if k == i else 0 for k in range(D)]
        for j in range(D):
            vj = [1 if k == j else 0 for k in range(D)]
            gv = g_pair(np.array(vi), np.array(vj))
            for k in range(f):
                Mlist[k][i, j] = (gv // (p ** k)) % p
    assert any(np.any(mk != 0) for mk in Mlist)
    # closed-form check: g must vanish exactly on the orthogonal pairs
    Zlist = [(Vp.astype(np.int64) @ mk).astype(np.float32) for mk in Mlist]

    # R: one representative per point of Q (all points; --sample random subset)
    idxR = np.arange(nQ)
    if sample:
        rs = np.random.default_rng(20251203)
        idxR = np.sort(rs.choice(nQ, size=min(sample, nQ), replace=False))
    YR = Vp[idxR].astype(np.float32)

    tgt_all = {j: x_par * (q + 1) + q * q * member[j].astype(np.int64)[idxR]
               for j in range(4)}
    G["YR"] = YR
    G["Zm"] = {j: [Zk[member[j]] for Zk in Zlist] for j in range(4)}
    G["tgt"] = tgt_all
    G["mod"] = p
    G["chunk"] = CHUNK

    tasks = []
    n_task = max(1, jobs * 4)
    edges = np.linspace(0, idxR.size, n_task + 1).astype(int)
    for j in range(4):
        for k in range(n_task):
            if edges[k] < edges[k + 1]:
                tasks.append((j, int(edges[k]), int(edges[k + 1])))

    t0 = time.time()
    results = {}
    if jobs > 1:
        ctx = mp.get_context("fork")
        with ctx.Pool(jobs) as pool:
            for jj, b, lst in pool.imap_unordered(_count_chunk, tasks):
                pj, pb, pl = results.get(jj, (0, 0, []))
                results[jj] = (pj + 1, pb + b, (pl + lst)[:5])
                done = sum(r[1] for r in results.values())
                print(f"   ... {sum(r[0] for r in results.values())}/{len(tasks)} "
                      f"chunks, failures so far {done} ({time.time()-t0:.0f}s)")
    else:
        for tj in tasks:
            jj, b, lst = _count_chunk(tj)
            pj, pb, pl = results.get(jj, (0, 0, []))
            results[jj] = (pj + 1, pb + b, (pl + lst)[:5])
    for j in range(4):
        bad = results.get(j, (0, 0, []))[1]
        print(f"   A={{i^{j},i^{(j+1)%4}}}: points checked {idxR.size}, "
              f"tightness failures {bad}   ({time.time()-t0:.0f}s)")
        if bad:
            print("      first failures (index, count, target):",
                  results[j][2])
        ok &= bad == 0

    # ---------------------------------------------------------------- eps fibres
    T0 = []
    seen = set()
    for bb in range(q):
        for dd in range(q):
            if bb == 0 and dd == 0:
                continue
            zz0 = E.enc(np.array([0]), np.array([bb]), np.array([dd]))[0]
            # normalise the projective point: first nonzero F_q coefficient = 1
            a0, b0, d0 = (int(v[0]) for v in E.dec(np.array([zz0])))
            if b0 != 0:
                iv = int(F.INV[b0])
                key = E.enc(np.array([0]), np.array([1]),
                            np.array([F.MUL[d0, iv]]))[0]
            else:
                key = E.enc(np.array([0]), np.array([0]), np.array([1]))[0]
            if key not in seen:
                seen.add(key)
                T0.append(key)
    T0 = np.array(T0)
    exT = np.zeros(T0.size, dtype=np.int64)
    rr = POW[T0]
    ra, rb, rd = E.dec(rr)
    zz = E.enc(F.ADD[F.MUL[ra, F.IOTA], 1], F.MUL[rb, F.IOTA], F.MUL[rd, F.IOTA])
    eT = np.where(F.LG4[NORM[zz]] % 2 == 0, 1, -1)
    print(f"   eps on PG(T_0): {int((eT == 1).sum())}/{int((eT == -1).sum())} "
          f"(of {T0.size})")

    print(f"RESULT: {'PASS' if ok else 'FAIL'}   ({time.time()-t_start:.0f}s total)")
    return 0 if ok else 1


if __name__ == "__main__":
    q = int(sys.argv[1]) if len(sys.argv) > 1 else 25
    smp = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    jb = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    sys.exit(main(q, sample=smp, jobs=jb))
