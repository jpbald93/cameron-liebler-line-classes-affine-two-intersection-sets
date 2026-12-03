# Referee report

**Manuscript:** "Cameron–Liebler line classes with parameter $\frac{q^2-1}{2}$ for every $q\equiv1\pmod4$, and affine two-intersection sets in $\mathrm{AG}(2,p^{2e})$"

**Summary of assessment.** I checked every numbered statement line by line. I found no mathematical error in the proofs of Theorems A–D or the supporting lemmas. The problems are elsewhere:

- several claims in the abstract, introduction and remarks go beyond what is proved;
- one claimed computational range is misstated;
- the novelty claim for $q\equiv1\pmod{12}$ needs an explicit literature check that the authors themselves say has not been done by a specialist.

Findings are ordered by section. Severity is given for each.

## A. Correctness, statement by statement

**1. Lemma 2.1 (Salié sums) — correct.**
- Both Fourier transforms in $b$ are computed correctly, including $t=0$.
- The completed square $2y-ty^2/a=-\frac ta(y-\frac at)^2+\frac at$ is correct.
- $\varphi(a)\varphi(-t/a)G(\varphi)^2=\varphi(t)\varphi(-1)\cdot\varphi(-1)Q$ is correct.
- The hypothesis that $Q$ is odd is used (division by 2) and is stated.

**2. Facts (G1)–(G6), eqs. (2.1)–(2.3) — correct.**
- The lifted Jacobi-sum sign $(-1)^{n-1}$ is right: $(-1)^{2(n-1)}/(-1)^{n-1}$.
- $\chi_E(s)=\chi(s)^3=\bar\chi(s)$ is right.
- $G(\varphi)^4=q^2$ is right.

**3. Lemma 3.1 (Fourier criterion) — correct.**
I re-derived $q|R^\perp\cap\mathcal M|=x(q^2+q+1)+\widehat D(v)$. The normalisation of $x$-tightness in (3.1) matches the line-class count, since $\ell$ itself is counted in $R^\perp$.

**4. Lemma 3.2 (conic) — correct.**
- (a) The Gram matrix $M_\alpha^{\mathsf T}\Gamma$ is right. $\det U\in F^*$ holds because a 3-cycle of rows is even.
- (b) Correct.
- (c) Correct: zero-diagonal Gram matrix gives $2\beta\beta\beta$.

**5. Lemma 3.3 ($\kappa$ well defined, cocycle, coboundary) — correct.**
- In (b): $y_3^2=y_1^2y_2^2/Z_U^2\in F^*ZW$ is correct.
- The product of the three $\kappa$'s is $\varphi(8\,\N(y_1)^2\N(y_2)^2\N(Z_U)^{-1}\cdots)=\varphi(2\N(Z_U)\cdots)$, as written.
- $y_1\notin Fy_2$ because otherwise $Z\in F^*W$. Correct.

**6. Lemma 3.4 — correct.**
- Independence of $\iota$ holds: $(1+\iota\rho)(1-\iota\rho)=-t^{q-1}=-(t^{(q-1)/2})^2$ is a square in $E$.
- Scaling invariance uses $s^{(q^2-1)/2}=(s^{q-1})^{(q+1)/2}=1$. Correct.

**7. Lemma 3.5 (tangent lines