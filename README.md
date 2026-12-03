# The maximum characteristic height of ternary upper Hessenberg matrices

**Yusuke Saito** · 4 December 2026 · Research preprint

[Read the paper (PDF)](paper/main.pdf) · [日本語解説](README.ja.md) · [Verification code](verify.py)

How large can a coefficient of a characteristic polynomial get when the matrix itself contains only −1, 0 and 1? For normalized upper Hessenberg matrices, Chan and coauthors predicted that the maximum grows like an odd-indexed Fibonacci number divided by a square root. Their numerical estimate of the constant was 0.7701532. [Original article, Conjecture 4.22 and Remark 4.23](https://doi.org/10.1016/j.laa.2020.03.037)

## The result

Let $\tau_n$ denote the largest absolute coefficient of $\det(zI-H)$ over all $n\times n$ matrices with ones on the first subdiagonal, zeros below it, and entries from $\{-1,0,1\}$ on and above the diagonal. With $F_0=0$ and $F_1=1$, we prove

$$
\tau_n=C\frac{F_{2n+1}}{\sqrt{n+1}}\bigl(1+O(n^{-1})\bigr),
\qquad C=\sqrt{\frac{5\sqrt5}{6\pi}}=0.7701528762834347\ldots .
$$

At order 10, for example, the maximum is **2,528**, attained at the coefficient of $z^3$. A single matrix attains the maximum at every order: take all entries on and above the diagonal equal to −1. This extremizer and the sum $F_{2n+1}$ of its polynomial coefficients were established in the original paper. The present proof determines the height of their peak.

## Why the error oscillates

The largest coefficients have degrees near $0.276393\,n$. A polynomial only has integer degrees. The distance between the continuously varying peak and the nearest integer determines the first correction. Write $C_n=\tau_n\sqrt{n+1}/F_{2n+1}$. The paper shows that the limit points of $n(C_n/C-1)$ fill the entire interval from about **−0.29641 to 0.16943**. The original plot uses the reciprocal error, which exchanges the signs of the endpoints.

![Exact scaled errors for dimensions 100 through 600, the predicted parabola, and their residuals](assets/height-error.png)

## Reproduce

Run the numerical checks with Python 3 and the standard library.

```sh
python3 verify.py
```

The script enumerates all 759 normalized matrices of dimensions 1 through 3 by the permutation formula for the determinant. It computes the extremal polynomial with integer arithmetic up to dimension 1,000, checks its Fibonacci coefficient sum, and compares the exact peak to the asymptotic formula. The proof for arbitrary dimension is analytic. [LaTeX source](paper/main.tex)

To regenerate the figure, run `python3 plot_error.py` with Matplotlib installed. To build the paper, change into `paper/` and run `pdflatex main.tex` twice. The figure is included in the repository.

Code is available under the [MIT License](LICENSE). The manuscript and figures are available under [CC BY 4.0](LICENSE-docs).
