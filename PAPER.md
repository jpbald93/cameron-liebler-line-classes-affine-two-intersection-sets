# Cameron–Liebler line classes with parameter (q² − 1)/2 for every q ≡ 1 (mod 4), and affine two-intersection sets in AG(2, $p^{2e}$)

*Final version, 2026-12-03. The Lean development is pinned at commit `b7adb24` (Lean 4.33.1, Mathlib
`0df444a360`); the verification record is `VERIFICATION.md`, the statement-by-statement accounting is
`STATEMENT_SHEET.md`, and the computational support archive is `paperB_support.zip`.*

## Abstract

Let q ≡ 1 (mod 4) be a prime power, let E = GF(q³), and let $\chi _E$ be the quartic character of E. We give
an explicit Cameron–Liebler line class with parameter (q² − 1)/2 in PG(3, q) for every such q. In the
Klein quadric {(X, Y) ∈ E² : Tr(XY) = 0} it consists of the points ⟨(X, Y)⟩ with
$\chi _E$(Y/X) ∈ ε(⟨XY⟩){1, i}, where ε(⟨t⟩) = $\varphi _E$(1 + ι $t^{(q^2-1)/2}$), with ι² = −1 in GF(q), is an explicit
sign on the projective line of trace-zero elements. Such classes were previously known only for
q ≡ 5, 9 (mod 12) (Feng–Momihara–Xiang; De Beule–Demeyer–Metsch–Rodgers), and both constructions use
gcd(q − 1, q² + q + 1) = 1, that is q ≢ 1 (mod 3); the case q ≡ 1 (mod 12) is new. The proof uses Salié
sums and two identities for conics, and uses no condition on q modulo 3.

Second, let χ be a quartic character of GF(q) and let f be an irreducible cubic over GF(q). We show
that $\sum _t$ χ(f(t)) is a fourth root of unity times the Jacobi sum J(χ, χ), so its absolute value is
exactly √q. As a consequence the plane sections {v ∈ E : Tr(v) = 1, N(v) ∈ $C_j$ ∪ $C_{j+1}$}, where the
$C_j$ are the cosets of the fourth powers, are affine two-intersection sets of type
((q − √q)/2, (q + √q)/2) when q = $p^{2e}$ with p ≡ 3 (mod 4), and for p ≡ 1 (mod 4) no set of this shape
has that type. Before this, every known infinite family of affine two-intersection sets of odd order
lived in characteristic 3. Finally, we count the lines of our classes through each affine point of
PG(3, q); for q = $p^{2e}$ with p ≡ 3 (mod 4) those points fall into exactly two classes, and Rodgers'
construction applied to our line classes produces exactly these affine two-intersection sets.

## 1. Introduction

### 1.1 The result

A set L of lines of PG(3, q) is a *Cameron–Liebler line class with parameter x* if every line spread
contains exactly x lines of L; equivalently, every line ℓ meets exactly x(q + 1) + (q² − 1)[ℓ ∈ L] lines
of $L \setminus \{\ell\}$ [Cameron–Liebler 1982; Penttila 1991]. Under the Klein correspondence these are the x-tight
sets of the hyperbolic quadric Q⁺(5, q). Cameron and Liebler conjectured that only trivial examples
exist; Drudge and Bruen–Drudge disproved this with an infinite family with x = (q² + 1)/2 for all odd q.

A second infinite family, with x = (q² − 1)/2, was constructed by Feng, Momihara and Xiang [FMX 2015]
and, independently, by De Beule, Demeyer, Metsch and Rodgers [DDMR 2016], for q ≡ 5 or 9 (mod 12); it
extended computer examples of Rodgers for the same congruence classes. Further families with
x = (q + 1)²/3 exist for q ≡ 2 (mod 3) [FMRXZ 2021]. In every construction at x = (q² − 1)/2 the
hypothesis

  q ≢ 1 (mod 3), that is gcd(q − 1, q² + q + 1) = 1,

is used, and until now no example of this parameter was known when q ≡ 1 (mod 3). Ihringer's survey of
the field, updated in June 2025, lists exactly one family at this parameter and records its congruence
condition as "q ≡ 5 (mod 12) or q ≡ 9 (mod 12)" [Ihringer 2025, §5.1.6].

Our first result removes the condition. Let q ≡ 1 (mod 4), F = GF(q), E = GF(q³), and let Tr, N denote
trace and norm from E to F. We use the model of [FMX 2015]: the points of Q⁺(5, q) are the points
⟨(X, Y)⟩ of PG(E²) with Tr(XY) = 0. Let T₀ = ker Tr, let φ, χ be the quadratic and a quartic character
of F*, and put $\varphi _E$ = φ ∘ N and $\chi _E$ = χ ∘ N.

**Theorem A** (Theorem 2.4 below). Let q ≡ 1 (mod 4) and let A = {$i^j$, $i^{j+1}$} be a pair of cyclically
adjacent fourth roots of unity. Then

  $M_A$ = {⟨(X, Y)⟩ : X, Y ∈ E*, Tr(XY) = 0, $\chi _E$(Y/X) ∈ ε(⟨XY⟩)·A}

is a (q² − 1)/2-tight set of Q⁺(5, q). Hence the corresponding set of lines is a Cameron–Liebler line
class with parameter (q² − 1)/2 in PG(3, q).

For q ≡ 1 (mod 12) these are, as far as we know, the first Cameron–Liebler line classes with this
parameter. For q ∈ {13, 25, 37, 49} they were found by computer in an earlier version of this project,
as unions of orbits of the group H of the H-orbit remark of §3.3.

### 1.2 Why q ≡ 1 (mod 3) was the obstruction, and what replaces it

The two published proofs both decompose the multiplicative group E* against F*, and both need that
decomposition to be a direct product: when gcd(q − 1, q² + q + 1) = 1 one can write every z ∈ E*
uniquely as s·u with s ∈ F* and N(u) = 1, and the sums in the construction then separate. When
q ≡ 1 (mod 3) the intersection F* ∩ ker N has order 3 and no such separation is available.

