# Biodiesel Process-Parameter Analysis

This project visualizes biodiesel yield for KOH and NaOH catalyst cases across the process parameters included in the supplied source files.

## Parameters visualized

- Methanol-to-oil molar ratio
- Catalyst concentration
- Reaction temperature
- Reaction time
- Mahogany-to-Castor oil blend ratio

The supplied source labels the feedstock blend as **Mahogany–Castor**. The numerical values are embedded in the supplied Python script and notebook; no separate raw-data file was included.

## Figures

**Methanol-to-oil molar ratio**

![Biodiesel yield against methanol-to-oil molar ratio](figures/biodiesel_yield_right_style.svg)

**Catalyst concentration**

![Biodiesel yield against catalyst concentration](figures/biodiesel_catalyst_concentration_optimization.svg)

**Reaction temperature**

![Biodiesel yield against reaction temperature](figures/biodiesel_reaction_temperature_optimization.svg)

**Reaction time**

![Biodiesel yield against reaction time](figures/biodiesel_reaction_time_optimization.svg)

**Mahogany–Castor blend ratio**

![Biodiesel yield against Mahogany–Castor blend ratio](figures/biodiesel_feedstock_blend_ratio_optimization.svg)

**Mahogany–Castor blend ratio at 6:1 methanol-to-oil ratio**

![Biodiesel yield against blend ratio at 6 to 1 methanol-to-oil ratio](figures/biodiesel_feedstock_blend_ratio_optimization_6to1.svg)

## Files

- [`biodiesel.py`](biodiesel.py) — portable Python plotting script
- [`biodiesel.ipynb`](biodiesel.ipynb) — Jupyter notebook version
- [`figures/`](figures/) — exported vector SVG figures

## Run

From the repository root:

```bash
python biodiesel-analysis/biodiesel.py
```

The script saves PNG, PDF, and SVG versions of the figures in `biodiesel-analysis/figures/`. Required packages: `numpy`, `matplotlib`, and `scipy`.

The smooth PCHIP curves are visual guides between the supplied data points; they are not additional experimental observations. The two blend-ratio plots are saved separately so one does not overwrite the other.
