# Checks and limits

## Mathematical checks

- Use the positive exponential Fourier convention. The shifted numerator is evaluated at c + ξ. Phase removal gives **plus** 2ip∂₁. Pairing uses a conjugate on the left in (2); the transmission test in (4) is **bilinear**. The commutator sign was checked again by direct angular integration in frequency variables on p. 2.
- Support is proved first in the unbounded component only. The Fourier quotient is square integrable, not assumed to have a particular boundary trace. Vanishing at every point of the exterior closure follows using a continuous representative. Weak derivatives through order two vanish almost everywhere on that zero set, not necessarily pointwise. Compact smooth approximation is made on both sides of the integrated identity. No derivative of an indicator is paired with an undefined trace.
- For the transmission problem, the exponential lift uses the **positive** sign of the mass term and a positive definite block matrix. For connected exterior and null boundary the continuity step for the total field is unnecessary. The affine factor is allowed to vanish in some directions; use density, not division at every point. In particular q=a with a different from 1 still forces a sphere through the origin.
- The stress proof on p. 6 is independent of the commutator but shares the supported Helmholtz reduction. The interior normal Hessian comes from the trace of the Hessian of the **difference** from the incident wave. The calculation works without a sign assumption on the radial component of the normal. It is not used at a nonsmooth interface.
- The quantitative estimate uses an enclosing ball, not an assumption that the potential is supported in the material. The dilation multiplier gives a ball in the pair of norms (gradient, frequency times mass norm). The volume bound has the expected length dimension and degenerates as p tends to zero. No sharpness claim.
- The positive-area example uses one compact nowhere dense set per cell, not its finite approximations. Countably many rays or crossbars do not alter any mass. Within a band the old rays are grid edges; on the seam below it they mark separated bars and isolated rays. A path along a zero-width ray belongs to the complement of the open domain, not to the open exterior of its closure. The area-correcting layers are locally finite in the disk. All frequencies are preserved by the transfer lemma and L¹ convergence, not by the finitely many examples in the checks.

## Reproducible checks and negative controls

[identities.py](identities.py) expands the commutator on a generic function of three variables, rederives the phase and weak testing factors, checks the symbolic smooth discrepancy, an actual one-dimensional resonance and volume scaling. [moments.py](moments.py) uses rational integration of monomials on a square. Its compact test functions have a double zero on each edge before extension by zero. They are not solutions of an indicator-source equation. Ten real dilation checks and five complex pairings passed; changing sign, conjugation, the factor of two, the transverse direction or the first-order correction is detected. [cells.py](cells.py) checks 3,456 cyclic seam gaps and 15 lengths by computing the mass of the remaining tail after eight removals. It rejects three faulty configurations. [figure.py](figure.py) uses a separate retained-length recursion. All these tests are diagnostics; no finite computation decides the infinite-dimensional assertion.

## Sources checked on 19 December 2026

| Input | Passage used | PDF SHA-256 |
|---|---|---|
| [Hovsepyan–Vogelius](https://arxiv.org/pdf/2610.30329v1) | pp. 1–6, (2.1)–(2.8), Thms. 3.1–3.2 | c12705f84d731ea0c36ea1a83076e8712a8829d66e0d3c74b60d5ea31a5a95f4 |
| [Guerra](https://arxiv.org/pdf/2606.28244v1) | p. 1, classical local continuity (1.1)–(1.3) | aef26eda3fa21fda47481aca0adf8a2c5a9180e301147c270aaee716039bcc0a |
| [Cakoni–Vogelius](https://arxiv.org/pdf/2104.05058v1) | p. 5, Thm. 2.1 | f841326805f5a3a43464811b153a7011b666f7a70c03524aa9578b90d5b7f782 |
| [Cakoni–Levitin](https://arxiv.org/pdf/2611.25999v1) | pp. 3–5, (1.10), Thm. 1.2 | f9c36042588db29f19187a8651824d343ad822e2e2b9514c2f442f6eeab67ad6 |
| [Earlier proof](https://github.com/DelicateNorman/off-center-fourier-circles/blob/e5d2763b5bddad367551f8e47b92eabb651d9884/proof.pdf) | pp. 2–5, especially Eq. (3) and Lemma 3 | 4b6ca016a20ea44209e70f9ef7df1a2bc55ca76ab0fe47817034a0054b984c05 |

Checked the [original statement](https://github.com/OpenRSI-Foundation/physics-commons/issues/3613) and [earlier response](https://github.com/OpenRSI-Foundation/physics-commons/issues/3613#issuecomment-7866889414). The problem asks for an open set without a boundary assumption. The single-wave physical interpretation is explicitly restricted there. This supplement addresses that distinction. Searches on arXiv, OpenAlex and Physics Commons are evidence of scope, not proof of priority or an external review.
