# Moment-norm ceilings √(41/30)/(2π) and √(45/32)/(2π) for multichannel Eliashberg branches

Verify rational certificates and sharpness checks for the stated multichannel Eliashberg bounds.

**Preprint, sole author: Davis Rens.** Lean covers the finite core only.

[Paper and replay](#paper-and-replay)

Research record: [Moment-norm ceilings √(41/30)/(2π) and √(45/32)/(2π) for multichannel Eliashberg branches](https://doi.org/10.5281/zenodo.24380829).

Davis Rens  
SuperMatics (acquired 2026)  
ORCID: [0000-0001-5839-5197](https://orcid.org/0000-0001-5839-5197)

Corresponding email: [davisrens@gmail.com](mailto:davisrens@gmail.com)

## Overview

The paper asks whether unequal, energy-dependent channel densities can raise the linear pairing onset above the sharp single-channel ceiling. For finite channels with bounded densities, energy-independent radial vertices, reciprocal nonnegative glue of finite positive moment norm, positive reflected normal branches, and the stated normal-kernel conditions, it proves ceilings 1.82% above the scalar reference for centered branches and 3.29% above it for a broader causal Harnack class. The centered class assumes even densities and a width cone; the broader causal class uses Harnack bounds and contains the centered class. The pointwise row bound may depend on the tested temperature, so no uniform-in-temperature bound is assumed; this is a bound on the model's normal-branch linear instability, not a material transition temperature. The proof-route schematic and exact-coefficient plot summarize the proof, not measurements; vertex corrections and competing orders are outside scope, and no material or synthesis claim is made.

![Two-stage frequency-pair cascade with the coordinate reserve retained](paper/figures/cascade-schematic.png)

![Scalar reference and centered and causal ceilings](paper/figures/ceiling-coefficients.png)

The schematic follows the proof structure in Appendix B; the plotted coefficients are the exact values in Table 2 of `paper/main.tex`. Both figures summarize the model and proof, not material data.

| Result | Conditions | Status | Paper location |
|:-|:-|:-|:-|
| $k_B T_{\rm lin}<C\sqrt{\rho}$; centered $C=\sqrt{41/30}/(2\pi)\approx0.1860593214$; causal $C=\sqrt{45/32}/(2\pi)\approx0.1887345454$ | Finite channel set; positive $\eta_x$; measurable $0\le N_x(\xi)\le N_{\max,x}=\eta_x$; energy-independent radial vertices.<br>Glue: reciprocal nonnegative measures $d\mathfrak m_{xy}(E)=d\mathfrak m_{yx}(E)$ on $E\in(0,\infty)$; moment matrix $\mathcal M_{xy}=\int d\mathfrak m_{xy}$ acting on $\ell^2(\eta)$, with $0<\rho=\|\mathcal M\|<\infty$.<br>Branch: actual positive reflected solution of the matched imaginary-axis normal equation; every normal-kernel row, including zero transfer, has finite $R(\tau)$ at each tested $\tau$, not necessarily uniformly.<br>Allowed modifications: odd-folded nonnegative normal excess; bounded pairing kernel entrywise dominated by the nonnegative attractive envelope; harmless positive semidefinite static pairing-only subtraction; any symmetry reduction preserves the normal propagator and envelope sector.<br>All $n,m\ge0$, $w_n=2n+1$, and $s_{n,x}\ge w_n$. Centered: even $N_x$, $\ell_{n,x}=0$, $s_{n,x}/w_n$ nonincreasing, and $w_ns_{n,x}$ nondecreasing.<br>Causal class (no evenness or width-cone assumption): $F_x=g_x\circ Z_x$, with $g_x$ the normalized-DOS Herglotz transform (real subtraction if needed) and $Z_x$ mapping the upper half-plane into itself; $0\le b_{m,x}\le1$ and for each $m\ge1$, $b_{0,x}/w_m\le b_{m,x}\le w_mb_{0,x}$ and $w_mb_{0,x}-(w_m-1)\le b_{m,x}\le(b_{0,x}+w_m-1)/w_m$.<br>$T_{\rm lin}$ is the supremum of temperatures with a negative linearized pairing stability-form direction on such a branch, or zero if none. | proved | Theorem 1 |
| Finite proof checks | Exact rational covers and finite Lean identities only; not the infinite operator estimates | certified | Appendix C |
| Soft-limit formula $k_B T_{\rm lin}^{\varepsilon}/\sqrt{\rho}\to C_\infty\sqrt{\mathbf1^\top J\mathbf1/(d\rho)}$; equals $C_\infty$ iff $J\mathbf1=\rho\mathbf1$, strictly smaller otherwise; no finite-$\varepsilon$ equality or uniform-bandwidth bound is asserted | $d\ge2$ counting-measure channels; fixed reciprocal nonnegative positive-energy measures with finite $J=\int d\mathfrak m$, $L=\int e^{-2}d\mathfrak m$, and $\rho=\|J\|$; connected positive off-diagonal graph of $J$; matched normal and pairing kernels without instantaneous term; centered even boxes $W_x^\varepsilon=\omega_x\varepsilon^{-p}$ with $\omega_x>0$, $p>1$; rescale each boson energy by $\sqrt\varepsilon$ at fixed moment weight | conditional | Appendix D |
| 160-entry witnesses at $t=10^{-6}$ force $C_{\rm route}>0.185411$ for centered weights and $>0.188201$ on the Harnack relaxation only; method floors, not onset lower bounds | Finite-support route for $t,r>0$; centered admissible weights and Harnack relaxation, not actual causal branches | proved | Appendix E |
| Sharp coupled-channel endpoint | Unequal, energy-dependent channel densities; no endpoint proof closes the open case | open | Appendix F |

The theorem concerns reciprocal multichannel linearized Eliashberg models with bounded, energy-dependent channel densities of states and has the form:

`k_B T_lin < C sqrt(rho)`.

Here `rho` is the operator norm of the glue-moment matrix. The proved coefficients are `C = sqrt(41/30)/(2*pi)` for centered branches and `C = sqrt(45/32)/(2*pi)` for the causal Harnack class; the sharp scalar reference is `0.1827262478`. These are upper bounds for the stated model classes, not claimed sharp constants or measured material transition temperatures.


Appendix E proves a limitation of the edge-wise reserve method on the paper's weight classes. Its best possible constant exceeds 0.185411 on the centered class and 0.188201 on the Harnack relaxation. These are method floors, not physical transition-temperature lower bounds. The second floor concerns the relaxation, not actual causal branches. Full multichannel self-consistency may evade this obstruction; the sharp scalar endpoint for unequal channel densities of states remains open.

## Paper and replay

- Paper: [10.5281/zenodo.24380829](https://doi.org/10.5281/zenodo.24380829).
- Replay supplement: [10.5281/zenodo.24380827](https://doi.org/10.5281/zenodo.24380827).
- Manuscript source: `paper/main.tex`, `paper/refs.bib`.
- Written analytic proof: `replay/OPTIMUM2/FINITE-ENERGY/RIGOR.md`.

Preserve the nested `replay/` layout. From `replay/OPTIMUM2/FINITE-ENERGY`, run:

```sh
python -I -B verify.py
```

These checkers use only the Python standard library. Success prints `PASS: two exact bases; twenty-one guarded mutants; finite Lean 4.35.0` and exits 0. The primary covering has 99 causal and 107 centered leaves; the independent covering has 245 and 287 leaves and 72 supplementary trial forms. All 21 corrupted variants must exit 1 at a named guard. Trial forms are samples, not universal certificates.

The byte-pinned driver calls `C:/Users/davis/.elan/bin/elan.exe run leanprover/lean4:v4.35.0 lean --threads=1 --memory=500 Finite.lean`. It has no skip or path-override flag. CI installs elan and the exact toolchain, then places a small shell adapter at that literal path relative to the replay working directory on Linux. The adapter raises only this command's memory cap from 500 to 2048 MB; the Linux toolchain exceeded the original 500 MB kernel allowance. All other arguments, the toolchain, and the pinned driver and proof bytes remain unchanged. No proof is skipped. On Windows that same path is absolute. On other machines, either provide the literal path as CI does or run the two Python checkers and Lean separately, explicitly recording any runtime difference from the admitted driver.

For the separate method-barrier certificate, install `python-flint==0.8.0`, then run from `replay/OPTIMUM2/SHARP`:

```sh
python -I -B verify_sharp.py
```

The base Arb interval replay at 192 bits must exit 0 and print `ALL CHECKS PASSED`. The wrapper also runs nine corrupted variants. Each must exit 1 with a named `REJECT:` guard; an import error does not count. The wrapper exits 0 only when all ten runs behave as required.

`replay/SOURCE-PINS.json` checks all 15 frozen members; six inherited proof pins are also checked internally. `ADMITTED.sha256` records the pre-publication manuscript and replay snapshot, whose manuscript predates the three release-link metadata additions and bibliography line-wrapping adjustment. `MANIFEST.sha256` hashes every release source file except itself. The frozen replay README retains a historical `../main.tex` path; the released manuscript is under `paper/`.

Build the paper with `tectonic --keep-logs main.tex` from `paper/`. CI checks a warning-free 18-page build and the ORCID, paper DOI, supplement DOI and repository links. The released PDF is deposited separately; the ZIP is the exact single-root source commit created with `git archive`.

## Review status and limitations

This preprint has not been peer reviewed. AI agents generated the proofs, certificates, code, and manuscript drafts and edits under D. Rens' direction and review. Separate AI agents performed the independent proof, certificate and manuscript reviews. The final manuscript delta review accepted the package on 19 November 2026. Independent AI review is not journal peer review.

The analytic theorem is proved in the manuscript under its explicit hypotheses. Exact rational and Arb interval replays certify finite inequalities and closure data. Lean checks finite polynomial identities and rational budgets; it does not formalize the infinite operator, Harnack or Poisson inequalities, the width cone, soft-limit locking, or the method-barrier infinite-tail argument. Historical proof-note labels remain unchanged for byte custody.

The paper and manuscript are licensed under CC BY 4.0. The replay code, Lean file, proof notes and repository infrastructure are licensed under MIT. Do not enable Zenodo's GitHub integration for this repository; the linked supplement already provides its DOI.

AI agents drafted code, proofs and manuscripts under my review; disclosed in each paper.

Files edited after release (README.md, CITATION.cff and the CI workflow) are excluded from manifest checks.
