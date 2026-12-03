1. **NIT — Lemma 2.1 (Salié sums): correct and complete.** The Fourier transform in \(b\) is \(Q\varphi_K(t)e_K(a/t)\) for \(t\ne0\) and zero for \(t=0\), on **both** sides. The sign from completing the square is canceled by the sign in \(G(\varphi_K)^2=\varphi_K(-1)Q\). The formula includes \(b=0\): both sides are then \(\varphi_K(a)G(\varphi_K)\). The only field hypotheses needed are odd characteristic and a nontrivial additive character. No fix.

2. **NIT — Lemmas 3.1–3.5: all five proofs are correct.**
   - **3.1:** The factor \(q-1\) converting vectors to points and the \(s=0\) term of the Fourier average are both present. Testing only nonzero *singular* vectors suffices for the stated definition of tightness.
   - **3.2:** The trace Gram determinant is a nonzero square: Frobenius fixes \(\det U\) because the row permutation is even, and nondegeneracy of the trace pairing gives \(\det U\ne0\). The tangent-line argument and the three-point determinant identity both follow. This works in characteristic \(3\) as well.
   - **3.3:** Existence of the square representative uses \(\varphi_E|_{F^*}=\varphi\); its projective uniqueness uses the **odd extension degree**, not coprimality of \(q-1\) and \(q^2+q+1\). The tangent argument excludes zero trace for distinct points. The triangle-product computation gives \(+1\), and the base-point construction proves both existence and uniqueness up to sign.
   - **3.4:** The trace-zero identity, nonvanishing of both factors, independence of the choice of \(\iota\), and invariance under \(F^*\)-rescaling are all proved. In particular, \(-t^{q-1}\) is a square since \(-1\) is a square and \(q-1\) is even.
   - **3.5:** Pullback to the parametrizing projective line turns each tangent factor into a scalar times a square. Descent of the square up to an \(F^*\)-scalar follows by factorization of the binary form over the perfect field \(F\). No rationality hypothesis on the individual tangent lines is missing.

3. **MINOR — Proposition 3.6 is correct; the “Equivalently” immediately following it is false as written.** In the proof, the line “it suffices to find a point \(P_0\) and a constant \(c_0\)” would not suffice for a *single* base point: it would leave the value at \(P_0\) undetermined. The proof does, however, perform the argument for an **arbitrary** base point, since every projective point admits a square representative. Comparing two such choices at a third point works. The four tangent factors and the nonvanishing off the base point are correctly verified.

   The actual error is the subsequent unqualified assertion
   > “\(\eps(\langle y^2/Z_0\rangle)=\eps(\langle Z_0\rangle)\varphi(2\N(y)\Tr(y))\).”

   Take \(y=Z_0\). The left side is a sign and the right side is zero. **Fix:** retain the bijection on the whole projective conic, but state the sign identity only for \(\langle y\rangle\ne\langle Z_0\rangle\). The proof of A correctly treats that exceptional point separately.

4. **NIT — Theorem A: the proof is complete and the parameter is correct.** The count gives \(|\mathcal M_A|=((q^2-1)/2)(q^2+q+1)\). At a generic singular vector the unweighted transform is \(q^3-q^2+1\). In the weighted transform, the ray \(F^*W\) contributes zero, not a Gauss-sum term. On each of the other \(q\) rays the factor \(\varphi_E(y_P)\varphi(2\Tr(y_P))\) is exactly the sign canceled by Proposition 3.6. Thus \(\Phi(v)=q^3u_v\). On the two axes \(\Phi(v)=0\) and the unweighted transform is \(1-q^2\). These are exactly the transforms required by Lemma 3.1. There is no appeal to the computations or to any of B–D.