The proof below never uses that decomposition. Three facts replace it, and each is a statement about
character *values* rather than about the group structure:

1. N(s) = s³ for s ∈ F, so $\varphi _E$(s) = φ(s) and $\chi _E$(s) = χ̄(s) for s ∈ F* (identity (2.1) below). This is
   exponentiation by 3 applied to values of order dividing 4, not bijectivity of cubing on F*.
2. The rays of the Salié evaluation are indexed by *squares modulo F**, and the quotient E*/F* has odd
   order q² + q + 1 whether or not 3 divides it. The conic and tangent-line counts then account for all
   q + 1 rays without choosing representatives.
3. The trace form is non-degenerate and e ∘ Tr is a non-trivial additive character of E for every q, so
   the Fourier criterion and the Salié lemma are available unchanged.

Consequently the argument is uniform in q ≡ 1 (mod 4); imposing q ≢ 1 (mod 3) would not repair an error,
it would only shrink the theorem.

### 1.3 What is new, and what is a tool

The new content is the pair of theorems: the classes of Theorem A for q ≡ 1 (mod 12), and the affine
sets of Theorem B outside characteristic 3. The exact evaluation of the quartic-character sum of an
irreducible cubic (Theorem C) is a *tool*: sums of this shape have a long history — Jacobsthal sums of
cubic polynomials are evaluated in Berndt–Evans–Williams [BEW 1998], and the evaluation of quartic
Jacobi and Jacobsthal sums goes back to the 1980s — and the paper claims no priority for the technique,
only for the explicit form with the J(χ, χ)³ factor and the $\varphi _E$(1 + u) sign that the two applications
need. Theorem D identifies Rodgers' construction on the new classes with the sets of Theorem B; the
identification is new, and the computer comparison for q = 9, 25, 49 is recorded in §4.

## 2. Setup and statements

### 2.1 Characters, Gauss sums and the sign function

Let K be a finite field with Q elements, Q odd. Multiplicative characters are extended by η(0) = 0, and
G(η) = $\sum _x$ η(x)$e_K$(x), J(η₁, η₂) = $\sum _x$ η₁(x)η₂(1 − x), so G(ε₀) = −1. We use the standard facts
(G1)–(G6) of [BEW 1998] — the Gauss-sum absolute value and G($\varphi _K$)² = $\varphi _K$(−1)Q; J = G(η₁)G(η₂)/G(η₁η₂)
whenever η₁η₂ ≠ ε₀ (and also when one factor is ε₀, since J(ε₀, η) = −1 and G(ε₀) = −1); the
Hasse–Davenport product formula and lifting; and the quadratic Gauss sum. Lemma 2.1 is the Salié sum

  $\sum _{x \in K*}$ $\varphi _K$(x) $e_K$(ax + b/x) = $\varphi _K$(a) G($\varphi _K$) $\sum _{y \in K, y^2 = ab}$ $e_K$(2y),

proved by a Fourier transform in b.

From §3 on, q ≡ 1 (mod 4), F = GF(q), E = GF(q³), $e_E$ = e ∘ Tr, and $\varphi _E$ = φ ∘ N, $\chi _E$ = χ ∘ N. Since N
maps E* onto F* and N(s) = s³ for s ∈ F,

  (2.1)  $\varphi _E$(s) = φ(s),  $\chi _E$(s) = χ̄(s)  (s ∈ F*),  and  $G_E$($\varphi _E$)G(φ) = G(φ)⁴ = (φ(−1)q)² = q².

Because [E : F] = 3 is odd, E contains no square root of a non-square of F, so for y, y′ ∈ E*,

  (2.2)  (y′/y)² ∈ F*  ⟹  y′/y ∈ F*.

**Definition 2.2.** Fix ι ∈ F with ι² = −1. For t ∈ T₀ \ {0} put ε(⟨t⟩) = $\varphi _E$(1 + ι $t^{(q^2-1)/2}$) ∈ {±1}.

Lemma 3.3 shows that this depends only on the point ⟨t⟩ and not on the choice of ι. The sign has a
second description, which is the one the proof uses: for distinct points P = ⟨Z⟩, R = ⟨W⟩ of PG(T₀)
put κ(P, R) = φ(2N(y)Tr(y)), where y ∈ E* and y² ∈ F*ZW; then κ is well defined and
ε(P)ε(R) = κ(P, R) for all P ≠ R (Lemma 3.2, Proposition 3.5). This determines ε up to a global sign.

### 2.2 The statements

**Lemma 2.3** (Fourier criterion). Let M be a set of x(q² + q + 1) points of Q⁺(5, q) and let D ⊆ V \ {0}
be the set of vectors spanning points of M. For v ∈ V put D̂(v) = $\sum _{w \in D}$ e(B(v, w)). Then M is
x-tight if and only if D̂(v) = −x + q³[v ∈ D] for every non-zero singular vector v.

**Theorem A (= 2.4).** Let q ≡ 1 (mod 4) and let A = {$i^j$, $i^{j+1}$}. Then $M_A$ is a (q² − 1)/2-tight set
of Q⁺(5, q), and the corresponding set of lines is a Cameron–Liebler line class with parameter
(q² − 1)/2 in PG(3, q).

**Theorem B (= 2.5).** Let p ≡ 3 (mod 4) be a prime, e ≥ 1 and q = $p^{2e}$. Let C₀, …, C₃ be the cosets
of the fourth powers in $F_q$*, indexed so that $C_j$$C_k$ = $C_{j+k}$, and let S = $C_j$ ∪ $C_{j+1}$. Then
$K_S$ = {v ∈ Π : N(v) ∈ S} is a set of type ((q − $p^e$)/2, (q + $p^e$)/2) in the affine plane Π = {v ∈ E :
Tr(v) = 1}, of size (q² ± q)/2. For q a power of a prime p ≡ 1 (mod 4), no such $K_S$ has type
((q − √q)/2, (q + √q)/2).

