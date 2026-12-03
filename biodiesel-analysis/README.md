# Biodiesel Process-Parameter Visualization

Python plotting workflow for the biodiesel-yield values embedded in the supplied source files.

## Scope

The source labels the feedstock blend as **Mahogany–Castor**. The values cover KOH and NaOH catalyst comparisons across methanol-to-oil molar ratio, catalyst concentration, reaction temperature, reaction time, and blend ratio. This dataset is not identified in the source as the Jojoba–Sesbania dataset from a separate paper.

## Data provenance

The uploaded archive contained numerical values embedded in Python and Colab files, not a separate raw-data file. Figures generated from these values are visualizations and do not independently validate experimental measurements.

## Reproducibility

From the repository root:

```bash
python -m pip install -r requirements.txt
python biodiesel-analysis/scripts/biodiesel_visualization.py
```

The plotting workflow exports figures to this directory's `figures/` folder. Shape-preserving interpolation is a visual guide between supplied data points, not additional measurements.
