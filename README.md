# Omitting infinitely many Laurent powers on a Jordan curve

**Research draft · Letian Cheng · 18 December 2026**

[Paper](output/pdf/paper.pdf) · [LaTeX](paper.tex) · [Checks](check.py) · [Prior work and branch search](literature/README.md) · [Proof audit](AUDIT.md)

[Problem 7.18 in Hayman and Lingham](https://arxiv.org/pdf/1809.07200#page=166), attributed to Jacob Korevaar, asks when infinitely many integer powers can be removed from the spanning system on a Jordan curve enclosing zero. The norm is the uniform norm on complex continuous functions.

**Proposed answer.** For a Jordan curve $\Gamma$ as above, the following statements are equivalent.

- Some infinite set of exponents can be deleted while retaining density.
- Every finite set of exponents can be deleted while retaining density.
- For every nonzero complex polynomial $P$, one has

$$
\int_{\Gamma}|P(z)|\,d\mathcal H^1(z)=\infty .
$$

- Every nonconstant polynomial has infinite total variation when traced once along the curve.

In the infinite case the admissible deletion sets form a dense countable intersection of open sets in the product of binary choices over the integers. One can delete arbitrarily long consecutive blocks in both tails. This is an existence claim. Deleting a particular infinite set can still destroy density.

In the finite case the maximum number of deletions is the least degree of a nonzero polynomial with finite weighted integral. Theorem 6 gives a local formula and a matrix test. Proposition 3 treats any prescribed set of exponents bounded on one side. Examples realize every finite maximum and the infinite case.

## Verification and priority

The argument derives the finite obstruction from the Riemann map and the Poisson integral. Neither rectifiability nor zero area is assumed. The main step for infinite deletions combines a polynomial quotient of finite dimension with a Baire category argument.

Run `python check.py` with SymPy for exact checks of the matrix criterion. To rebuild the PDF run `python build.py` with pdfLaTeX and the Python packages pypdf, reportlab and PyMuPDF. No program is needed for the proof.

This research draft has not received independent peer review or formal verification. The proof is presented without a priority claim. The full text of several earlier papers on wild Jordan curves was unavailable during the search. Details are in the [literature note](literature/README.md).