**Theorem C (= 2.6).** Let q ≡ 1 (mod 4), let χ be a character of order 4 of $F_q$*, and let f ∈ $F_q$[t] be
monic and irreducible of degree 3 with roots r₁, r₂ = r₁^q, r₃ = r₁^{q²}. Then λ = (r₃ − r₁)/(r₂ − r₁) is
a square in E, say λ = u²; 1 − λ is a non-zero square as well, so $\varphi _E$(1 + u) does not depend on the
choice of the square root u and 1 + u ≠ 0; and

  $\sum _{t \in F_q}$ χ(f(t)) = −J(χ, χ) $\chi _E$(r₂ − r₁) $\varphi _E$(1 + u).

In particular |$\sum _t$ χ(f(t))| = √q.

**Theorem D (= 2.7).** Let q ≡ 1 (mod 4), let A = {$i^j$, $i^{j+1}$}, and let $L_A$ be the class of Theorem A
in PG(3, q) = PG(E ⊕ F). No line of $L_A$ lies in the plane π = E ⊕ 0 or passes through P = ⟨(0, 1)⟩.
For v ∈ E*, the number of lines of $L_A$ through ⟨(v, 1)⟩ is

  $c_A$(v) = (q² + q)/2 − ((q + 1)/2) Re((1 − i) $i^{-j}$ $\chi _E$(v) J(χ, χ)).

It takes at most the four values ((q + 1)/2)(q ± (a + b)) and ((q + 1)/2)(q ± (a − b)), where
J(χ, χ) = a + bi, and depends only on the coset of N(v) modulo fourth powers; when p ≡ 1 (mod 4) the
four values are distinct and all four occur. If q = $p^{2e}$ with p ≡ 3 (mod 4), there are exactly two
values, ((q + 1)/2)(q ± $p^e$), and the points on ((q + 1)/2)(q + $p^e$) lines are those ⟨(v, 1)⟩ with
N(v) ∈ S for a union S of two adjacent cosets of the fourth powers.

The points of the plane π and the point P are not covered by the last sentence of Theorem D: at P the
count is 0, and at each point of π it is x = (q² − 1)/2 (a line of $L_A$ meets π in a point without lying
in π). The two-class statement is therefore a statement about the affine points PG(3, q) \ (π ∪ {P}),
which is what §1 and the abstract say.

**Proposition 2.8** (Rodgers). Let q = $p^{2e}$ with p ≡ 3 (mod 4). Then Rodgers' construction applied to
$L_A$ — split the points outside π ∪ {P} by the number of lines of $L_A$ through them, and intersect a
point class with a plane π′ ≠ π not through P — produces exactly the sets $K_S$ of Theorem B, up to the
map v ↦ αv.

### 2.3 The parameter

The size of $M_A$ is x(q² + q + 1) with x = (q² − 1)/2, and the two values of |$R^\perp$ ∩ $M_A$| are x(q + 1)
and x(q + 1) + q². The parameter is forced by the geometry: the tangent hyperplane section of Q⁺(5, q)
has 1 + q(q + 1)² points, and (q² + 1)(q + 1) + q² = 1 + q(q + 1)² is exactly the identity that makes
the mean of the two tightness values agree with the incidence count at density x/(q² + 1). The Lean
development proves this identity and the assembly identity of Theorem A (§4.3).

## 3. How the proof goes

### 3.1 The criterion

Lemma 2.3 is a two-line Fourier computation. Because D is closed under multiplication by F*, averaging
D̂ over the line through v gives

  (q − 1)|$R^\perp$ ∩ M| = |D|/q + ((q − 1)/q) D̂(v),

and with |D| = (q − 1)x(q² + q + 1) this reads q|$R^\perp$ ∩ M| = x(q² + q + 1) + D̂(v), which equals
qx(q + 1) + q³[R ∈ M] exactly when D̂(v) = −x + q³[R ∈ M]. The non-degeneracy of B comes from that of
the trace form, and the line-count characterisation of Cameron–Liebler classes is that of
Cameron–Liebler and Penttila; an explicit Klein correspondence is Lemma 3.11 of §3.5.

### 3.2 The sign function

For Z₀ ∈ T₀ \ {0} consider $\beta _{Z_0}$(u, v) = Tr(uv/Z₀) and the cone $C_{Z_0}$ = {y : Tr(y²/Z₀) = 0}. Lemma 3.1
shows that $\beta _{Z_0}$ is non-degenerate with φ(det $\beta _{Z_0}$) = φ(N(Z₀)), that $C_{Z_0}$ is a non-degenerate conic
whose tangent at ⟨Z₀⟩ is PG(T₀), and that for three distinct points a, b, c of the conic
φ(2β(a,b)β(b,c)β(c,a)) = φ(N(Z₀)). The Gram determinant of three conic points is 2β(a,b)β(b,c)β(c,a) on
one side and det $\beta _{Z_0}$·det(a,b,c)² on the other; the second identity is where the oddness of [E : F]
enters, through det U ∈ F*.

Lemma 3.2 then produces, for P ≠ R in PG(T₀), a well-defined κ(P, R) = φ(2N(y)Tr(y)) with
y² ∈ F*ZW, shows the cocycle identity κ(P,R)κ(R,U)κ(U,P) = 1 by writing y₃ = y₁y₂/$Z_U$ and applying the
conic identity at $Z_U$, and concludes that a sign function ε′ with ε′(P)ε′(R) = κ(P,R) exists and is
unique up to a global sign. Lemma 3.3 verifies that Definition 2.2 is such a function: from
t + $t^q$ + $t^{q^2}$ = 0 one gets 1 + $t^{q-1}$ + $t^{q^2-1}$ = 0, hence (ιρ)² = −$t^{q^2-1}$ = 1 + $t^{q-1}$ with
ρ = $t^{(q^2-1)/2}$, so 1 ± ιρ ≠ 0 since otherwise $t^{q-1}$ = 0; and (st)^{(q²−1)/2} = ρ for s ∈ F*.
Proposition 3.5 identifies the two descriptions: ε(R)κ(P₀, R) reduces to the quadratic character of the
quartic form G(z) = N(z + ισ²(z))Tr(τz) on the conic Tr(z²) = 0, whose four factors are tangent lines,
so φ(G) is constant by Lemma 3.4.

