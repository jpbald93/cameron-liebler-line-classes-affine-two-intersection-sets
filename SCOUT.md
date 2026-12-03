# Paper B — novelty scout (Stage 0 gate)

**Paper.** “Cameron–Liebler line classes with parameter (q²−1)/2 for every q ≡ 1 (mod 4), and
affine two-intersection sets in AG(2, p^{2e})” (draft of 2026-12-03, 15 pp).

**Scout date.** 2026-12-03. **Timing disclosure.** This runs *before* any Lean dispatch and
before the paper is reframed. It runs *after* the proofs exist (the draft and its audit were
written by the system that produced the proofs), so this is the protocol's case 3
(“before drafting / on the final claim set”), not a pre-proof gate.

**Tools used.** arXiv API (`export.arxiv.org`, queries below), zbMATH Open API
(`api.zbmath.org/v1/document/_search`), Ihringer's survey full text (arXiv:2411.16288v2,
downloaded and grepped), hexagonmath.org search, general web search, and an independent
numerical check of Theorem A written from scratch for this scout
(`checks/independent_tight.py`, q = 13 exhaustive).

**Classification enum.** `EXISTS-FULL` / `EXISTS-PARTIAL` / `NONE-FOUND`.

---

## §0 Dated log of checks (in the order run)

| # | What | Command / URL | Result |
|---|---|---|---|
| 1 | arXiv: “Cameron-Liebler” AND “q^2-1” | `api/query?search_query=all:"Cameron-Liebler"+AND+all:"q^2-1"&max_results=60` | 7 hits, newest 2020-06-29. FMX 1406.6526, DDMR 1409.5634, Cossidente–Pavese 1807.09118, Rodgers 2006.16352 |
| 2 | arXiv: all “Cameron-Liebler”, by date | same, `all:"Cameron-Liebler"` | 33 hits; **newest three**: 2026-08-12 (2608.11993, contextuality, unrelated), 2025-03-11 (2503.08260, CL *sets of generators*), 2024-11-25 (survey). No 2024–26 paper on x = (q²−1)/2 |
| 3 | arXiv: “tight set” AND “quadric” | `all:"tight sets"+AND+all:"quadric"` | 2 hits (1911.04130, 1409.5634). No new family |
| 4 | arXiv: “two-intersection sets” | `all:"two-intersection sets"` | 10 hits, newest 2024-05-15 (scattered subspaces, unrelated). No affine two-intersection family after FMX |
| 5 | arXiv: author Cossidente, by date | `au:"Cossidente"` | 22 hits; newest 2026-10-16 (line spreads W(2n−1,q), q even), 2026-05-21 (Segre varieties), 2025-04-28 (srg from hyperbolic quadrics). **No CL line-class paper after 2018** |
| 6 | Ihringer survey, full text | `curl arxiv.org/pdf/2411.16288` → `pdftotext`, v2 dated **4 Jun 2025** | §5.1.6 Affine Family I: “requires q ≡ 5 (mod 12) or q ≡ 9 (mod 12) and has x = (q²−1)/2” |
| 7 | zbMATH, “Cameron-Liebler” | `api.zbmath.org/v1/document/_search?search_string=Cameron-Liebler` | **51 records total**; all 2024–26 records are: survey (2024), degree-1 classification (2024), degree of functions in Johnson/q-Johnson (2025), regular sets of lines in rank-3 polar spaces (2025), CL sets of generators in Q⁺(5,q) (2026), CL sets in permutation groups (2024), Contextuality in the n-qubit Pauli group (2026). **None on x = (q²−1)/2 or on q ≡ 1 (mod 12)** |
| 8 | zbMATH, “two-intersection set” | `search_string="two-intersection set"` | 9 records, newest 2024 (“Sets of type (q−1,n) in PG(3,q)”) and 2018 (standard two-intersection sets). No affine two-intersection family in char ≠ 3 |
| 9 | zbMATH, “Jacobsthal sum” + quartic | `search_string="Jacobsthal sum" quartic` | 4 records: 1982 (cubic/quartic Jacobsthal ambiguities), 1984, 2025 (Gauss's diary), 2026 (linear recurrence for quartic Jacobsthal sums). Classical literature exists for quartic Jacobsthal sums |
| 10 | hexagonmath.org | `hexagonmath.org/search?q=Liebler` (also `Cameron`, `two-intersection`, `Klein quadric`, `quartic character`) | **0 works** for “Liebler”, “two-intersection”, “Klein quadric”. Hexagon's catalogue (Dec 2026) contains nothing on this topic |
| 11 | General web, exact-phrase | “first Cameron-Liebler … q ≡ 1 (mod 12)” etc. | no hits. Only survey, FMX, DDMR, Cossidente–Pavese, Rodgers |
| 12 | Independent numerics, q = 13 | `python3 checks/independent_tight.py 13` | **PASS**: all four sets M_A, |M_A| = 15372 = x(q²+q+1), and |R^⊥ ∩ M_A| = x(q+1) + q²[R ∈ M_A] at **every one of the 31110 points** of Q⁺(5,13). ε-fibres on PG(T₀) are {7,7}, matching Remark 3.9 |

---

## §1 Verdict table (one row per claim the paper intends to make)

| # | Claim as the paper states it | Verdict | Evidence / exact quote |
|---|---|---|---|
| A1 | CL line classes of PG(3,q) with parameter (q²−1)/2 exist for q ≡ 5, 9 (mod 12) | **EXISTS-FULL** | FMX (JCTA 133, 2015), arXiv:1406.6526: “a new infinite family of Cameron–Liebler line classes with parameter x = (q²−1)/2 for q ≡ 5 or 9 (mod 12)”. DDMR (DCC 2016), arXiv:1409.5634: “a new infinite family of (q²−1)/2-tight sets in the hyperbolic quadrics Q⁺(5,q), for q ≡ 5 or 9 mod 12”. The paper's own §1 already says this. |
| A2 | **The load-bearing claim**: CL line classes with parameter (q²−1)/2 exist for **q ≡ 1 (mod 12)**, i.e. for *every* q ≡ 1 (mod 4) | **NONE-FOUND** | No 2014–2026 source constructs them for q ≡ 1 (mod 3). Ihringer's survey (v2, 4 Jun 2025), §5.1.6, is the authoritative statement of the state of the art: “This family requires q ≡ 5 (mod 12) or q ≡ 9 (mod 12) and has x = (q²−1)/2.” zbMATH's 51 CL records contain no such construction; arXiv's newest CL paper (2025-03) is about CL *sets of generators*; Hexagon has 0 hits. |
| A3 | The construction is *uniform* in q and needs no condition on q mod 3 | **NONE-FOUND** | The two known constructions both state the q ≢ 1 (mod 3) hypothesis. DDMR arXiv:1409.5634, §1: “Let q be a prime power with q ≢ 1 mod 3 and q ≡ 1 mod 4” (§ p. 5). No earlier construction drops it. |
| A4 | The four sets M_A are the only tight unions of 2(q+1) generic H-orbits, for q ≤ 49 | **NONE-FOUND** (and it is a *computer* statement, not a theorem) | Nothing in the literature enumerates unions of H-orbits for this ansatz. Correctly labelled C-only in the supplement and §6. |
| B1 | Affine two-intersection sets of type ((q−√q)/2, (q+√q)/2) in AG(2,p^{2e}) for p ≡ 3 (mod 4), e ≥ 1 | **EXISTS-PARTIAL** for p = 3; **NONE-FOUND** for p > 3 | FMX arXiv:1406.6526 abstract: “in the case where q is an even power of 3, we construct the first infinite family of affine two-intersection sets in AG(2,q)”. DDMR abstract: “a set of type (½(3^{2e}−3^e), ½(3^{2e}+3^e)) in the affine plane AG(2,3^{2e})”. Ihringer §5.1.6: “For q ≡ 9 (mod 12), the family belongs to an affine two-intersection set with parameters (½(3^{2e}−3^e), ½(3^{2e}+3^e))” — i.e. **characteristic 3 only**. The paper's claim that these are the first outside characteristic 3 is correct as far as this search goes. |
| B2 | For p ≡ 1 (mod 4), no set K_S of this shape is of type ((q−√q)/2, (q+√q)/2) | **NONE-FOUND** (exclusion statement, not in the literature) | consistent with the survey's silence; a negative statement of this kind is new but low-weight |
| C1 | ∑_{t∈F_q} χ(f(t)) = −J(χ,χ)·χ_E(r₂−r₁)·φ_E(1+u) exactly, for f cubic irreducible and χ quartic; in particular the absolute value is exactly √q | **EXISTS-PARTIAL** (type of result classical; this precise form not found) | The *shape* — an exact evaluation of a quartic Jacobsthal-type sum over a cubic polynomial — belongs to a classical literature: Berndt–Evans–Williams, *Gauss and Jacobi Sums* (cited by the paper as [1]) devotes a chapter to Jacobsthal sums; zbMATH blocks 1982 “Resolution of ambiguities in the evaluation of cubic and quartic Jacobsthal sums”, 1984 “Determinations of Jacobsthal sums”, 2026 “A linear recurrence formula involving the quartic Jacobsthal sum and Kloosterman sum”, and Nica (arXiv:2504.15505, 2025/26) works the adjacent “quadratic character sums over quartics”. I did **not** find this exact formula (with the J(χ,χ)³ factor and the φ_E(1+u) sign) stated anywhere, and the paper's own Remark 4.3 flags a possible overlap with Greene's transformations. Verdict: treat as *new in this form*, but do not claim the *evaluation technique* or the √q size as new. |
| D1 | Rodgers' construction applied to the Theorem-A classes gives exactly the Theorem-B sets, and the line-count formula of Theorem D | **NONE-FOUND** | Rodgers' construction is arXiv:2006.16352 / DCC 68 (2013). Nobody has computed its point classes for the x = (q²−1)/2 family and identified the plane sections; the paper's Remark 6.2(2) notes the q = 25 values agree with prior computation. |

**Bottom line.** The main theorem (A2/A3) is **not** in the literature, and the paper's
central novelty claim — “previously known only for q ≡ 5, 9 (mod 12), so q ≡ 1 (mod 12) is
new” — is **correct** as of 2026-12-03 on every source searched. The claim in the abstract
that this is “the first infinite family of affine two-intersection sets of odd order outside
characteristic 3” is also **correct** (B1). Theorem C should be presented as a tool with a
classical lineage, not as a headline novelty.

**Is it worth publishing?** Yes, subject to the mathematical review in Stage 1: a new
infinite family of Cameron–Liebler line classes at a parameter where the congruence
obstruction q ≢ 1 (mod 3) has stood for a decade is a genuine result, and the two-intersection
corollary moves a family out of characteristic 3 for the first time. The result is *not*
threatened by prior art.

**Verdict for the gate:** `GO` — proceed to review, house format, and Lean, with the
Theorem-C framing softened and the q ≤ 49 uniqueness kept explicitly computational.

---

## §2 Competitor sources read in detail

**1. Feng–Momihara–Xiang, JCTA 133 (2015) 307–338 = arXiv:1406.6526.** Abstract quote above.
Their construction is the one the paper generalises: same Klein-quadric model E², same
quartic character of E, but the proof is routed through the assumption gcd(q−1, q²+q+1) = 1,
which is exactly q ≢ 1 (mod 3). Read: abstract, introduction, and the statement of their main
theorem. **Not read**: their §4–5 (the Salié-sum evaluation), so a step-level comparison of
the two proofs is *not* claimed here.

**2. De Beule–Demeyer–Metsch–Rodgers, DCC (2016) = arXiv:1409.5634.** Abstract above; §1
read in full text. They use the same χ₄ of E = F_{q³} (their Def. 3.1 ff.) and the hypothesis
q ≢ 1 mod 3 is stated explicitly at the start of their construction (§ “Let q be a prime
power with q ≢ 1 mod 3 and q ≡ 1 mod 4”). This is the closest competitor: the Paper B draft
must (and does) say plainly that the new content is the removal of that hypothesis.

**3. Ihringer, arXiv:2411.16288v2 (4 Jun 2025).** The survey's table of known families (p. 13)
lists exactly one row for x = (q²−1)/2: “5, 9 (mod 12) | (q²−1)/2 | (C(q²+q+1) ⋊ C((q−1)/4)) ⋊ C(3) | Affine I | §5.1.6”. No row for q ≡ 1 (mod 12). This is the single strongest
prior-art datum in the scout, because it is the field's own census, updated eight months
before the draft.

**4. Cossidente–Pavese, arXiv:1807.09118** — their PGL(2,q) family has x = (q²+1)/2 for
q ≡ 1 (mod 4), a *different parameter*; it does not touch x = (q²−1)/2. Their other CL papers
(derived Bruen–Drudge, sporadic q = 7, 9, 11) are likewise x = (q²+1)/2 or sporadic.

---

## §3 The published mathematics this sits in

- Cameron–Liebler line classes: Cameron–Liebler 1982; Penttila 1991; Drudge 1999; Bruen–Drudge
  1999 (x = (q²+1)/2, all odd q); FMX 2015 and DDMR 2016 (x = (q²−1)/2, q ≡ 5, 9 mod 12);
  Feng–Momihara–Rodgers–Xiang–Zou, Adv. Math. 385 (2021) (x = (q+1)²/3, q ≡ 2 mod 3);
  Cossidente–Pavese 2018 (x = (q²+1)/2, q ≡ 1 mod 4, PGL(2,q)); Gavrilyuk–Metsch (q = 5, x = 10);
  Govaerts–Penttila (q = 4, x = 7); Rodgers' sporadic (27, 336), (32, 495).
- Tight sets of Q⁺(5,q) ⇔ CL line classes under the Klein correspondence (Penttila; see also
  FMX Result 2.1).
- Affine two-intersection sets of odd order: Tallini Scafati (1981) forces q a square and
  {m,n} = {(q ∓ √q)/2}. Known infinite family before this paper: characteristic 3 only
  (FMX §5; DDMR).
- Quartic Jacobsthal / character sums over cubic polynomials: Berndt–Evans–Williams,
  *Gauss and Jacobi Sums* (Wiley 1998), Ch. on Jacobsthal sums; the 1982–2026 zbMATH block
  listed in §0 row 9; Nica arXiv:2504.15505 on quadratic character sums over quartics.

## §4 Gaps of this search

- **Berndt–Evans–Williams was not consulted** (no copy on this machine). This is the one
  place where Theorem C could turn out to be `EXISTS-FULL`: the book's Jacobsthal-sum chapter
  evaluates ∑χ(f(x)) for cubic f. The verdict on C1 is therefore provisional; the paper should
  cite BEW's chapter and not claim the evaluation as new.
- **Greene's hypergeometric transformations** (the paper's own Remark 4.3) were not checked;
  Theorem C may be an instance of a known ₂F₁ transformation.
