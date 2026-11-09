# Session 13 – Data Visualisation with Seaborn (Part 2)

## Topics Covered
- Pairplot for quick multivariate analysis
- Heatmaps for correlation analysis
- Figure-level APIs: `relplot`, `catplot`, `displot`
- Jointplot (scatter + regression line + marginal histograms)
- Visualising group trends
- Bar charts with confidence intervals

## Files

| File | Description |
|------|-------------|
| `mpg_seaborn.ipynb` | Pre-executed Jupyter notebook |
| `mpg_seaborn.py` | Standalone Python script |
| `mpg.csv` | Seaborn MPG dataset (398 rows, 392 after dropna) |
| `mpg_pairplot.png` | Task 1 – Pairplot of mpg/hp/weight/accel by origin |
| `mpg_corr.png` | Task 2 – Correlation heatmap (lower triangle, coolwarm) |
| `mpg_relplot.png` | Task 3 – Line plot: MPG trend by model year & origin |
| `mpg_catplot.png` | Task 3 – Bar chart: mean MPG by cylinders with 95% CI |
| `mpg_displot.png` | Task 3 – KDE distribution of MPG by origin |
| `mpg_joint.png` | Task 4 – Jointplot: weight vs MPG (regression + marginals) |

## Dataset
Seaborn `mpg` dataset — 398 rows total, **392 rows** after `dropna()`.

| Column | Type | Description |
|--------|------|-------------|
| mpg | float64 | Fuel efficiency (miles per gallon) |
| cylinders | int64 | Number of engine cylinders |
| displacement | float64 | Engine displacement (cu. inches) |
| horsepower | float64 | Engine horsepower |
| weight | int64 | Vehicle weight (lbs) |
| acceleration | float64 | 0–60 mph time (seconds) |
| model_year | int64 | Model year (70–82, i.e. 1970–1982) |
| origin | str | Country: usa, europe, japan |
| name | str | Car name |

## Key Findings
- **Most negatively correlated with mpg:** `weight` (r = −0.83) — heavier cars are significantly less fuel-efficient
- Fuel efficiency improved steadily from model year 70 → 82 across all origins
- Japanese cars (japan) lead in fuel efficiency; US cars (usa) have the lowest average mpg

## How to Run

```bash
python mpg_seaborn.py
```

All 6 chart PNGs are generated and verified automatically (`Path('.').glob('mpg_*.png')`).

## API Reference

| Function | Level | Returns | Use case |
|----------|-------|---------|----------|
| `sns.pairplot()` | Figure | `PairGrid` | Multivariate distribution overview |
| `sns.heatmap()` | Axes | `Axes` | Correlation / confusion matrices |
| `sns.relplot()` | Figure | `FacetGrid` | Line/scatter with faceting |
| `sns.catplot()` | Figure | `FacetGrid` | Categorical comparisons + CI |
| `sns.displot()` | Figure | `FacetGrid` | Distribution with faceting |
| `sns.jointplot()` | Figure | `JointGrid` | Bivariate + marginal distributions |