Two small points of care in that proof are worth recording. First, the assertion following
Proposition 3.5 that ε(⟨y²/Z₀⟩) = ε(⟨Z₀⟩)φ(2N(y)Tr(y)) holds for ⟨y⟩ ≠ ⟨Z₀⟩ only; at y ∈ F*Z₀ the
right-hand side is 0. The proof of Theorem A uses it only in the non-degenerate case ⟨y⟩ ≠ ⟨W⟩, and the
ray F*W is handled separately. Second, in Lemma 3.4 the rational point of the conic comes from
Chevalley–Warning, and the descent of "a constant times a square over F̄" to F uses that F is perfect.

### 3.3 The expansion

Write D for the set of vectors spanning $M_A$, D₀ for the same set without the sign condition, and
$u_w$ = $\chi _E$(Y/X)ε(⟨XY⟩). Since 1_A(u) = 1/2 + 2Re(cu) with c = (1 − i)$i^{-j}$/4, and $u_{-w}$ = ū_w, the
transform splits as

  (3.1)  D̂(v) = (1/2)Ŝ(v) + 2 Re(c Φ(v)),  Ŝ(v) = $\sum _{w \in D_0}$ e(B(v,w)),  Φ(v) = $\sum _{w \in D_0}$ $u_w$ e(B(v,w)).

The unweighted term is evaluated by summing over Z ∈ T₀ \ {0}: $\sum _{Z \in T_0}$ $e_E$(aZ) = q²[a ∈ F] − 1, and
for a singular v = (X₀, Y₀) one gets Ŝ(v) = q³ − q² + 1 when X₀Y₀ ≠ 0 and Ŝ(v) = 1 − q² when X₀Y₀ = 0.
The weighted term vanishes at the two axes, because $\sum _Z$ χ̄_E(Z)ε(⟨Z⟩) = 0 by (2.1). At a generic
singular point, Lemma 2.1 over E turns Φ into a sum over the cone $C_W$, W = X₀Y₀; the ray F*W contributes
zero, and each of the other q rays contributes G(φ) times the sign that Proposition 3.5 identifies with
ε(⟨W⟩), so that Φ(v) = q³$u_v$ by (2.1). Substituting in (3.1) gives D̂(v) = −x + q³[v ∈ D] for every
non-zero singular v, which is Lemma 2.3.

The paper's the uniqueness remark of §3.3 records that the argument gives more: any sign function ε′ in place of ε makes
M′_A tight if and only if ε′ = ±ε, because a sum of q signs equal to ±q forces every term to equal
ε′(⟨W⟩).

### 3.4 The cubic character sum

Lemma 3.6 (quartic Legendre sums) evaluates H(λ) = $\sum _x$ χ(x(x−1)(x−λ)) as J(χ,χ)$\sum _{u^2=\lambda }$ φ(1−u), by
comparing Mellin transforms against all characters; the generic case uses the Hasse–Davenport product
formula, and the two exceptional characters η = χ, χ̄ are computed separately. At λ = 1 the formula
gives H(1) = φ(2)J(χ,χ) ≠ 0, so the vanishing statement "H(λ) = 0 unless λ and 1 − λ are both squares"
is asserted for λ ≠ 1, which is the only case used.

For Theorem C one considers $S_n$ = Σ_{x ∈ $F_{q^n}$} χ(N_{$F_{q^n}$/F}(f(x))) and the L-function of the
non-trivial character ψ(h) = χ(Res(f, h)) of (F[x]/(f))* ≅ E*. Monic polynomials of degree n ≥ 3 hit
every residue class equally often, so L(ψ, T) is a polynomial of degree at most 2; comparing Euler
factors gives $\sum _n$ $S_n$$T^n$/n = log L(ψ, χ(−1)T), with the sign from Res(P, f) = (−1)^{deg P}Res(f, P).
The curve y⁴ = f(x) is geometrically irreducible because Y⁴ − f(x) is Eisenstein at a simple root of f,
and Riemann–Hurwitz for the degree-4 cover, totally and tamely ramified over the three roots and over ∞,
gives genus 3; its zeta numerator is L₁L₂L₃, of degree 6, so by the Riemann hypothesis for curves each
$L_j$ has degree exactly 2 with roots of absolute value √q. Then |S₃| = 2$q^{3/2}$ forces α₂/α₁ to be a cube
root of unity; the case α₁ = α₂ would give −S/2 ∈ ℤ[i] while S is an odd sum of Gaussian units, and
S ≡ q ≡ 1 (mod 1 + i) excludes it. Hence S³ = −S₃/2, and S/J(χ,χ) is a root of unity in ℚ(i) whose cube
is a fourth root of unity, so it is itself a fourth root of unity.

### 3.5 Plane sections and Rodgers' construction

For an affine line ℓ = v₀ + Fd of Π, every point is non-zero, and w = v₀/d ∉ F because otherwise
Tr(v₀) = wTr(d) = 0; so the polynomial $f_w$(t) = $\Pi _k$ (t + $w^{q^k}$) is a monic irreducible cubic, and
Theorem C applies to every line. The four real projections of (1 − i)υJ(χ,χ) give the four values of
Theorem B's first part. For p ≡ 3 (mod 4), p is inert in ℤ[i], so J(χ,χ) = υ$p^e$ with υ⁴ = 1, and the
intersection numbers are (q ± $p^e$)/2; the incidence count then gives |K| = (q² ± q)/2 and rules out a
single intersection number. For p ≡ 1 (mod 4), J(χ,χ) = (−1)^{f−1}$\pi ^f$ with π a Gaussian prime above p,
and $\pi ^f$ is not a unit times a rational integer, so ab ≠ 0 and neither (a + b)² nor (a − b)² equals q.