5. **MINOR — Lemmas 4.1 and 4.2: correct evaluations; clarify the degenerate Legendre parameter.** Lemma 4.1 is correct, including the equality \(\chi(4)=\varphi(2)=\chi(-1)\) needed in 4.2. In 4.2 the Mellin transforms agree; the two exceptional characters \(\eta=\chi,\bar\chi\) have been handled, and the Gauss-sum calculation for the other characters is valid with the stated trivial-character convention.

   The sentence “\(H(\lambda)=0\) unless \(\lambda\) and \(1-\lambda\) are both squares” is ambiguous in a discussion of multiplicative square classes. In fact
   \[
   H(1)=J(\chi,\chi)\bigl(\varphi(0)+\varphi(2)\bigr)
       =\varphi(2)J(\chi,\chi)\ne0 .
   \]
   The displayed identity in the lemma is right even at \(1\). **Fix:** state the vanishing criterion for \(\lambda\ne1\), and give \(H(1)\) explicitly. Only nondegenerate parameters are used subsequently.

6. **MINOR — Proposition 4.4 (Weil) and Lemma 4.5: correct results; one justification in 4.4 is in the wrong order.** The offending line is
   > “By Riemann--Hurwitz, \(\mathcal C\) is geometrically irreducible of genus \(3\).”

   Riemann–Hurwitz is not the justification of geometric irreducibility. Over \(\overline F\), \(Y^4-f(x)\) is Eisenstein at any simple root of \(f\). Use that first; then the degree-four cover with four totally and tamely ramified places has genus three. The resultant sign in the rationality argument is correct, and the zeta numerator of degree six forces each of the three factors of degree at most two to have degree two. This establishes the claimed absolute values, not merely an upper bound for \(S_1\).

   **Lemma 4.5 is correct and complete.** Both ratios have norm \(-1\), hence are squares in \(E\); neither they nor \(1-\lambda\) introduce a degenerate Legendre parameter. The change of variables contributes \(\overline{\chi_E}(r_2-r_1)\), and degree-three Jacobi-sum lifting contributes \(J(\chi,\chi)^3\) with positive sign.

7. **NIT — Theorem C: correct, including the phase.** Equality at \(n=3\) gives equal **cubes** of the two eigenvalues, not yet distinct eigenvalues. The reduction modulo \(1+i\) legitimately excludes equal eigenvalues: equality would give \(-S/2\in\mathbb Z[i]\), whereas \(S\) is an odd sum of Gaussian units. For a primitive cube-root ratio one gets \(S^3=-S_3/2\). Finally \(S/J\) is in \(\mathbb Q(i)\) and its cube is a fourth root of unity, so it is itself a fourth root of unity. Cubing once more gives the stated \(\chi_E\), not its conjugate. The proof does not assume that a cube root is unique in \(F\) or \(E\). The abstract's extension from monic cubics to arbitrary irreducible cubics **for the unit-multiple conclusion** is harmless: multiply by the quartic character of the leading coefficient.

8. **NIT — Theorem 5.1, Theorem B and Corollary 5.2: correct as stated, in both directions.** Statement 5.1 is a theorem, not a lemma. For each affine line, \(v_0/d\notin F\) by the two trace conditions, so it has degree three. Theorem C therefore applies to a monic irreducible cubic on **every** line. The four real projections in 5.1 give containment in the stated list; there is no unjustified assertion that all four occur.
   - For \(p\equiv3\pmod4\), inertness in \(\mathbb Z[i]\) forces \(J\) to be a unit times \(p^e\). The incidence count gives precisely \((q^2\pm q)/2\) for the size. The parallel-class argument rules out a single intersection number, as required by the definition of type.
   - **Corollary 5.2 is correct for every \(f\ge1\)**, not just odd \(f\). Both quartic characters of \(\mathbb F_{p^f}\) are obtained by norm lift when \(p\equiv1\pmod4\). A power of one Gaussian prime above \(p\) has unequal valuations at the two primes above \(p\); it cannot be real or purely imaginary. Thus \(ab\ne0\), and **neither** \((a+b)^2\) nor \((a-b)^2\) equals \(q\). No argument about attainment of the four candidate values is needed.
   - Within the standing domain \(q\equiv1\pmod4\), the two cases exhaust the possibilities: if \(p\equiv3\pmod4\), the exponent must be even. The “if and only if” is proved for **adjacent unions and the specified type**. It is not a classification of arbitrary \(S\subseteq F^*\).

