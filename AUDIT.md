# Checking the omission criterion

## The separating measure

A nonzero continuous complex-linear functional on $C(\Gamma)$ is represented by integration against a finite complex measure. Complex conjugation is not used in the moments. For a finite set $F$ choose an integer $b>\max F$. Multiplication of the measure by $z^b$ shifts an exceptional moment from $n$ to $n-b$. This is reversible since zero is off the curve.

The shifted measure annihilates all nonnegative powers. Pulling back by the boundary Riemann map gives a measure annihilating the disk algebra, using Mergelyan on the **closed Jordan region**. The complement of that region is connected. Neither side requires a length measure on the original curve at this point.

The pole in $1/(\phi(\xi)-\phi(\zeta))$ has coefficient $1/\phi'(\zeta)$, so the Cauchy transform on the disk is $(G\circ\phi)\phi'$. Its product with $\zeta$ equals the Poisson integral of the pulled-back measure. If $G=0$, this integral is identically zero and all Fourier coefficients vanish.

For the converse, each radial measure has bounded norm uniformly in the radius. Replacing the boundary value $\phi(\xi)^n$ by $\phi(r\xi)^n$ therefore costs $o(1)$ for each fixed exponent, including negative ones. The contour in the residue calculation is entirely inside the domain. A single weak-star convergent subsequence gives all moments. Its limit is nonzero when $G$ is nonzero by the Taylor coefficient identity.

## The geometry

Only after obtaining a polynomial does one integrate weighted length. Away from the finite critical set of its primitive, the primitive has local Lipschitz inverse branches. Bounded variation implies rectifiability on each compact subarc there. Conversely a finite weighted integral gives finite length on the same subarcs. Exhaustion and continuity at the endpoints justify the equality of the two quantities, including for a curve of positive planar measure. The proof does not invoke a boundary formula requiring a rectifiable Jordan curve.

## The infinite quantifier

A finite obstruction of degree $d$ makes **every** deletion of $d+1$ distinct exponents impossible. Their translated powers are linearly dependent modulo that obstruction, and their distinct degrees ensure a nonzero polynomial. Thus arbitrarily sparse exponents cannot evade a finite obstruction.

In the other direction, for each fixed target and tolerance, one approximating Laurent polynomial uses only finitely many indices. Keeping those indices is an open condition on the deletion set. The finite deletion hypothesis gives density of each such open set. Baire's theorem applies to the compact metrizable product. This proves existence and genericity, without claiming density survives every infinite deletion.

## Checks and limiting cases

- A rectifiable curve gives $D=1$ and allows no deletion. The full Laurent system is dense by Lemma 2.
- When $D=z-1$, removing any single exponent works, and no pair works.
- For $D=z^2-1$, the residues of two odd powers are equal. Two consecutive powers give independent residues. Cardinality alone does not decide the fate of a prescribed finite set.
- The radial examples of the paper have a single singularity. The threshold in the power-frequency case includes logarithmic divergence at $k=d-1$.
- [check.py](check.py) uses exact polynomial division and checks the jet matrices and ranks for 308 finite cases at two shifts each. These calculations do not verify the complex-analytic argument.