The Klein correspondence used in Theorem D is the Plücker map followed by ∧²(E ⊕ F) ≅ (E ⊗ F) ⊕ ∧²E →
E ⊕ E, sending the line spanned by (a, α), (b, β) to ⟨(αb − βa, a × b)⟩ with a × b = $a^{q^2}$$b^q$ − $a^q$
$b^{q^2}$. Two lines meet if and only if their images are orthogonal, because Tr(c (a × b)) = det(c, a, b)
is a non-zero alternating trilinear form and the Laplace expansion identifies B with the 4 × 4
determinant of the four spanning vectors. Counting the lines through ⟨(v, 1)⟩ and reducing to v = 1 by
d = vw, inverting x = 1/w, and applying Theorem C to f(c) = N(c + $x_t$) with λ = 1 + $t^{q-1}$ and
u = ι$t^{(q^2-1)/2}$ gives U(1) = −(q + 1)J(χ,χ) and hence the formula of Theorem D.

## 4. Verification

### 4.1 What was computed

The computational support archive `paperB_support.zip` contains the field routines, the CP-SAT
enumerations, the direct counters and the logs. The table records the runs reported in the supplement;
the rows marked N were run for this version and are the ones this paper relies on for its
new claims.

| run | what | input | result |
|---|---|---|---|
| S1 | CP-SAT enumeration of tight unions of 2(q+1) generic H-orbits | q ∈ {5, 9, 13, 17, 25, 29, 37, 49} | exactly four solutions each, all equal to some $M_A$ (supplement §3.1–3.2) |
| S2 | independent tight-set check of the stored solutions | q = 13 at all 31 110 points; q = 25, 37, 49 at orbit representatives | no failure (supplement §3.3) |
| S3 | Theorem A from the formula alone, one point per H-orbit | q ∈ {9, 13, 17, 25, 37} | all correct; 2 s (q = 13) to 707 s (q = 37) (supplement §3.5) |
| S4 | Theorem A at random points | q = 61, 73 (six points), 81, 97 (two points) | all correct (supplement §3.5) |
| S5 | Lemma 2.1, Lemma 3.1, Lemma 3.2, Proposition 3.5, Lemma 3.4 | 5–13 fields, q ≤ 121 | no violation (supplement §3.6) |
| S6 | Lemma 3.6 and Theorem C, exact formula | all irreducible cubics, q ∈ {5, …, 81}; 13 fields for Lemma 3.6 | deviation 0 (supplement §4) |
| S7 | direct line counts for $K_S$ | q = 49, 121, 361, 529, 289 | two values for adjacent A, four for q = 289 (Table 1) |
| S8 | Theorem D against direct counts | q ∈ {5, …, 121}, all four A | deviation 0 (supplement §6) |
| **N1** | **CP-SAT enumeration at q = 41** (new) | q = 41 | **exactly four solutions, all $M_A$; OPTIMAL in 49.1 s** |
| **N2** | **independent re-implementation of Theorem A** (new) | q = 13, all 31 110 points | **PASS for all four A** (§4.2) |
| **N3** | **Lean 4 development** (new) | §4.3 | **builds, 12 theorems, three standard axioms** |
| **N4** | **independent re-implementation at q = 25** (new) | all 407 526 points of Q⁺(5, 25), four A | **PASS, 0 failures** (§4.2) |
| **N5** | **sign function against κ at q = 25** (new) | all 650 pairs and 2 600 triples of PG(T₀) | **PASS, pointwise** (§4.2) |
| **N6** | **Lemma 3.6 recomputed in ℂ** (new) | all λ, q ∈ {5, 13, 17, 25, 37, 49} | **deviation 0**, including λ = 0, 1 (§4.2) |
| **N7** | **blind re-derivation** of the sign identity and Lemma 3.6 (new) | model that had not seen the draft | **both re-derived independently** (§4.2) |
| **N8** | **Lemma 2.1 (Salié) re-derived** by code written from scratch (new) | 13 fields: $F_p$, p ≤ 17; $F_{p^2}$, $F_{p^3}$, p = 3, 5, 7, 13 | **identity holds to $3\cdot10^{-48}$**, incl. b = 0 and a = −1 (§4.5) |
| **N9** | **Weil input of §3.4 checked** (new) | every monic irreducible cubic at q = 5, 13, 17 (40, 728, 1 632) and 20 at q = 29 | **degree-2 factors, all roots of modulus $\sqrt{q}$, functional equation exact** (§4.5) |

N1 closes a gap in the earlier draft, which said "for q ≤ 49" while the enumeration had been run only
for q ∈ {5, 9, 13, 17, 25, 29, 37, 49}; the prime 41 (≡ 5 mod 12) was missing. With N1 the statement
"for q ≤ 49" is literally true.

### 4.2 Independent re-implementations at q = 13 and q = 25

The check `checks/independent_tight.py` was written from scratch for this version, sharing no code with
the support archive: its own field arithmetic in E = $F_q$[t]/(t³ − c), its own discrete logarithms,
characters, projective enumeration, and its own implementation of Definition 2.2. For q = 13 it
enumerates all 402 234 points of PG(5, 13), keeps the 31 110 points of Q⁺(5, 13), builds each of the
four sets $M_A$ from the definition, and verifies

  |$R^\perp$ ∩ $M_A$| = x(q + 1) + q²[R ∈ $M_A$]

at **every** point R of the quadric. Result: |$M_A$| = 15 372 = 84·183 for each A, and zero failures for
each of the four A. The ε-fibres on PG(T₀) come out as {7, 7}, matching the fibre-size remark of §3.3. The script also
reproduces the κ-cocycle solution of Lemma 3.2 and agrees with the explicit formula of Definition 2.2
on all 14 points of PG(T₀) — not merely up to a global sign.

