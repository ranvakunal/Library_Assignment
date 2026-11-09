# Session 12 – Data Visualisation with Seaborn (Part 1)

## Topics Covered
- Introduction to Seaborn
- Axes-level vs Figure-level APIs
- Distribution plots: `histplot`, `kdeplot`, `displot`
- Categorical plots: `countplot`, `boxplot`, `violinplot`
- Styling & themes: `darkgrid`, `whitegrid`

## Files

| File | Description |
|------|-------------|
| `penguin_seaborn.ipynb` | Pre-executed Jupyter notebook |
| `penguin_seaborn.py` | Standalone Python script |
| `penguins.csv` | Seaborn penguins dataset (344 rows) |
| `penguin_hist.png` | Task 1 – Body mass histplot with KDE by species |
| `flipper_axes_level.png` | Task 2 – Flipper length axes-level kdeplot |
| `flipper_figure_level.png` | Task 2 – Flipper length figure-level displot (col=island) |
| `penguin_categorical.png` | Task 3 – One-row panel (countplot, boxplot, violinplot) |
| `penguin_darkgrid.png` | Task 4 – Panel with darkgrid theme |
| `penguin_whitegrid.png` | Task 4 – Panel with whitegrid theme |

## Dataset
Seaborn `penguins` dataset — 344 rows total, **333 rows** after `dropna()`.

| Column | Description |
|--------|-------------|
| species | Adelie, Chinstrap, Gentoo |
| island | Torgersen, Biscoe, Dream |
| bill_length_mm | Bill length in millimetres |
| bill_depth_mm | Bill depth in millimetres |
| flipper_length_mm | Flipper length in millimetres |
| body_mass_g | Body mass in grams |
| sex | Male / Female |

## How to Run

```bash
python penguin_seaborn.py
```

All 6 chart PNGs are generated and verified automatically.

## Key Concepts

### Axes-level vs Figure-level API

| Property | Axes-level (`kdeplot`) | Figure-level (`displot`) |
|----------|------------------------|--------------------------|
| Return type | `matplotlib.axes.Axes` | `seaborn.axisgrid.FacetGrid` |
| Accepts `ax=` | Yes | No |
| Multi-plot support | Manual | Built-in (`col=`, `row=`) |
| Tight layout | Manual | Automatic |

### Theme comparison
- `darkgrid` – grey background with white grid lines (default)
- `whitegrid` – white background with grey grid lines (great for print)
