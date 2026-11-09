"""
Session 13 – Data Visualisation with Seaborn (Part 2)
Standalone script: run with  python mpg_seaborn.py
Expected output files
  mpg_pairplot.png
  mpg_corr.png
  mpg_relplot.png
  mpg_catplot.png
  mpg_displot.png
  mpg_joint.png
"""

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
from pathlib import Path

OUT = Path(__file__).parent


def load_data():
    """Load mpg dataset – local CSV fallback for offline environments."""
    csv_path = OUT / "mpg.csv"
    try:
        df = sns.load_dataset("mpg").dropna()
    except Exception:
        df = pd.read_csv(csv_path).dropna()
    return df


# ── Task 1 ──────────────────────────────────────────────────────────────────
def task1(df):
    """sns.pairplot for mpg, horsepower, weight, acceleration with hue=origin."""
    sns.set_theme(style="darkgrid")
    g = sns.pairplot(
        df[["mpg", "horsepower", "weight", "acceleration", "origin"]],
        hue="origin",
        corner=True,
        plot_kws={"alpha": 0.6},
    )
    g.figure.suptitle("MPG Pairplot by Origin", y=1.01)
    g.savefig(OUT / "mpg_pairplot.png")
    plt.close(g.figure)
    print("Saved mpg_pairplot.png")


# ── Task 2 ──────────────────────────────────────────────────────────────────
def task2(df):
    """Correlation heatmap with upper triangle masked."""
    numeric_df = df.select_dtypes(include="number")
    corr = numeric_df.corr(numeric_only=True)

    mask = np.triu(np.ones_like(corr, dtype=bool))

    fig, ax = plt.subplots(figsize=(9, 7))
    sns.heatmap(
        corr,
        annot=True,
        fmt=".2f",
        cmap="coolwarm",
        vmin=-1,
        vmax=1,
        mask=mask,
        ax=ax,
    )
    ax.set_title("Correlation Matrix (lower triangle)")
    fig.tight_layout()
    fig.savefig(OUT / "mpg_corr.png", dpi=120)
    plt.close(fig)
    print("Saved mpg_corr.png")

    # Column most negatively correlated with mpg (excluding mpg itself)
    mpg_corr = corr["mpg"].drop("mpg").sort_values()
    most_neg = mpg_corr.index[0]
    print(f"Column most negatively correlated with mpg: {most_neg} ({mpg_corr[most_neg]:.4f})")


# ── Task 3 ──────────────────────────────────────────────────────────────────
def task3(df):
    """Three figure-level charts: relplot, catplot, displot."""
    # relplot – line of mpg by model_year with hue=origin
    g1 = sns.relplot(
        data=df,
        x="model_year",
        y="mpg",
        hue="origin",
        kind="line",
        height=4,
        aspect=1.4,
    )
    g1.set_axis_labels("Model Year", "MPG")
    g1.figure.suptitle("MPG Trend by Model Year & Origin", y=1.02)
    g1.savefig(OUT / "mpg_relplot.png")
    plt.close(g1.figure)
    print("Saved mpg_relplot.png")

    # catplot – bar of mean mpg by cylinders with 95% CI
    g2 = sns.catplot(
        data=df,
        x="cylinders",
        y="mpg",
        kind="bar",
        errorbar=("ci", 95),
        height=4,
        aspect=1.4,
    )
    g2.set_axis_labels("Cylinders", "Mean MPG")
    g2.figure.suptitle("Mean MPG by Cylinders (95% CI)", y=1.02)
    g2.savefig(OUT / "mpg_catplot.png")
    plt.close(g2.figure)
    print("Saved mpg_catplot.png")

    # displot – KDE of mpg with hue=origin
    g3 = sns.displot(
        data=df,
        x="mpg",
        hue="origin",
        kind="kde",
        fill=True,
        height=4,
        aspect=1.4,
    )
    g3.set_axis_labels("MPG", "Density")
    g3.figure.suptitle("MPG Distribution by Origin", y=1.02)
    g3.savefig(OUT / "mpg_displot.png")
    plt.close(g3.figure)
    print("Saved mpg_displot.png")


# ── Task 4 ──────────────────────────────────────────────────────────────────
def task4(df):
    """sns.jointplot of weight vs mpg with kind='reg'."""
    g = sns.jointplot(
        data=df,
        x="weight",
        y="mpg",
        kind="reg",
        height=6,
        scatter_kws={"alpha": 0.5},
    )
    g.set_axis_labels("Weight (lbs)", "MPG")
    g.figure.suptitle("Weight vs MPG (regression + marginal histograms)", y=1.01)
    g.savefig(OUT / "mpg_joint.png")
    plt.close(g.figure)
    print("Saved mpg_joint.png")

    # Verify exactly 6 PNGs matching mpg_*.png
    pngs = sorted(OUT.glob("mpg_*.png"))
    print(f"\nFiles matching mpg_*.png ({len(pngs)}):")
    for p in pngs:
        print(f"  {p.name}  ({p.stat().st_size:,} bytes)")
    assert len(pngs) == 6, f"Expected 6 PNG files, found {len(pngs)}"


# ── main ─────────────────────────────────────────────────────────────────────
def main():
    df = load_data()
    print(f"Dataset loaded: {df.shape[0]} rows x {df.shape[1]} cols")
    print(df.head(3).to_string(index=False))

    task1(df)
    task2(df)
    task3(df)
    task4(df)

    print("\nAll checks passed - Session 13 complete.")


if __name__ == "__main__":
    main()
