### Summary of Verification

**1. Correctness of numbered statements.** I checked every proof line by line:
- **Lemma 2.1 (Salié sums):** Complete and correct.
- **Lemma 3.1 (Fourier criterion):** Complete and correct.
- **Lemma 3.2 (Conic):** Complete and correct.
- **Lemma 3.3 ($\kappa$):** Complete and correct.
- **Lemma 3.4 ($\eps$ well-defined):** Complete and correct.
- **Lemma 3.5 (Tangent lines):** Complete and correct.
- **Proposition 3.6 ($\eps \otimes \eps = \kappa$):** Complete and correct.
- **Theorem A:** Complete and correct.
- **Lemma 4.1 ($\varphi(2) = \chi(-1)$):** Complete and correct.
- **Lemma 4.2 (Quartic Legendre sums):** Complete and correct (note that (G2) and (G4) indeed hold for $\eta \in \{\eps_0, \varphi\}$ under the paper's convention $\eps_0(0)=0$, $G(\eps_0)=-1$).
- **Proposition 4.4 (Weil):** Complete and correct.
- **Lemma 4.5 ($S_3$):** Complete and correct.
- **Theorem C:** Complete and correct.
- **Theorem 5.1:** Complete and correct.
- **Theorem B (first part) & Corollary 5.2 (second part):** Complete and correct.
- **Lemma 6.1 (Klein map):** Complete and correct.
- **Theorem D:** Complete and correct.

**2. The load-bearing claim ($q \equiv 1 \pmod 3$).** The removal of $\gcd(q-1, q^2+q+1) = 1$ is genuine. Nowhere in Section 2 or Section 3 is $q \bmod 3$ used. Because $\N: E^* \to F^*$ is surjective for all $q$, the characters $\varphi_E = \varphi \circ \N$ and $\chi_E = \chi \circ \N$ have orders $2$ and $4$ regardless of whether $3 \mid (q-1)$, and Lemma 2.1 (Salié sums over $E = \GF_{q^3}$) depends only on $q$ being odd. The argument works uniformly for all $q \equiv 1 \pmod 4$, including $q \equiv 1 \pmod{12}$ (and when $q$ is a cube or $-3$ is a square).

**3. Completeness and consistency.** The "if and only if" in the abstract is justified for all $q \equiv 1 \pmod 4$ (which is forced by the existence of a quartic character $\chi$): Theorem B covers $p \equiv 3 \pmod 4$ ($q = p^{2e}$) and Corollary 5.2 covers $p \equiv 1 \pmod 4$ ($q = p^f$). Corollary 5.2 is correct as stated. Theorem D's line counts are consistent with Theorem B and with total point–line incidences.

---

### Detailed Findings

1. **MINOR — Theorem C (Section 1, p. 2):** The statement writes "say $\lambda = u^2$, and $\sum_{t\in\GF_q}\chi(f(t)) = -J(\chi,\chi)\,\chi_E(r_2-r_1)\,\varphi_E(1+u)$" without stating that $1+u \neq 0$ and that $\varphi_E(1+u)$ is independent of the choice of square root $u$ of $\lambda$. While both follow from Lemma 4.5 ($1-\lambda = (1-u)(1+u)$ is a non-zero square in $E$), the theorem statement should be self-contained.
   - **Fix:** Add "for either square root $u$ of $\lambda$ (with $1-\lambda$ a non-zero square, so $\varphi_E(1+u)$ does not depend on the sign of $u$)."

2. **MINOR — Section 2, (G2) and Lemma 4.2 (pp. 3, 6):** In the proof of Lemma 4.2, the case $\eta \notin \{\chi, \bar\chi\}$ includes $\eta = \eps_0$ and $\eta = \varphi$, where (G2) is applied to $J(\eps_0, \chi)$, $J(\eps_0, \varphi)$, and (G4) is applied to $\eta \in \{\eps_0, \varphi\}$. Many readers are used to (G2) being stated only for non-trivial $\eta_1, \eta_2$; while it is true here because $\eps_0(0)=0$ and $G(\eps_0)=-1$, it is easy for a reader to trip over this.
   - **Fix:** Add one parenthetical sentence after (G2) noting that with $\eps_0(0)=0$ and $G(\eps_0)=-1$, (G2) holds even when one of $\eta_1, \eta_2$ is $\eps_0$ (as $J(\eps_0, \eta) = -1$).

3. **MINOR — Proposition 3.6 (Section 3.2, p. 5):** The proof applies Lemma 3.5 to the conic $\mathcal C_0 = \{z : \Tr(z^2) = 0\}$ without explicitly noting that $\mathcal C_0$ is non-degenerate over $F$. (It is obvious from $\Tr(z^2) = z_0^2+z_1^2+z_2^2$ in odd characteristic, or from Lemma 3.2(a) with $\alpha=1$, so a half-sentence suffices.)
   - **Fix:** State explicitly that $\mathcal C_0$ is non-degenerate since $q$ is odd and $\Tr(z^2) = z_0^2+z_1^2+z_2^2$.

4. **MINOR — Section 4, Proof of Proposition 4.4 (p. 7):** In the "Size" paragraph, the text writes "the zeta function of $\mathcal C$ is $L_1(T)L_2(T)L_3(T)/((1-T)(1-qT))$", where $L_j$ was defined in the previous paragraph as $L(\psi^j, T)$ rather than $L(\psi^j, \chi^j(-1)T)$. Since $\chi^j(-1) \in \{\pm 1\}$, this doesn't affect degrees or absolute values of roots, but the notation is slightly sloppy.
   - **Fix:** Clarify that $L_j(T) = L(\psi^j, \chi^j(-1)T)$ in the "Rationality" paragraph.

5. **MINOR — Theorem D (Section 1, p. 3):** The theorem states that the number of lines through $\langle(v,1)\rangle$ "takes at most the four values $\frac{q+1}{2}(q \pm (a+b))$ and $\frac{q+1}{2}(q \pm (a-b))$". By Corollary 5.2, when $p \equiv 1 \pmod 4$ we have $ab \neq 0$ (and $a \neq \pm b$ since $a^2+b^2=q$ is odd), so these four values are actually *distinct*, and all four occur because $\N: E^* \to F^*$ is surjective.
   - **Fix:** Optional, but it would strengthen the statement to note that for $p \equiv 1 \pmod 4$ all four values are distinct and occur.

6. **NIT — Draft metadata and formatting (p. 1, Section 7):** The manuscript still contains draft metadata (`\author{Draft prepared for Josh (Cybeats Innovation)}`, `\date{December 3, 2026}`, and the draft `\thanks` note). Also, Section 7 ("Numerical checks") and the "Computation, verification and AI-use statement" are somewhat verbose for a journal paper where all main results have complete, self-contained proofs; a referee/editor will likely prefer Section 7 to be trimmed or moved to an appendix/supplementary file.
   - **Fix:** Replace draft metadata before submission and consider condensing Section 7.

---

### Verdict

**Minor revision.** This is a strong, well-written paper with complete, self-contained, and remarkably clean proofs of all four main theorems. Both the construction of Cameron–Liebler line classes with parameter $(q^2-1)/2$ for all $q \equiv 1 \pmod 4$ (removing the $q \not\equiv 1 \pmod 3$ restriction) and the exact evaluation of quartic character sums of irreducible cubics yielding affine two-intersection sets in $\AG(2, p^{2e})$ for all $p \equiv 3 \pmod 4$ are significant contributions suitable for JCTA or *Designs, Codes and Cryptography*.

**Three things that most need the author's attention:**
1. Make the statement of Theorem C self-contained regarding the well-definedness of $\varphi_E(1+u)$ (independent of the choice of square root $u$ of $\lambda$, and $1+u \neq 0$).
2. Clarify the boundary cases of (G2) for $\eta = \eps_0$ (used in Lemma 4.2) and the exact definition of $L_j(T)$ in Proposition 4.4.
3. Clean up the draft metadata (author/date/thanks) and condense the numerical-checks section for journal submission.