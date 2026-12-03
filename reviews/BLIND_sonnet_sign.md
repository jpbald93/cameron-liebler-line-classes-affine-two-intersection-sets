**Result.** All four parts hold. No field-size condition, Gauss sum or point count is needed beyond q ≡ 1 (mod 4) and q ≥ 5, so that PG(T₀) has at least 3 points.

**Notation and basic facts.** For x ∈ E write x₀ = x, x₁ = x^q, x₂ = x^{q²}. Then Tr x = x₀+x₁+x₂ and N x = x₀x₁x₂. For t ∈ T₀ this gives t₀+t₁+t₂ = 0.

- **(F1)** For x ∈ E*, phi_E(x) = phi(N x) is the quadratic character of E. It is multiplicative, and phi_E(x⁻¹) = phi_E(x).
- **(F2)** For c ∈ F_q*, phi_E(c) = phi(c³) = phi(c). So c is a square in E iff it is a square in F_q. In particular phi_E(−1) = 1 and phi_E(ι) = 1, since ι² = −1.
- **(F3)** For y ∈ E*, phi(N y) = phi_E(y). Also, for x ∈ F_q, phi_E(x) = phi(x).
- **(F4)** F_q* ∩ (E*)² = (F_q*)², and GF(q²) ∩ E = F_q.

## Part 1

Let s ∈ F_q*. Then ρ(st) = s^{(q²−1)/2} ρ(t). Since (q²−1)/2 = (q−1)·(q+1)/2 and s^{q−1} = 1, we get ρ(st) = ρ(t). Hence eps(⟨st⟩) = eps(⟨t⟩).

Now put ρ = ρ(t). Then ρ² = t^{q²−1} = t₂/t₀. Using t₀+t₂ = −t₁,

1 + ρ² = (t₀+t₂)/t₀ = −t₁/t₀ = −t^{q−1}.

This is nonzero. It is also a square in E, because −1 = ι² and q−1 is even.

The other square root of −1 is −ι. We have (1+ιρ)(1−ιρ) = 1+ρ², so phi_E(1+ιρ)·phi_E(1−ιρ) = phi_E(1+ρ²) = 1. Both factors are nonzero, so they are ±1 and equal. Hence eps(⟨t⟩) does not depend on the choice of ι and takes values in {±1}.

## Reduction used in Part 2: square representatives

Let Z ∈ T₀\{0}. If Z is a nonsquare in E, replace it by sZ with s a nonsquare in F_q. By (F2), sZ is a square in E, and the point ⟨Z⟩ is unchanged. So every point has a representative Z = z² with z ∈ E*, and Tr(z²) = 0.

For distinct points take Z = z² and W = w². Then z, w are F_q-independent: if w = sz with s ∈ F_q, then W = s²Z, so the points would coincide.

## Part 2(a)

**Existence of y.** Take Z = z², W = w² as above. Then y = zw satisfies y² = 1·ZW, so a suitable y exists.

**Independence of y.** Suppose y′² = c′ZW and y² = cZW. Then λ = y′/y satisfies λ² = c′/c ∈ F_q*. If λ ∉ F_q, then λ ∈ GF(q²)\F_q, which contradicts (F4). So λ ∈ F_q*. Hence N(y′)Tr(y′) = λ⁴ N(y)Tr(y), and phi gives the same value.

**Independence of representatives.** If Z is replaced by sZ with s ∈ F_q*, then y² = (c/s)(sZ)W, so the same y works. The same holds for W.

**Nonvanishing.** Take the representatives Z = z², W = w². By the above, y = λzw with λ ∈ F_q*. Then Tr(y) = λ Tr(zw), which is nonzero by the Lemma below. Also N(y) ≠ 0. So kappa takes values in {±1}.

