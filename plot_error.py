"""Rebuild assets/height-error.pdf and .png with Matplotlib."""

from math import sqrt
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from verify import LIMIT_C, distance_to_mode, polynomial_rows, predicted_scaled_error


def main():
    distances, errors, residuals = [], [], []
    for n, row in enumerate(polynomial_rows(600)):
        if n < 100:
            continue
        distance = distance_to_mode(n)
        error = n * ((max(row) / sum(row)) * sqrt(n + 1) / LIMIT_C - 1)
        distances.append(distance)
        errors.append(error)
        residuals.append(error - predicted_scaled_error(distance))

    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "font.size": 9,
        "pdf.fonttype": 42,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.edgecolor": "#647078",
        "axes.linewidth": 0.65,
        "xtick.major.width": 0.6,
        "ytick.major.width": 0.6,
        "xtick.major.size": 3,
        "ytick.major.size": 3,
    })
    fig, (ax, resid) = plt.subplots(
        1, 2, figsize=(7.3, 2.75), gridspec_kw={"width_ratios": [1.8, 1]}
    )
    fig.subplots_adjust(left=0.10, right=0.98, bottom=0.22, top=0.88, wspace=0.38)
    for axes in (ax, resid):
        axes.grid(axis="y", color="#e2e6e8", lw=0.6)
        axes.set_axisbelow(True)
        axes.set_xlim(-0.008, 0.508)
        axes.set_xlabel(r"Distance to nearest integer $d_n$")
    ax.scatter(distances, errors, s=7, c="#006f7a", alpha=0.46, linewidths=0,
               label=r"Exact coefficients, $100\leq n\leq600$")
    grid = [i / 1000 for i in range(501)]
    ax.plot(grid, [predicted_scaled_error(d) for d in grid], c="#9e4919",
            linestyle=(0, (4, 2.4)), lw=1.15, label="Predicted parabola")
    ax.set_title("Scaled height error", loc="left", fontweight="semibold", fontsize=10)
    ax.set_ylabel(r"$n(C_n/C-1)$")
    ax.set_xticks([0, 0.1, 0.2, 0.3, 0.4, 0.5])
    ax.set_ylim(-0.33, 0.22)
    ax.legend(loc="lower left", markerscale=2, frameon=False, fontsize=7.5)
    resid.axhline(0, color="#8b9497", lw=0.8)
    resid.scatter(distances, [1000 * v for v in residuals], s=5,
                  c="#006f7a", alpha=0.40, linewidths=0)
    resid.set_title("Prediction residual", loc="left", fontweight="semibold",
                    fontsize=10)
    resid.set_ylabel(r"Difference ($10^{-3}$)")
    resid.set_xticks([0, 0.25, 0.5])
    out = Path(__file__).resolve().parent / "assets"
    out.mkdir(exist_ok=True)
    fig.savefig(out / "height-error.pdf", metadata={"CreationDate": None})
    fig.savefig(out / "height-error.png", dpi=180, metadata={"Software": "Matplotlib"})
    plt.close(fig)


if __name__ == "__main__":
    main()
