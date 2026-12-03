## Part 1

**Notation.** Write g(·) for Gauss sums, ε for the trivial character with ε(0)=0, and J(a,b)=Σ_x a(x)b(1−x). Note that −4=(1+i)⁴ with i²=−1 in F_q, so χ(−4)=1, χ(−1)=±1 and φ(−1)=1. Also χ(4)=φ(2).

**Special values.**

- H(0)=Σ_{x≠0} φ(x)χ(x−1)=χ(−1)J(φ,χ). Since J(χ,χ)=χ̄(4)J(χ,φ), this equals χ(−4)J(χ,χ)=J(χ,χ).
- H(1)=Σχ(x)φ(x−1)=J(χ,φ)=φ(2)J(χ,χ).

Both agree with the formula. For λ=0 the only root is u=0, giving φ(1)=1. For λ=1 the roots are u=±1, giving φ(0)+φ(2)=φ(2).

**Mellin transform of H.** Let ψ be any multiplicative character, with ψ(0)=0. For x≠0 substitute λ=xt:

Σ_{λ≠0} ψ(λ)H(λ) = Σ_x χ(x(x−1)) Σ_λ χ(x−λ)ψ(λ) = J(ψ,χ) Σ_x χ²ψ(x)χ(x−1) = χ(−1) J(ψ,χ) J(φψ,χ).

**Mellin transform of the right-hand side R(λ).** For λ≠0,

Σ_{λ≠0} ψ(λ)R(λ) = J(χ,χ) Σ_{u≠0} ψ(u²)φ(1−u) = J(χ,χ) J(ψ²,φ).

**Generic ψ**, i.e. ψ∉{ε,φ,χ,χ̄}. Here every character involved is nontrivial, so J(a,b)=g(a)g(b)/g(ab). Then

- LHS = χ(−1) g(χ)² g(ψ)g(φψ) / (g(ψχ)g(ψχ̄)),
- RHS = g(χ)² g(ψ²)/g(ψ²φ).

Hasse–Davenport gives g(ψ)g(φψ)=ψ̄(4)g(ψ²)g(φ). Applied to ψχ, where (ψχ)²=ψ²φ and φχ=χ̄, it gives g(ψχ)g(ψχ̄)=ψ̄χ̄(4)g(ψ²φ)g(φ). The ratio of these two identities is χ(4)g(ψ²)/g(ψ²φ), so LHS/RHS = χ(−1)χ(4)=χ(−4)=1.

**The four exceptional ψ.** Use J(ε,θ)=−1 for nontrivial θ, J(θ,θ̄)=−θ(−1), and J(χ,φ)=χ(4)J(χ,χ). In each case both sides equal −J(χ,χ):

- ψ=ε: LHS = −χ(−1)χ(4)J(χ,χ) = −J(χ,χ). RHS = J(χ,χ)J(ε,φ) = −J(χ,χ).
- ψ=φ: LHS = χ(−1)J(φ,χ)J(ε,χ) = −J(χ,χ). RHS: ψ²=ε, so −J(χ,χ).
- ψ=χ: LHS = χ(−1)J(χ,χ)J(χ̄,χ) = −J(χ,χ). RHS = J(χ,χ)J(φ,φ) = −J(χ,χ).
- ψ=χ̄: LHS = χ(−1)J(χ̄,χ)J(χ,χ) = −J(χ,χ). RHS = J(χ,χ)J(φ,φ) = −J(χ,χ).

All Mellin coefficients on F_q^* agree, so H=R on F_q^*. Together with λ=0 this proves the formula for every λ. ∎

**Zeros.** Let λ≠0,1. If λ is a nonsquare, H(λ)=0. If λ=u², then φ(1−u)φ(1+u)=φ(1−λ)≠0, and |J|=√q≠0. So H(λ)=0 exactly when φ(1−λ)=−1. When λ is a square and 1−λ is a square, H(λ)=2φ(1−u)J≠0.

**Check at q=5.** Take χ(2)=i, so χ(3)=−i and χ(4)=−1. Then J=−1−2i.

- H(0)=−1−2i=J.
- H(1)=1+2i=φ(2)J=−J.
- H(2)=H(3)=0, since 2 and 3 are nonsquares.
- H(4)=χ(1)+χ(−1)=0. Here λ=4 is a square (u=2,3) but 1−λ=2 is a nonsquare, as predicted.

## Part 2

**Shape of S_n.** Since χ(N f(x))=χ_n(f(x)), where χ_n=χ∘N is the quartic character of F_{q^n}, we have S_n=Σχ_n(f(x)). It is the χ-isotypic part of the point count of y⁴=f. Explicitly,

#C_aff(F_{q^n}) = q^n + S_n + Σφ_n(f(x)) + S̄_n.