- **MathSciNet was not searched** (subscription). zbMATH's 51 CL records and arXiv's 33 are the
  substitute; zbMATH indexes essentially all of this literature.
- **No search of conference proceedings** (e.g. the 2024 Combinatorial Constructions
  Conference abstract book, which mentions CL classes) beyond the general web hits.
- The search is **literature-level**: I did not read FMX §4–5 or DDMR §4–6 line by line, so
  “the proofs differ” is not asserted; only “the statements do not cover q ≡ 1 (mod 12)”.
- **Novelty is a 2026-12-03 snapshot.** A concurrent preprint could appear at any time.

## §5 What the paper may claim, and what it may not

**May claim.**
- First CL line classes with parameter (q²−1)/2 for q ≡ 1 (mod 12) — i.e. the first at this
  parameter that do not require q ≢ 1 (mod 3).
- First infinite family of affine two-intersection sets of odd order outside characteristic 3
  (p ≡ 3 (mod 4), p > 3).
- A uniform construction and a new proof (Salié sums + conic identity) valid for all q ≡ 1 (mod 4),
  which specialises to a new proof of the FMX/DDMR classes for q ≡ 5, 9 (mod 12).
- An exact evaluation of the quartic-character sum over an irreducible cubic, *as a tool*,
  with the classical lineage cited.

**May not claim.**
- Priority for the evaluation technique of Theorem C, or for the fact that |∑χ(f)| = √q, until
  BEW's Jacobsthal-sum chapter is checked.
- That the classes are *inequivalent* to the FMX/DDMR classes for q ≡ 5, 9 (mod 12): the paper
  only compares for q ≤ 29 (Remark 3.8), and says so.
- Uniqueness beyond q ≤ 49 (computer statement).
- Any classification statement.
