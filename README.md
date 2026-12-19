# A plane wave always scatters from a homogeneous inclusion with connected exterior and Lipschitz boundary

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST). Equal contributions (50% each), including supervision and computing resources. 19 December 2026.

[Paper, 9 pages](proof.pdf) · [Source](proof.tex) · [Audit and limits](validation.md) · [Technical work log](log.md) · [84 dated excerpts](trace/actions.jsonl) · [Exact checks](check_output.txt)

For review, in connection with [Huai-Ming Yu's Physics Commons proposal #3613](https://github.com/OpenRSI-Foundation/physics-commons/issues/3613). The scattering model is the scalar one of [Hovsepyan and Vogelius](https://arxiv.org/pdf/2610.30329v1#page=3). We treat every dimension at least two, every positive frequency, and all positive constant material pairs other than the background. There is no convexity or smallness hypothesis. A single travelling plane wave cannot agree with the total field in the exterior of a bounded nonempty Lipschitz inclusion with connected exterior.

1. [The Fourier theorem](statement.tex) concerns an entire sphere of zeros away from the centered case. [A rotation paired with a transverse derivative](rotation.tex) forces a signed energy that vanishes if the auxiliary potential is supported on the material up to a null set. [The support argument](support.tex) uses Fourier division and the unbounded exterior. [Transmission testing](scattering.tex) then rules out a non-scattering plane wave.
2. We [bound the volume](size.tex) outside the material but inaccessible from the unbounded exterior. A [second proof for smooth boundaries](independent.tex) uses conserved current and stress instead of the rotation identity.
3. The [earlier construction](https://github.com/DelicateNorman/off-center-fourier-circles/tree/e5d2763b5bddad367551f8e47b92eabb651d9884) answers the proposal as written **yes**. Its open exterior is disconnected. Here we [also construct](comb.tex) a simply connected domain with a connected exterior, [dense in a disk](seams.tex), with a positive-area boundary. The new example uses the earlier seed and transfer lemma. The obstruction and the scattering result are independent of that construction.

![Finite stages, showing a sequence of increasingly fine combs](comb.png)

The picture shows one illustrative cell, not a computed scatterer. In the limit, a nowhere dense set of teeth accounts for a prescribed area. Neither construction is a Lipschitz example.

## Reproduction

The proof is analytic and does not rely on a numerical PDE solution. For the checks use Python 3.12.3 and SymPy 1.14.0. Only the first check requires SymPy. Compare the full results with [check_output.txt](check_output.txt).

~~~sh
python3 -B identities.py
python3 -B moments.py
python3 -B cells.py
~~~

To regenerate the diagram use Python with Matplotlib 3.11.2. Rebuild the paper with TeX Live (newtx and Helvetica). The diagram PDF is already included.

~~~sh
python3 -B figure.py
latexmk -pdf proof.tex
~~~

OpenAI Codex (gpt-6.3-astra xhigh) assisted with sources, mathematics, code, checks, figure and drafting. Also used GitHub CLI, curl, jq, arXiv, OpenAlex, Python, SymPy, Matplotlib, TeX Live and Poppler. Technical records are selected redacted excerpts of dated tool inputs and outputs, not a full session transcript. Some inputs are draft excerpts; outputs may be shortened. Local paths and execution wrappers are omitted or normalized; earlier-note denotes the linked prior paper's working directory.

Original text and data CC BY 4.0. Original code Apache-2.0. External works retain their own terms.
