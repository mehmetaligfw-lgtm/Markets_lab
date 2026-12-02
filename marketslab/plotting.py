"""One shared chart style so every figure in the repo looks like it came from the same desk."""

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

NAVY = "#1f3b57"
TEAL = "#2a9d8f"
ORANGE = "#e76f51"
GOLD = "#c9a227"
GREY = "#8d99ae"
RED = "#c0392b"
LIGHT = "#edf2f4"


def setup():
    plt.rcParams.update({
        "figure.figsize": (10, 5.6),
        "figure.dpi": 110,
        "savefig.dpi": 160,
        "savefig.bbox": "tight",
        "font.family": "DejaVu Sans",
        "font.size": 10.5,
        "axes.titlesize": 13,
        "axes.titleweight": "bold",
        "axes.titlelocation": "left",
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": True,
        "grid.alpha": 0.25,
        "legend.frameon": False,
        "text.usetex": False,
        "axes.formatter.use_mathtext": False,
        "text.parse_math": False,
    })


def source_note(fig, text):
    """Small grey source line at the bottom left, the way bank research charts do it."""
    fig.text(0.01, -0.02, text, fontsize=8, color=GREY, ha="left", va="top")


def save(fig, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path)
    plt.close(fig)
    return path