**Lemma: Tr(zw) ≠ 0.** The form Q(x) = Tr(x²) on E is a nondegenerate quadratic form on a 3-dimensional F_q-space. It is nondegenerate because (x,y) ↦ Tr(xy) is nondegenerate for the separable extension E/F_q, and q is odd. Its polar form is B(x,y) = 2Tr(xy). Suppose Tr(zw) = 0 with z, w independent and isotropic. Then ⟨z,w⟩ would be a totally isotropic plane, which is impossible since the Witt index of a nondegenerate ternary form is at most 1.

## Part 2(c)

(b) and (d) follow from (c), so (c) comes first.

**Step 1: rewrite eps.** With Z = z² we have ρ(Z) = (z²)^{(q²−1)/2} = z^{q²−1} = z₂/z₀. Put A_z = z₀ + ιz₂. Then 1 + ιρ(Z) = A_z/z. By (F1), eps(⟨Z⟩) = phi_E(z A_z). Similarly eps(⟨W⟩) = phi_E(w A_w). Write A = A_z and A′ = A_w. Then

eps(P) eps(R) = phi_E(zw) · phi_E(AA′).

**Step 2: rewrite kappa.** Take y = zw and c = 1. By (F3),

kappa = phi(2) phi(Tr y) phi(N y) = phi_E(2 · Tr(zw) · zw).

**Step 3: the ratio.** Multiply the two expressions. Since phi_E(zw)² = 1,

eps(P) eps(R) · kappa(P,R) = phi_E(2 Tr(zw) · A A′).

It remains to show that this equals 1.

**Step 4: a square identity on the conic.** Put B = z₀ − ιz₂ and B′ = w₀ − ιw₂.

- From Tr(z²) = 0 and ι² = −1: AB = z₀² + z₂² = −z₁². Likewise A′B′ = −w₁².
- Substitute z₀ = (A+B)/2, z₂ = (A−B)/(2ι), and the same for w. Then z₀w₀ + z₂w₂ = [(A+B)(A′+B′) − (A−B)(A′−B′)]/4 = (AB′+BA′)/2. Hence Tr(zw) = (AB′+BA′)/2 + z₁w₁.

Define κ = A w₁ − z₁ A′ ∈ E. Then

κ² = A²w₁² − 2AA′z₁w₁ + z₁²A′²
 = −AA′(AB′ + A′B + 2z₁w₁)
 = −2 Tr(zw) · AA′.

**Step 5: conclude.** We have 2Tr(zw)AA′ = −κ², and this is nonzero:

- Tr(zw) ≠ 0 by the Lemma.
- A ≠ 0 and A′ ≠ 0. Suppose z₀ = −ιz₂. Applying Frobenius gives z₁ = −ιz₀ and z₂ = −ιz₁. Then z₁ = −z₂, so z₂ = −ιz₁ = ιz₂, hence z₂ = 0 and z = 0, a contradiction.

So κ ≠ 0, and phi_E(2Tr(zw)AA′) = phi_E(−1) phi_E(κ²) = 1·1 = 1 by (F2).

Therefore eps(P) eps(R) = kappa(P,R) pointwise, with no residual global sign. ∎

## Part 2(b)

By (c) and eps = ±1,

kappa(P,R) kappa(R,U) kappa(U,P) = eps(P)eps(R) · eps(R)eps(U) · eps(U)eps(P) = 1.

## Part 2(d)

Let eps′(P) eps′(R) = kappa(P,R) = eps(P) eps(R) for all P ≠ R. Define δ = eps′ · eps, which is nonzero at every point, since eps′(P)eps′(R) = ±1.

Then δ(P)δ(R) = kappa(P,R)² = 1 for all P ≠ R. Take three distinct points P, R, U (there are q+1 ≥ 6). From δ(P)δ(R) = 1 = δ(P)δ(U) we get δ(R) = δ(U). Since P, R, U were arbitrary, δ is constant, equal to some d. Then d² = δ(P)δ(R) = 1, so d = ±1. Hence eps′ = ±eps.