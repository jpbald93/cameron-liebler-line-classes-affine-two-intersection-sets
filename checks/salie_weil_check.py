"""Independent check of the two analytic inputs of the Cameron-Liebler paper
(Paper B, 2026-12): Lemma 2.1 (the Salie sum) and the Weil/RH-for-curves step
of section 3.4.  Written from scratch; nothing is imported from
paperB_support/ or verify_proof.py.

Lemma 2.1.  K finite of odd order Q, phi the quadratic character of K*, e_K a
nontrivial additive character e_K(z) = exp(2 pi i Tr_{K/F_p}(z)/p):
    sum_{x in K*} phi(x) e_K(a x + b/x) = phi(a) G(phi) sum_{y in K: y^2 = ab} e_K(2y),
for every a in K*, b in K (b = 0 included).  Checked to 50 digits over prime
fields and over F_{p^2}, F_{p^3}, including E = F_{q^3} of the paper (q = 5, 13).

Weil input (3.4).  q = 1 (mod 4), f monic irreducible cubic,
    S_n = sum_{x in F_{q^n}} chi(N_{F_{q^n}/F_q}(f(x))).
The proof uses: S_1..S_n are log L(psi, chi(-1)T) for a degree-2 L-polynomial
of y^4 = f(x); the zeta numerator is L1L2L3 of degree 6 with every root of
absolute value sqrt(q); hence |S_3| = 2 q^{3/2} and S^3 = -S_3/2.  We rebuild
the degree-6 numerator from S_1..S_6 by Newton identities and factor it.
"""
import itertools
import sys

import mpmath as mp
import numpy as np

mp.mp.dps = 50

# ------------------------------------------------------------------ F_p[X]
def ptrim(a):
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def pmul(a, b, p):
    out = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                out[i + j] = (out[i + j] + ai * bj) % p
    return ptrim(out)


def pdivmod(a, b, p):
    a = list(a)
    b = ptrim(list(b))
    if len(a) < len(b):
        return [0], ptrim(a)
    inv = pow(b[-1], -1, p)
    q = [0] * (len(a) - len(b) + 1)
    while len(a) >= len(b) and not (len(a) == 1 and a[0] == 0):
        d = (a[-1] * inv) % p
        s = len(a) - len(b)
        q[s] = d
        for i, bi in enumerate(b):
            a[i + s] = (a[i + s] - d * bi) % p
        ptrim(a)
    return ptrim(q), ptrim(a)


def pgcd(a, b, p):
    a = ptrim(list(a))
    b = ptrim(list(b))
    while not (len(b) == 1 and b[0] == 0):
        _, r = pdivmod(a, b, p)
        a, b = b, r
    inv = pow(a[-1], -1, p)
    return [(c * inv) % p for c in a]


def psub(a, b, p):
    n = max(len(a), len(b))
    out = [(a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0) for i in range(n)]
    return ptrim([c % p for c in out])


def pmod_power(a, e, h, p):
    res = [1]
    base = pdivmod(a, h, p)[1]
    while e:
        if e & 1:
            res = pdivmod(pmul(res, base, p), h, p)[1]
        e >>= 1
        if e:
            base = pdivmod(pmul(base, base, p), h, p)[1]
    return res