9. **NIT — Lemma 6.1 and the formula of Theorem D: correct and complete on the stated domain \(v\in E^*\).** In 6.1 the alternating volume form identifies \(\bigwedge^2 E\) with the second copy of \(E\) via the trace pairing; the determinant test is exactly the line-meeting test. In D, the substitution \(d=vw\) gives the factor \(\chi_E(v)\). After inversion, the map \(x\mapsto x-x^q\) has image \(T_0\) and kernel \(F\), including in characteristic three. The \(q\) projective points over \(\langle t\rangle\) are counted once each. Conjugation of the cubic sum is essential: it cancels \(\chi_E(t)\) and leaves \(U(1)=-(q+1)\overline J\). Norm surjectivity ensures both adjacent pairs occur in the semiprimitive case.

   **Consistency with B:** the two values in D count *lines through an affine point*, not *high-class points on a plane*. The high class off the exceptional loci is exactly a union of two adjacent norm cosets. Its section by \(\Tr(\alpha v)=1\) is \(\alpha^{-1}\mathcal K_{\N(\alpha)S}\), of size \((q^2\pm q)/2\) by B. As \(\alpha\) varies its norm can rotate through all four cosets. There is no count discrepancy.

10. **NIT — Load-bearing congruence claim: the removal of the gcd hypothesis is genuine.** In the new range \(\gcd(q-1,q^2+q+1)=3\). One cannot simply reuse a decomposition of \(E^*\) as the direct product of \(F^*\) and the norm-one group. The proof never does so. The two replacements to check are:
    1. \(\N(s)=s^3\) gives \(\varphi_E(s)=\varphi(s)\) and \(\chi_E(s)=\bar\chi(s)\). This uses exponentiation by three **on character values of order dividing four**, not bijectivity of cubing on \(F^*\).
    2. The map used to index rays in the Salié evaluation is **squaring modulo \(F^*\)**. The quotient \(E^*/F^*\) has odd order \(q^2+q+1\), whether or not that order is divisible by three. The conic and tangent calculations then account for all \(q+1\) rays.

    In particular, \(e\circ\Tr\) is nontrivial because the trace is surjective, and the Fourier proof of Lemma 2.1 over \(E\) involves only a quadratic completion. Neither \(q\) being a cube nor \(-3\) being a square produces an exceptional case. **Fix:** no change to the proof; these distinctions would make a better explanation of the advance than merely saying that the gcd never appears.

11. **MAJOR — Abstract/introduction, point classes: the all-points claim is false.** The lines are
    > “Finally, we count the lines of our classes through each point of \(\PG(3,q)\). For \(q=p^{2e}\) with \(p\equiv3\pmod 4\), the points fall into exactly two classes”.

    The two classes are on \(\PG(3,q)\setminus(\pi\cup\{P\})\). The count at \(P\) is zero. At **each point of \(\pi\)** the count is \(x=(q^2-1)/2\); the assertion that no class line *lies in* \(\pi\) does not give zero there. Indeed, at the point of direction \(d\), the affine lines are indexed by \(v\bmod Fd\), and \(v\mapsto d(v\times d)\) induces a bijection \(E/Fd\to T_0\). With \(X=d\) fixed, exactly half the nonzero products pass the test, by the size computation in A. In the semiprimitive case \(0,x,(q+1)(q-p^e)/2,(q+1)(q+p^e)/2\) are four distinct counts. **Fix:** restrict “exactly two” to the indicated affine points and add the count at infinity to D if “each point” is retained.