q = 13 is the smallest q ≡ 1 (mod 12). The same identity was then checked at the next such field,
q = 25, by a second implementation written from scratch (`checks/independent_q25.py`): its own
arithmetic in $F_{25}$ and in E = $F_{25}$[t]/(t³ − c), its own quartic character and discrete
logarithms, its own chart-wise enumeration of Q⁺(5, 25) (651 projective classes of X, 625 solutions of
Tr(XY) = 0 in Y for each, and the plane X = 0), and its own evaluation of the bilinear form. At all
407 526 points and for each of the four A: |$M_A$| = 203 112 = 312·651 and zero failures (292 s on 16
cores). The ε-fibres on PG(T₀) are {18, 8} here.

Two of the prose steps were checked the same way at q = 25. For the sign function, ε(P)ε(R) = κ(P, R)
holds at all 650 ordered pairs of distinct points of PG(T₀) — pointwise, not up to a global sign — every
admissible y (all q − 1 square classes of F*ZW) gives the same value of κ, and the cocycle identity
holds on all 2 600 triples (`checks/sign_function_check.py`, which also reproduces the q = 13 case).
For the quartic Legendre sum, H(λ) = J(χ, χ)$\sum_{u^2=\lambda} \varphi(1-u)$ was recomputed with
complex-valued characters for every λ ∈ $F_q$ at q = 5, 13, 17, 25, 37, 49, with zero deviations,
including the edge cases λ = 0 and λ = 1.

Finally, both steps were re-derived blind: a model of a family different from the three reviewers,
given the definitions only and no statement of the proof, re-derived ε(P)ε(R) = κ(P, R) in all four
parts by a route different from §3.2 — reducing the product to $\varphi_E$(2Tr(zw)AA′) and exhibiting
2Tr(zw)AA′ = −κ² as a square, where §3.2 uses the quartic form G and the tangent-line Lemma 3.4 — and
re-derived Lemma 3.6 by Mellin transforms as in §3.4. Its two algebraic identities were checked here at
q = 13, 25, 37 (200 random pairs each, no failure). Its derivation of Theorem C's sign agrees with ours;
the one discrepancy it raised, a cubed character factor, does not survive checking, since all 40
irreducible cubics over $F_5$ satisfy the uncubed form for both square roots u of λ.

These are independent instruments, not a proof: they check the theorem at one new case and the two
analytic steps at one further field, and §4.4 says what none of them touches; the two steps that carry
the paper are checked separately in §4.5.

### 4.3 What was proved in Lean

The development is `PaperB/Defs.lean`, `PaperB/Eps.lean`, `PaperB/Counts.lean` (206 lines including the
root module), built with Lean 4.33.1 and Mathlib `0df444a360` at pin `b7adb24`.

| gate | result |
|---|---|
| `lake build` (default target) | 8710 jobs, exit 0, all three modules in the target |
| axioms of each of the 12 theorems | all on `propext`, `Classical.choice`, `Quot.sound` |
| `sorry` / `admit` / `native_decide` in `PaperB/` | none |
| declarations / lines | 7 definitions + 12 theorems / 206 |

The twelve theorems are: the indicator identity 1_A(u) = 1/2 + 2Re(cu) over the four fourth roots of
unity (`ind4_eq`); the assembly identity of Theorem A, (q³ − q² + 1)/2 + 2q³Re(cu) = −x + q³[v ∈ D]
(`assembly`); the parameter facts 2x = q² − 1 (`two_x`), the size count |$M_A$| = x(q² + q + 1)
(`size_div`) and (q² + 1)(q + 1) + q² = 1 + q(q + 1)² (`mean_consistency`); the counting identities
behind the two non-generic cases and the two tightness values (`card_Q`, `axis_transform`,
`tight_values`, `mean_of_tight`); and the algebra of Lemma 3.3 — 1 + $t^{q-1}$ + $t^{q^2-1}$ = 0
(`trace_zero_pow`), (ιρ)² = 1 + $t^{q-1}$ (`iotarho_sq`), and 1 ± ιρ ≠ 0 (`one_add_ne_zero`).

What this is: the arithmetic skeleton that the end of Theorem A's proof and the sign-function lemma
consume, checked by the kernel. What it is not: the analytic core. The Salié evaluation (Lemma 2.1), the
conic and tangent-line lemmas (3.1, 3.4), the identification Proposition 3.5, the Weil input of
Theorem C, the Klein correspondence and Theorem D's count are *not* formalised, and §6 says so again.
§4.3 of `VERIFICATION.md` gives the same list with declarations and line numbers.

### 4.4 What the verification does not support

No classification is claimed, and none is machine-checked. The uniqueness statement of the uniqueness remark of §3.3 (no
other tight union of 2(q + 1) generic H-orbits) is a computer result for the listed q only, produced by
CP-SAT; it is not a proof, and it is not formalised. The comparison of $M_A$ with the classes of
[FMX 2015] is computational and only for q ≤ 29. Sampling — the runs at q = 61, 73, 81, 97 — does not
establish tightness for those q; the proof of Theorem A does, and those runs are consistency evidence
only. The four witness counts of Theorem D at q = 25 come from the formula and from an independent
direct count, not from a classification. The Lean development verifies no computation.

### 4.5 The analytic inputs: Lemma 2.1 and the Weil step

Two steps carry the proof and have no Lean formalisation: the Salié evaluation (Lemma 2.1) and the Weil
input of §3.4. Both were checked for this version by `checks/salie_weil_check.py`, code written from
scratch that shares nothing with the support archive — its own polynomial arithmetic over $F_p$, its own
irreducible polynomials, discrete logarithms, absolute traces and additive characters, and its own
L-polynomial bookkeeping. (The support archive had already checked Lemma 2.1 at 5–13 fields, row S5; N8
is a second, independent instrument, and the Weil step, N9, had not been checked anywhere.)

