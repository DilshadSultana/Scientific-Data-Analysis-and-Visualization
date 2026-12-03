# Biodiesel Process-Parameter Analysis

This project plots biodiesel-yield values for KOH and NaOH catalyst cases across the process parameters supplied in the source files.

## Parameters visualized

- Methanol-to-oil molar ratio
- Catalyst concentration
- Reaction temperature
- Reaction time
- Mahogany-to-Castor oil blend ratio

The supplied source labels the feedstock blend as **Mahogany–Castor**. These values should not be attributed to a different biodiesel study. The numerical values are embedded in the supplied Python script and notebook; no separate raw-data file was included.

## Files

- [`biodiesel.py`](biodiesel.py) — portable Python plotting script
- [`biodiesel.ipynb`](biodiesel.ipynb) — supplied Jupyter/Colab notebook
- [`figures/`](figures/) — exported vector SVG figures

## Run

From the repository root:

```bash
python biodiesel-analysis/biodiesel.py
```

The script saves the figures in `biodiesel-analysis/figures/`. Required packages: `numpy`, `matplotlib`, and `scipy`.

The smooth PCHIP curves are visual guides between the supplied data points; they are not additional experimental observations. The two blend-ratio plots are saved separately so one does not overwrite the other.