def is_irreducible_monic(h, p):
    d = len(h) - 1
    x = [0, 1]
    xp = list(x)
    for k in range(1, d // 2 + 1):
        xp = pmod_power(xp, p, h, p)
        if len(pgcd(psub(xp, x, p), h, p)) > 1:
            return False
    return True


def find_irreducible(p, d):
    for coeffs in itertools.product(range(p), repeat=d):
        h = list(coeffs) + [1]
        if is_irreducible_monic(h, p):
            return h
    raise RuntimeError("no irreducible found")


# ------------------------------------------------------------- finite field
class Field:
    """F_p[alpha]/(h); an element is the integer with base-p coefficients."""

    def __init__(self, p, d):
        self.p, self.d = p, d
        self.h = find_irreducible(p, d)
        self.Q = p ** d
        self.digits = []
        for v in range(self.Q):
            w, ds = v, []
            for _ in range(d):
                ds.append(w % p)
                w //= p
            self.digits.append(ds)
        self._tables()

    def mul(self, a, b):
        p, d = self.p, self.d
        conv = [0] * (2 * d - 1)
        for i, ai in enumerate(self.digits[a]):
            if ai:
                for j, bj in enumerate(self.digits[b]):
                    conv[i + j] = (conv[i + j] + ai * bj) % p
        for k in range(2 * d - 2, d - 1, -1):
            c = conv[k]
            if c:
                for i in range(d):
                    conv[k - d + i] = (conv[k - d + i] - c * self.h[i]) % p
        v = 0
        for i in range(d - 1, -1, -1):
            v = v * p + conv[i] % p
        return v

    def add(self, a, b):
        p, d = self.p, self.d
        v = 0
        da, db = self.digits[a], self.digits[b]
        for i in range(d - 1, -1, -1):
            v = v * p + (da[i] + db[i]) % p
        return v

    def neg(self, a):
        p, d = self.p, self.d
        v = 0
        da = self.digits[a]
        for i in range(d - 1, -1, -1):
            v = v * p + (-da[i]) % p
        return v

    def _tables(self):
        Q = self.Q
        g = 2
        while g < Q:
            seen, v, ok = {1}, 1, True
            for _ in range(Q - 2):
                v = self.mul(v, g)
                if v in seen:
                    ok = False
                    break
                seen.add(v)
            if ok and self.mul(v, g) == 1:
                break
            g += 1
        self.gen = g
        self.exp = [0] * (Q - 1)
        self.log = [-1] * Q
        v = 1
        for k in range(Q - 1):
            self.exp[k] = v
            self.log[v] = k
            v = self.mul(v, g)

    def pwr(self, a, e):
        if a == 0:
            return 0
        return self.exp[(self.log[a] * (e % (self.Q - 1))) % (self.Q - 1)]

    def trace(self, a):
        acc, t = a, []
        for _ in range(self.d):
            t.append(acc)
            acc = self.pwr(acc, self.p) if acc else 0
        s = 0
        for z in t:
            s = self.add(s, z)
        assert s < self.p, "trace did not land in F_p"
        return s


def salie_check(p, d, trials=20, seed=1):
    K = Field(p, d)
    Q = K.Q
    e = [mp.e ** (2j * mp.pi * K.trace(z) / p) for z in range(Q)]
    phi = [0] + [1 if K.log[z] % 2 == 0 else -1 for z in range(1, Q)]
    G = sum(phi[z] * e[z] for z in range(Q))
    rng = np.random.default_rng(seed)
    worst = mp.mpf(0)
    bad = 0
    pairs = [(int(rng.integers(1, Q)), int(rng.integers(0, Q))) for _ in range(trials)]
    pairs += [(1, 0), (K.neg(1), 0), (K.neg(1), 1)]     # b = 0 and a = -1
    for a, b in pairs:
        lhs = mp.mpf(0)
        for x in range(1, Q):
            term = K.mul(a, x)
            if b:
                term = K.add(term, K.mul(b, K.exp[(-K.log[x]) % (Q - 1)]))
            lhs += phi[x] * e[term]
        ab = K.mul(a, b)
        rhs = phi[a] * G * sum(e[K.add(y, y)] for y in range(Q) if K.mul(y, y) == ab)
        diff = abs(lhs - rhs)
        worst = max(worst, diff)
        bad += diff > mp.mpf("1e-30")
    gsq = abs(G * G - phi[K.neg(1)] * Q)
    print("F_%d^%d (Q=%5d): max|LHS-RHS| = %-12s failures=%d  |G^2-phi(-1)Q| = %s"
          % (p, d, Q, mp.nstr(worst, 5), bad, mp.nstr(gsq, 5)))
    return worst, bad


# ---------------------------------------------------------------- Weil side
def mulmod(a, b, h, p, n):
    conv = [0] * (2 * n - 1)
    for i in range(n):
        ai = a[i]
        if ai:
            for j in range(n):
                conv[i + j] = (conv[i + j] + ai * b[j]) % p
    for k in range(2 * n - 2, n - 1, -1):
        c = conv[k]
        if c:
            for i in range(n):
                conv[k - n + i] = (conv[k - n + i] - c * h[i]) % p
    return conv[:n]


def elem_int(a, p, n):
    v = 0
    for i in range(n - 1, -1, -1):
        v = v * p + (a[i] % p)
    return v


def int_elem(v, p, n):
    a = [0] * n
    for i in range(n):
        a[i] = v % p
        v //= p
    return a


def build_log4(q, n, h):
    """log_H(v) mod 4 for every v != 0, H a generator of F_{q^n}*."""
    from sympy import factorint
    p, Q = q, q ** n
    fac = list(factorint(Q - 1))
    H = None
    for cand in range(2, Q):
        cu = int_elem(cand, p, n)
        ok = True
        for r in fac:
            e = (Q - 1) // r
            res = [1] + [0] * (n - 1)
            base, ee = cu[:], e
            while ee:
                if ee & 1:
                    res = mulmod(res, base, h, p, n)
                ee >>= 1
                if ee:
                    base = mulmod(base, base, h, p, n)
            if res == [1] + [0] * (n - 1):
                ok = False
                break
        if ok:
            H = cu[:]
            break
    assert H is not None
    lg4 = np.full(Q, -1, dtype=np.int64)
    v = [1] + [0] * (n - 1)
    for k in range(Q - 1):
        lg4[elem_int(v, p, n)] = k % 4
        v = mulmod(v, H, h, p, n)
    return lg4, H


def base_log(q):
    """log table of F_q* w.r.t. the generator g0 = 2 (a generator; q prime, q = 1 mod 4)."""
    p = q
    assert pow(2, q - 1, q) == 1
    # check 2 is primitive
    from sympy import factorint
    ok = all(pow(2, (q - 1) // r, q) != 1 for r in factorint(q - 1))
    g0 = 2
    if not ok:
        c = 3
        while not all(pow(c, (q - 1) // r, q) != 1 for r in factorint(q - 1)):
            c += 1
        g0 = c
    lg = [-1] * q
    v = 1
    for k in range(q - 1):
        lg[v] = k
        v = (v * g0) % q
    return lg, g0


def irred_monic_cubics(q):
    out = []
    for a0, a1, a2 in itertools.product(range(q), repeat=3):
        if is_irreducible_monic([a0, a1, a2, 1], q):
            out.append([a0, a1, a2])
    return out


_hc, _lc = {}, {}   # keyed by (q, n)


def elem_sym(p, kmax):
    """e_1..e_kmax from power sums p_1..p_kmax."""
    e = []
    for k in range(1, kmax + 1):
        s = sum(((-1) ** (i - 1)) * e[k - i - 1] * p[i - 1] for i in range(1, k))
        s += ((-1) ** (k - 1)) * p[k - 1]
        e.append(s / k)
    return e


def S_seq_power(q, n_max, f, j):
    """S_n^{(j)} = sum_x chi^j(N f(x)) with chi^j the order 4/j character of F_q*."""
    out = {}
    blg, g0 = base_log(q)
    for n in range(1, n_max + 1):
        p, Q = q, q ** n
        if (q, n) not in _hc:
            _hc[(q, n)] = find_irreducible(p, n)
        h = _hc[(q, n)]
        if (q, n) not in _lc:
            _lc[(q, n)] = build_log4(q, n, h)
        lg4, H = _lc[(q, n)]
        ex = (Q - 1) // (q - 1)
        Hpow = [1] + [0] * (n - 1)
        ee, base = ex, H[:]
        while ee:
            if ee & 1:
                Hpow = mulmod(Hpow, base, h, p, n)
            ee >>= 1
            if ee:
                base = mulmod(base, base, h, p, n)
        assert all(c == 0 for c in Hpow[1:])
        c = blg[Hpow[0] % q]
        counts = [0, 0, 0, 0]
        for x in range(Q):
            xv = int_elem(x, p, n)
            res = [1] + [0] * (n - 1)
            for coeff in f[::-1]:
                res = mulmod(res, xv, h, p, n)
                res[0] = (res[0] + coeff) % p
            if all(z == 0 for z in res):
                continue
            counts[(c * lg4[elem_int(res, p, n)]) % 4] += 1
        # chi^j: multiply the exponent by j
        S = 0j
        for m in range(4):
            S += counts[m] * (1j ** ((m * j) % 4))
        out[n] = S
    return out


def weil_check(q, n_max, sample=None):
    """Verify, for monic irreducible cubics f over F_q:
       (i)   each S_n^{(j)} = -psi_j(-1)^n p_n where p_n = s_j p_{n-1} - c_j p_{n-2}
             is the degree-2 L-polynomial of psi_j = chi^j o N, and (Riemann
             hypothesis) |c_j| = q, i.e. both roots have absolute value sqrt(q);
       (ii)  P = L_1 L_2 L_3 has degree 6 with all six roots of modulus sqrt(q)
             and satisfies the functional equation a_k = a_{6-k} q^{k-3};
       (iii) the consequences used in the proof: |S_3| = 2 q^{3/2} and S^3 = -S_3/2."""
    cubics = irred_monic_cubics(q)
    if sample and len(cubics) > sample:
        cubics = cubics[:: max(1, len(cubics) // sample)][:sample]
    J = jacobi_quartic(q)
    K = Field(q, 1)
    chi_minus1 = 1j ** (K.log[K.neg(1)] % 4)
    print(" q = %-3d cubics tested = %-4d, chi(-1) = %s, J(chi,chi) = %s, |J|^2 = %.6f = q"
          % (q, len(cubics), fmt(chi_minus1), fmt(J), abs(J) ** 2))
    bad_rec = bad_mod = bad_prod = bad_eq = 0
    worst_c = worst_mod = worst_fe = 0.0
    for f in cubics:
        facs = []
        for j in (1, 2, 3):
            S = S_seq_power(q, n_max, f, j)
            sig = chi_minus1 ** j
            p = [-((sig ** n) * S[n]) for n in range(1, n_max + 1)]
            s_j = p[0]
            c_j = (p[0] ** 2 - p[1]) / 2
            worst_c = max(worst_c, abs(abs(c_j) - q))
            bad_mod += abs(abs(c_j) - q) > 1e-6
            pm2, pm1 = 2.0 + 0j, p[0]
            for n in range(2, n_max + 1):
                pn = s_j * pm1 - c_j * pm2
                if abs(pn - p[n - 1]) > 1e-6 * max(1.0, abs(p[n - 1])):
                    bad_rec += 1
                    break
                pm2, pm1 = pm1, pn
            facs.append([1.0 + 0j, -s_j, c_j])
        prod = np.poly1d([1.0 + 0j])
        for fac in facs:
            prod = np.polymul(prod, np.array(fac))
        mods = np.abs(np.roots(prod))
        worst_mod = max(worst_mod, float(np.max(np.abs(mods - q ** 0.5))))
        a = prod.coeffs / prod.coeffs[0]
        fe = max(abs(a[k] - a[6 - k] * q ** (k - 3)) for k in range(7))
        worst_fe = max(worst_fe, float(fe))
        bad_prod += fe > 1e-6
        S1 = S_seq_power(q, 3, f, 1)
        if abs(S1[1] ** 3 + S1[3] / 2) > 1e-6 or abs(abs(S1[3]) - 2 * q ** 1.5) > 1e-6:
            bad_eq += 1
    print("   (i)   degree-2 recursion + |c_j| = q for every j: failures = %d (max ||c|-q| = %.1e)"
          % (bad_rec + bad_mod, worst_c))
    print("   (ii)  deg-6 product, six roots of modulus sqrt(q), functional equation: failures = %d"
          " (max ||alpha|-sqrt q| = %.1e, max FE residual = %.1e)" % (bad_prod, worst_mod, worst_fe))
    print("   (iii) |S_3| = 2q^{3/2}, S^3 = -S_3/2: failures = %d" % bad_eq)
    return


def curve_counts(q, n_max, f):
    """#C(F_{q^n}) for C: y^4 = f(x), by direct counting."""
    out = []
    p = q
    for n in range(1, n_max + 1):
        Q = q ** n
        if (q, n) not in _hc:
            _hc[(q, n)] = find_irreducible(p, n)
        h = _hc[(q, n)]
        if (q, n) not in _lc:
            _lc[(q, n)] = build_log4(q, n, h)
        lg4, H = _lc[(q, n)]
        cnt = 0
        for x in range(Q):
            xv = int_elem(x, p, n)
            res = [1] + [0] * (n - 1)
            for coeff in f[::-1]:
                res = mulmod(res, xv, h, p, n)
                res[0] = (res[0] + coeff) % p
            if all(z == 0 for z in res):
                cnt += 1                     # y = 0 only
            elif lg4[elem_int(res, p, n)] % 4 == 0:
                cnt += 4
        out.append(1 + cnt)
    return out


def curve_point_check(q, n_max):
    """Convention-free check of the genus-3 statement: from the point counts of
    y^4 = f(x), rebuild the zeta numerator and check it has degree 6, all roots
    of modulus sqrt(q), and the functional equation e_k = q^{3-k} e_{6-k}."""
    print("\n curve y^4 = f(x) over F_%d: zeta numerator rebuilt from %d point counts each" % (q, n_max))
    bad = 0
    worst_mod = worst_fe = 0.0
    for f in irred_monic_cubics(q):
        N = curve_counts(q, n_max, f)
        p = [q ** n + 1 - N[n - 1] for n in range(1, n_max + 1)]
        if n_max < 6:
            continue
        e = elem_sym(p, 6)
        # P(T) = prod(1 - alpha_j T): coefficient of T^k is (-1)^k e_k
        coeffs = [1.0] + [((-1) ** k) * e[k - 1] for k in range(1, 7)]
        mods = np.abs(np.roots(coeffs[::-1]))          # roots in T are 1/alpha
        worst_mod = max(worst_mod, float(np.max(np.abs(mods - 1 / q ** 0.5))))
        a = np.array(coeffs)
        fe = max(abs(a[k] - a[6 - k] * q ** (k - 3)) for k in range(7))
        worst_fe = max(worst_fe, float(fe))
        if fe > 1e-6 or not np.allclose(mods, 1 / q ** 0.5, atol=1e-6):
            bad += 1
            print("   FAIL", f, mods, coeffs)
    if n_max >= 6:
        print("   degree 6, six roots of modulus sqrt(q), functional equation: failures = %d"
              " (max ||T|-1/sqrt q| = %.1e, max FE residual = %.1e)" % (bad, worst_mod, worst_fe))
    return bad


def jacobi_quartic(q):
    K = Field(q, 1)
    chi = [0] + [1j ** (K.log[z] % 4) for z in range(1, q)]
    tot = 0j
    for x in range(q):
        tot += chi[x] * chi[K.add(1, K.neg(x))]
    return tot


def fmt(z):
    return "%+.0f%+.0fi" % (z.real, z.imag)


if __name__ == "__main__":
    print("### Lemma 2.1 (Salie) ###")
    total = 0
    for p, d in [(3, 1), (5, 1), (7, 1), (11, 1), (13, 1), (17, 1),
                 (3, 2), (5, 2), (7, 2), (13, 2),
                 (3, 3), (5, 3), (13, 3)]:
        _, bad = salie_check(p, d)
        total += bad
    print("Salie failures:", total)
    print("\n### Weil input, section 3.4 ###")
    for q in [int(a) for a in sys.argv[1:]] or [5, 13, 17, 29]:
        weil_check(q, 6 if q == 5 else 3, sample=None if q <= 17 else 20)
    curve_point_check(5, 6)