The curve y⁴=f is geometrically irreducible because f is squarefree. It is totally ramified over the 3 roots and over ∞, since deg f=3 is prime to 4. Riemann–Hurwitz gives 2g−2=−8+12, so g=3.

The L-function L(T)=exp(ΣS_nT^n/n) of the nontrivial character χ∘f on A¹ is a polynomial of degree (#ramified geometric points) − 2 = 4−2 = 2. It is pure of weight 1, because the inertia at ∞ is nontrivial and so H¹_c=H¹. Hence

S_n = −(α₁ⁿ+α₂ⁿ), |α_j| = q^{1/2}, deg L = exactly 2.

**S₃ via Part 1 over E.** Over E, f=(x−r₁)(x−r₂)(x−r₃). Substitute x=r₁+d₁t with d₁=r₂−r₁ and λ=(r₃−r₁)/(r₂−r₁). Then

S₃ = χ_E(d₁)³ H_E(λ).

Part 1 applies over E, since q³≡1 mod 4 and χ_E is the quartic character of E. Hasse–Davenport gives J_E(χ_E,χ_E)=J³. So

S₃ = χ_E(d₁)³ J³ Σ_{u²=λ, u∈E} φ_E(1−u).

Let σ be Frobenius, with r₁→r₂→r₃→r₁, and put d₂=σd₁, d₃=σd₂, so d₁+d₂+d₃=0. Then:

- N(λ)=N(−d₃/d₁)=N(−1)=−1, so φ_E(λ)=φ(−1)=1 and λ is a square in E.
- 1−λ=−d₂/d₁, so φ_E(1−λ)=1, and therefore φ_E(1−u)=φ_E(1+u).

**Result:** S₃ = 2 φ_E(1+u) χ_E(r₂−r₁)³ J(χ,χ)³, where u∈E and u²=(r₃−r₁)/(r₂−r₁).

### C1

**C1 is true only in corrected form.** Two things in the statement need changing.

1. The factor is χ_E(r₂−r₁)³=χ_E(r₂−r₁)^{-1}, not χ_E(r₂−r₁). The ratio is χ_E(d₁)²=φ_E(d₁)=φ(δ), where δ=d₁d₂d₃∈F_q and δ²=disc(f). This is a sign that can be −1, so the uncubed formula is off by φ(δ) for the natural u.
2. The natural u lies in E, not F_q. We have λ∈F_q only if λ=σλ, which forces d₃/d₁=d₁/d₂=d₂/d₃=ρ with ρ a primitive cube root of unity in F_q. That is a special situation (e.g. x³−a with q≡1 mod 3). In general λ∉F_q, so u∉F_q. A "suitable u∈F_q" could always be chosen to fix the sign, but then it is not attached to f.

Numerical check at q=5 with f=x³+x+1: S₁=2−i and S₃=−4+22i=2i·J³, since J³=11+2i. This is consistent with the corrected form, but I did not compute φ_E(1+u) there.

### C2 and C3

From the S₃ formula, |S₃|=2q^{3/2}. Since S₃=−(α₁³+α₂³) with |α_j|=√q, equality in the triangle inequality forces α₁³=α₂³. So α₂=ζα₁ with ζ³=1.

**Excluding ζ=1.** Suppose ζ=1. Then S=−2α₁ with α₁ an algebraic integer, and S∈Z[i], so α₁∈Z[i] and S∈2Z[i]. But f has no root in F_q, so χ(f(x))≠0 for all x. Writing S=a+bi, we get a+b≡q≡1 mod 2, so S∉2Z[i]. This is a contradiction, so ζ is a primitive cube root of unity and 1+ζ=−ζ², a root of unity.

**C2 is true.** S=−(1+ζ)α, so S³=−(1+ζ)³α³=α³. Also S₃=−2α³. Hence S³=−S₃/2. As a check, S₃=S³−3pS with p=α₁α₂, and S²=ζα²=p.

At q=5, S³=(2−i)³=2−11i and −2S³=−4+22i=S₃ ✓.

**C3 is true.** The relation S₃=−2α³ gives α³=−φ_E(1+u)χ_E(d₁)³J³, so (α/J)³ is a root of unity. Since |α|=|J|, α/J is a root of unity, and hence so is S/J=−(1+ζ)α/J. But S/J∈Q(i), and the only roots of unity in Q(i) are ±1, ±i. So S/J∈{±1,±i}.

Numerical check at q=5:

- f=x³+x+1 gives S=2−i=iJ.
- f=x³+x²+1 gives S=2−i=iJ.
- f=x³+2x+1 gives S=−1−2i=J.

### Status

C2 and C3 are established. Their proofs rest on:

- Weil purity |α_j|=√q (cited, not reproved);
- Hasse–Davenport for J_E=J³;
- the Part 1 formula over E.

C1 is established only in the corrected form above. Nothing in the argument is heuristic. The one thing I did not determine is the actual value of the sign φ_E(1+u), nor how it relates to φ(δ).