**Lemma 2.1.** With $e_K$(z) = exp(2πi Tr(z)/p) and φ the quadratic character, both sides were evaluated
in 50-digit arithmetic over $F_p$ for p = 3, 5, 7, 11, 13, 17 and over $F_{p^2}$ and $F_{p^3}$ for
p = 3, 5, 7, 13 — the last being E = $F_{13^3}$ of §3, of order 2 197 — at 23 arbitrary pairs (a, b) and
at the degenerate b = 0 and a = −1. The largest discrepancy anywhere is $2.8\cdot10^{-48}$ (all other
fields below $3.5\cdot10^{-49}$), so the identity holds exactly in every case, and it is the sign
convention e(2y), not e(−2y), that does. The Gauss-sum identity $G(\varphi)^2$ = φ(−1)Q was checked in
the same run.

**The Weil input.** For every monic irreducible cubic f over $F_5$, $F_{13}$ and $F_{17}$ (40, 728 and
1 632 polynomials) and 20 such cubics over $F_{29}$, the sums $S_n^{(j)} = \sum_x \chi^j(N f(x))$ were
computed exactly as Gaussian integers for n = 1, 2, 3 (and n ≤ 6 at q = 5). In every case:

(i) each $S_n^{(j)}$ obeys the recursion of a degree-2 L-polynomial,
$p_n = s_j\,p_{n-1} - c_j\,p_{n-2}$, with |$c_j$| = q exactly, so both roots have absolute value
$\sqrt{q}$ — this is the Riemann-hypothesis step;

(ii) the product L₁L₂L₃ has degree 6, all six roots of modulus $\sqrt{q}$, and satisfies the functional
equation $a_k = q^{k-3}a_{6-k}$ exactly;

(iii) |$S_3$| = $2q^{3/2}$ and $S^3 = -S_3/2$ hold exactly, so the deduction of §3.4 is consistent with
the computed sums at every f.

Independently of character sums, the numerator was rebuilt from the point counts of y⁴ = f(x) over
$F_{5^n}$ for n ≤ 6 and all 40 cubics: degree 6, all roots of modulus $\sqrt{5}$, functional equation
exact.

What this does not do: it checks finitely many fields, not the identity in general, and it checks the
L-polynomial structure, not the genus computation or the Riemann–Hurwitz count that produce it. Exact
agreement to $3\cdot10^{-48}$ over 13 fields is evidence for a polynomial identity in q, not a proof;
§4.3 and §5 still say that the analytic core is not formalised, and a blind derivation is not a referee.

## 5. Prior art

The record below is the scout of 2026-12-03, run before any Lean work on this paper; the full table
with per-claim verdicts and exact quotations is `SCOUT.md`.

*Engines and queries.* The arXiv API: `all:"Cameron-Liebler" AND all:"q^2-1"` (7 records, newest
2020); `all:"Cameron-Liebler"` (33 records, newest 2026-08, on the Pauli group; the newest
finite-geometry one is 2025-03, on Cameron–Liebler *sets of generators*); `all:"tight sets" AND
all:"quadric"` (2 records); `all:"two-intersection sets"` (10 records, newest 2024, on scattered
subspaces); `au:"Cossidente"` (22 records, no Cameron–Liebler paper after 2018). zbMATH Open, 51
records for "Cameron-Liebler" and 9 for "two-intersection set", with every 2024–2026 item screened.
Hexagon (hexagonmath.org), searched for "Liebler", "Cameron", "two-intersection", "Klein quadric":
no work. Ihringer's survey downloaded and read in full text. General web search for the exact
congruence phrase.

*The competitors.* [FMX 2015] arXiv:1406.6526: "a new infinite family of Cameron–Liebler line classes
with parameter x = (q² − 1)/2 for q ≡ 5 or 9 (mod 12)". [DDMR 2016] arXiv:1409.5634: "a new infinite
family of (q² − 1)/2-tight sets in the hyperbolic quadrics Q⁺(5, q), for q ≡ 5 or 9 mod 12", and, in
§1, the standing hypothesis "q ≢ 1 mod 3 and q ≡ 1 mod 4". [Ihringer 2025], §5.1.6: "This family
requires q ≡ 5 (mod 12) or q ≡ 9 (mod 12) and has x = (q² − 1)/2." Both [FMX 2015] and [DDMR 2016]
construct the affine two-intersection sets only in characteristic 3: "in the case where q is an even
power of 3, we construct the first infinite family of affine two-intersection sets in AG(2, q)"
[FMX 2015], and "a set of type (½(3^{2e} − 3^e), ½(3^{2e} + 3^e)) in the affine plane AG(2, 3^{2e})"
[DDMR 2016]. Cossidente–Pavese [2018] give x = (q² + 1)/2 for q ≡ 1 (mod 4) — a different parameter.