12. **MAJOR — Introduction, scope of the affine background theorem.** The assertion
    > “In \(\AG(2,q)\) with \(q\) odd such sets force \(q\) to be a square and \(\{m,n\}=\{(q\mp\sqrt q)/2\}\)”

    is false under the definition in the immediately preceding sentence. A singleton has type \((0,1)\) for every odd \(q\); its complement has type \((q-1,q)\). Both values occur. This also makes the unqualified historical assertion about the “only known infinite family” untenable literally. **Fix:** state the exact nontriviality and intersection-number hypotheses of the cited classification and restrict the historical discussion to the nontrivial type of interest. B does not depend on that classification.

13. **MAJOR — Remark 3.8, introduction and supplement: the reported exhaustive range omits \(q=41\).** Compare
    > “For \(q\le49\) the computer search also shows that the four sets \(\M_A\) are the only such unions”

    with
    > “for \(q\in\{5,9,13,17,25,29,37,49\}\).”

    The prime \(41\) is \(1\bmod4\) and is absent from both the enumeration and its reported checks. Remark 3.7's analytic uniqueness *within the sign ansatz* does not fill the gap: an arbitrary union of \(2(q+1)\) generic orbits need not be given by a sign function and one adjacent pair. **Fix:** replace “\(q\le49\)” throughout by the explicit list, or supply the missing enumeration. Keep the computational status. This affects the classification claim, not existence at \(q=41\).

14. **MAJOR — Historical priority and identification with earlier objects need different evidence.** The comparison with the \(5,9\bmod12\) range of the cited constructions makes sense, and A proves existence in the additional \(1\bmod12\) range. It does **not** establish bibliographic priority. The supplement itself says “a specialist should confirm it”; neither the two supplied documents nor a finite search of orbit unions certifies an up-to-date negative literature claim. Keep “to our knowledge,” give a checked literature cutoff and precise references, and distinguish an earlier *construction's hypotheses* from a previous *nonexistence result*. There is no such nonexistence conclusion here.

    Also distinguish existence from identification. The lines “the classes of [FMX15] are also unions of \(2(q+1)\) generic \(H\)-orbits” and “Their sets are the sets \(\K_S\) after the change of representatives \(v\mapsto v/\Tr(v)\)” do real work in the claims of coincidence. The former needs the action in the **same coordinates**; the latter needs the old membership test translated into the adjacent norm-coset test, not just a normalization to trace one. **Fix:** give the coordinate comparison or exact references proving it. Otherwise claim a construction with the same parameters, and state separately what was compared computationally. The unqualified “For \(p>3\) the affine sets are new” should be qualified and scoped to the positive case of B.

15. **MINOR — Computation and verification statement misreports what rests on computation.** The line
    > “Two statements rest on computation alone”

    omits, among others, the asserted nonexistence for \(q=25\) **over all \(S\)**, the binary-form exclusions for \(q=13,17\), the listed sign-fibre sizes, and the one-root cubic observations. The supplement actually marks the last of these **C**. Corollary 5.2 does not certify the all-\(S\) search, nor does 5.1 prove that all four values seen in a table row are attained. Conversely, sampled point counts are not needed to establish A or D. **Fix:** label finite observations and exhaustive classifications separately from consequences of the proofs; replace “checked every step” by the actual tests and ranges. The supplement describes scripts and logs, but its description is not an independent verification of an exhaustive run.

**Verdict: major revision.** I find no blocker in the construction for \(q\equiv1\pmod{12}\), the cubic-sum evaluation, the two directions of B, or the Rodgers correspondence on the intended affine domain. In particular, imposing the old gcd hypothesis would be an incorrect response to this draft. The reasons not to accept it as written are concrete: the abstract misstates the point distribution, the introduction states a false classification without exclusions, and the claimed range of an exhaustive computation is wider than the reported computation. The comparisons on which several novelty and identification claims rest also need documentation.

**Three priorities for the author:**
1. Correct the all-points claim and the hypotheses in the affine two-intersection background; add the missing count at infinity.
2. Audit every computational quantifier, starting with \(q=41\) and “over all \(S\),” and align the manuscript with the actual evidence.
3. Document the prior-art and coordinate comparisons, while explaining explicitly why the new proof needs projective square roots but no multiplicative cube decomposition.