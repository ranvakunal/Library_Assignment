"""
Session 12 – Data Visualisation with Seaborn (Part 1)
Standalone script: run with  python penguin_seaborn.py
Expected output files
  penguin_hist.png
  flipper_axes_level.png
  flipper_figure_level.png
  penguin_categorical.png
  penguin_darkgrid.png
  penguin_whitegrid.png
"""

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from pathlib import Path

OUT = Path(__file__).parent


# ── Task 1 ──────────────────────────────────────────────────────────────────
def task1(df):
    """sns.histplot of body_mass_g with hue=species, bins=25, kde=True."""
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.histplot(data=df, x="body_mass_g", hue="species",
                 bins=25, kde=True, ax=ax)
    ax.set_title("Body Mass Distribution by Species")
    ax.set_xlabel("Body Mass (g)")
    ax.set_ylabel("Count")
    fig.tight_layout()
    fig.savefig(OUT / "penguin_hist.png", dpi=120)
    plt.close(fig)
    print("Saved penguin_hist.png")


# ── Task 2 ──────────────────────────────────────────────────────────────────
def task2(df):
    """Axes-level kdeplot vs figure-level displot for flipper_length_mm."""
    # Axes-level
    fig, ax = plt.subplots(figsize=(8, 5))
    for species, grp in df.groupby("species"):
        sns.kdeplot(data=grp, x="flipper_length_mm",
                    fill=True, label=species, ax=ax)
    ax.set_title("Flipper Length KDE – axes-level (kdeplot)")
    ax.set_xlabel("Flipper Length (mm)")
    ax.legend(title="Species")
    fig.tight_layout()
    fig.savefig(OUT / "flipper_axes_level.png", dpi=120)
    plt.close(fig)
    print("Saved flipper_axes_level.png")
    print(f"Type returned by axes-level call: {type(ax)}")

    # Figure-level
    g = sns.displot(data=df, x="flipper_length_mm",
                    kind="kde", hue="species",
                    fill=True, col="island",
                    height=4, aspect=1.1)
    g.set_titles("Island: {col_name}")
    g.set_axis_labels("Flipper Length (mm)", "Density")
    g.figure.suptitle("Flipper Length KDE – figure-level (displot)", y=1.02)
    g.figure.savefig(OUT / "flipper_figure_level.png",
                     dpi=120, bbox_inches="tight")
    plt.close(g.figure)
    print("Saved flipper_figure_level.png")
    print(f"Type returned by figure-level call: {type(g)}")


# ── Task 3 ──────────────────────────────────────────────────────────────────
def task3(df):
    """One-row panel: countplot | boxplot | violinplot."""
    fig, axes = plt.subplots(1, 3, figsize=(15, 4))

    sns.countplot(data=df, x="island", hue="species", ax=axes[0])
    axes[0].set_title("Penguin Count by Island & Species")
    axes[0].set_xlabel("Island")
    axes[0].set_ylabel("Count")

    sns.boxplot(data=df, x="species", y="body_mass_g", ax=axes[1])
    axes[1].set_title("Body Mass by Species")
    axes[1].set_xlabel("Species")
    axes[1].set_ylabel("Body Mass (g)")

    sns.violinplot(data=df, x="sex", y="bill_length_mm", ax=axes[2])
    axes[2].set_title("Bill Length by Sex")
    axes[2].set_xlabel("Sex")
    axes[2].set_ylabel("Bill Length (mm)")

    fig.tight_layout()
    fig.savefig(OUT / "penguin_categorical.png", dpi=120)
    plt.close(fig)
    print("Saved penguin_categorical.png")


# ── Task 4 ──────────────────────────────────────────────────────────────────
def make_panel(style: str, filename: str):
    """Draw the 3-panel figure under the given Seaborn theme and save it."""
    sns.set_theme(style=style)

    csv_path = OUT / "penguins.csv"
    try:
        df = sns.load_dataset("penguins").dropna()
    except Exception:
        df = pd.read_csv(csv_path).dropna()

    fig, axes = plt.subplots(1, 3, figsize=(15, 4))

    sns.countplot(data=df, x="island", hue="species", ax=axes[0])
    axes[0].set_title("Penguin Count by Island & Species")
    axes[0].set_xlabel("Island")
    axes[0].set_ylabel("Count")

    sns.boxplot(data=df, x="species", y="body_mass_g", ax=axes[1])
    axes[1].set_title("Body Mass by Species")
    axes[1].set_xlabel("Species")
    axes[1].set_ylabel("Body Mass (g)")

    sns.violinplot(data=df, x="sex", y="bill_length_mm", ax=axes[2])
    axes[2].set_title("Bill Length by Sex")
    axes[2].set_xlabel("Sex")
    axes[2].set_ylabel("Bill Length (mm)")

    fig.suptitle(f"Seaborn theme: {style}", fontsize=14)
    fig.tight_layout()
    fig.savefig(OUT / filename, dpi=120)
    plt.close(fig)
    print(f"Saved {filename}")


# ── main ─────────────────────────────────────────────────────────────────────
def main():
    # Load data – use local CSV if network is unavailable (sandbox / offline)
    csv_path = OUT / "penguins.csv"
    try:
        df = sns.load_dataset("penguins").dropna()
    except Exception:
        df = pd.read_csv(csv_path).dropna()
    assert len(df) == 333, f"Expected 333 rows, got {len(df)}"
    print(f"Dataset loaded: {len(df)} rows, {df.shape[1]} columns")
    print(df.head(3).to_string(index=False))

    # Reset to default theme for tasks 1-3
    sns.set_theme(style="darkgrid")

    task1(df)
    task2(df)
    task3(df)

    # Task 4 – themed panels
    make_panel("darkgrid",  "penguin_darkgrid.png")
    make_panel("whitegrid", "penguin_whitegrid.png")

    # Verify all 6 PNGs exist
    expected = [
        "penguin_hist.png",
        "flipper_axes_level.png",
        "flipper_figure_level.png",
        "penguin_categorical.png",
        "penguin_darkgrid.png",
        "penguin_whitegrid.png",
    ]
    for fname in expected:
        p = OUT / fname
        assert p.exists(), f"Missing file: {fname}"
        print(f"  OK {fname}  ({p.stat().st_size:,} bytes)")

    print("\nAll checks passed – Session 12 complete.")


if __name__ == "__main__":
    main()