*Verdicts.* The existence of the classes for q ≡ 1 (mod 12) is `NONE-FOUND`; the same for the affine
sets outside characteristic 3. The evaluation technique of Theorem C is `EXISTS-PARTIAL`: Jacobsthal
sums of cubic polynomials are classical (Berndt–Evans–Williams, *Gauss and Jacobi Sums*, ch. on
Jacobsthal sums; the 1982 "Resolution of ambiguities in the evaluation of cubic and quartic Jacobsthal
sums" and its successors), and the paper does not claim it. Theorem D's identification is
`NONE-FOUND`.

*What may be claimed.* First Cameron–Liebler line classes with parameter (q² − 1)/2 for q ≡ 1 (mod 12),
that is, the first at this parameter that do not require q ≢ 1 (mod 3); first infinite family of affine
two-intersection sets of odd order outside characteristic 3; a uniform construction and proof valid for
all q ≡ 1 (mod 4), which specialises to a new proof of the [FMX 2015]/[DDMR 2016] classes in their
range. *What may not be claimed*: priority for the evaluation technique of Theorem C or for the fact
that |Σχ(f)| = √q; inequivalence to the [FMX 2015] classes outside q ≤ 29; uniqueness beyond the
computed range; any classification.

*Limits of this search.* Berndt–Evans–Williams was not consulted on this machine — its Jacobsthal-sum
chapter is the one place where Theorem C could turn out to be an instance of a printed formula, which is
why the paper presents it as a tool. Greene's hypergeometric transformations (the draft's remark on Greene's transformations)
were not checked. MathSciNet was not searched; zbMATH is the substitute. No conference proceedings were
searched beyond web hits. The claim is a 2026-12-03 snapshot and a specialist should confirm it before
submission.

## 6. What is not claimed

Theorem A is not a classification, and the parameter is not shown to be the only possible one. The four
sets $M_A$ are shown to be the only tight unions of 2(q + 1) generic H-orbits only for the q enumerated by
CP-SAT — a computer result, not a proof.

The classes of Theorem A are not shown to be inequivalent to those of [FMX 2015] and [DDMR 2016] in
their common range q ≡ 5, 9 (mod 12); the comparison is computational and only for q ≤ 29, where the two
descriptions coincide as unions of orbits. In particular no priority claim is made about those classes.

Theorem B's "if and only if" is a statement about the specific sets $K_S$ with A adjacent and about the
type ((q − √q)/2, (q + √q)/2); it is not a classification of affine two-intersection sets, and it does
not assert that no other construction exists for p ≡ 1 (mod 4).

Theorem C is presented as a tool. Sums of this shape have a classical literature, and the paper claims
novelty only for the explicit form used in Theorems B and D. The interpretation in the remark on the isotrivial interpretation (the
χ-part of the Jacobian being isotrivial) is not used anywhere and is not proved.

Nothing in this paper is machine-checked beyond the twelve arithmetic statements of §4.3. The
Salié evaluation, the conic identities, Proposition 3.5, the Weil input, the Klein correspondence and
Theorem D's count depend on the prose of §3, on the computations of §4.1 and on the independent
re-implementation of §4.2.

## 7. Acknowledgements and use of AI

A large-language-model AI assistant was used to write the Lean proofs and the Python checking scripts,
to run the prior-art searches, the numerical checks and the verification battery, and to draft this
paper. The research idea, the choice of problem and the direction of the work were the author's, and
the assistant worked under the author's direction throughout. The author reviewed the paper, checked each
numbered statement against its informal counterpart by hand, and takes responsibility for all content.
Every formalised statement is checked by the Lean kernel; where a
numbered result has no Lean formalisation, the paper says so in its verification section. The Lean
kernel checked the twelve arithmetic statements listed in §4.3. Theorems A–D, Lemmas 2.1, 3.1, 3.2, 3.4, 3.6, 3.8, Theorem 3.9, Proposition 3.5 and Corollary 3.10 rest on the prose arguments of §§2–3 and on the
computations of §4.1; none of them has a Lean proof. Parts of the checking were done by a different
model from the one that wrote the proofs.

## References

* B. C. Berndt, R. J. Evans, K. S. Williams, *Gauss and Jacobi Sums*, Wiley, 1998.
* A. A. Bruen, K. Drudge, *The construction of Cameron–Liebler line classes in PG(3, q)*, Finite Fields
  Appl. 5 (1999) 35–45.
* P. J. Cameron, R. A. Liebler, *Tactical decompositions and orbits of projective groups*, Linear
  Algebra Appl. 46 (1982) 91–102.
* A. Cossidente, F. Pavese, *Cameron–Liebler line classes of PG(3, q) admitting PGL(2, q)*,
  arXiv:1807.09118 (2018).
* J. De Beule, J. Demeyer, K. Metsch, M. Rodgers, *A new family of tight sets in Q⁺(5, q)*, Des. Codes
  Cryptogr. (2016); arXiv:1409.5634.
* K. Drudge, *On a conjecture of Cameron and Liebler*, European J. Combin. 20 (1999) 263–269.
* T. Feng, K. Momihara, Q. Xiang, *Cameron–Liebler line classes with parameter x = (q² − 1)/2*,
  J. Combin. Theory Ser. A 133 (2015) 307–338.
* T. Feng, K. Momihara, M. Rodgers, Q. Xiang, H. Zou, *Cameron–Liebler line classes with parameter
  x = (q + 1)²/3*, Adv. Math. 385 (2021) 107780.
* J. Greene, *Hypergeometric functions over finite fields*, Trans. Amer. Math. Soc. 301 (1987) 77–101.
* F. Ihringer, *A survey of Cameron–Liebler sets and low degree Boolean functions in Grassmann graphs*,
  arXiv:2411.16288v2 (4 June 2025).
* K. Ireland, M. Rosen, *A Classical Introduction to Modern Number Theory*, 2nd ed., Springer, 1990.
* R. Lidl, H. Niederreiter, *Finite Fields*, 2nd ed., Cambridge University Press, 1997.
* T. Penttila, *Cameron–Liebler line classes in PG(3, q)*, Geom. Dedicata 37 (1991) 245–252.
* M. Rodgers, *Cameron–Liebler line classes*, Des. Codes Cryptogr. 68 (2013) 33–37.
* H. Salié, *Zur Abschätzung der Fourierkoeffizienten ganzer Modulformen*, Math. Z. 36 (1933)
  263–278.
* M. Rodgers, *Cameron–Liebler line classes (extended version)*, arXiv:2006.16352 (2020).
* M. Rosen, *Number Theory in Function Fields*, GTM 210, Springer, 2002.
* W. M. Schmidt, *Equations over Finite Fields: An Elementary Approach*, 2nd ed., Kendrick Press, 2004.
* M. Tallini Scafati, *I k-insiemi di tipo (m, n) di uno spazio affine $A_{r,q}$*, Rend. Mat. (7) 1
  (1981) 63–80.
* A. Weil, *On some exponential sums*, Proc. Nat. Acad. Sci. U.S.A. 34 (1948) 204–207.
* The Mathlib Community, *The Lean mathematical library*, commit `0df444a360`.
