# Building Energy Performance

This project visualizes building-energy indicators across single glazing, double glazing, and aerogel-integrated double glazing configurations.

## Indicators visualized

- Monthly solar gains through exterior windows
- Monthly cooling electricity consumption
- Annual cooling electricity consumption
- Cooling-energy savings relative to single glazing

## Figures

**Monthly solar gains through exterior windows**

![Monthly solar gains through exterior windows](figures/Monthly_Solar_Gains.svg)

**Monthly cooling electricity consumption**

![Monthly cooling electricity consumption](figures/Monthly_Cooling_Electricity.svg)

**Annual cooling electricity consumption**

![Annual cooling electricity consumption](figures/Annual_Cooling_Electricity.svg)

**Cooling-energy savings**

![Cooling energy savings](figures/Cooling_Energy_Savings.svg)

## Files

- [`design_builder.py`](design_builder.py) — portable Python plotting script
- [`design_builder.ipynb`](design_builder.ipynb) — Jupyter notebook version
- [`figures/`](figures/) — exported vector SVG figures

## Run

From the repository root:

```bash
python building-energy-analysis/design_builder.py
```

The script saves PNG, PDF, and SVG versions of the figures in `building-energy-analysis/figures/`. Required packages: `numpy`, `pandas`, `matplotlib`, and `seaborn`.

The numerical values are embedded in the supplied script and notebook. No separate DesignBuilder project file or raw simulation export was included in the archive, so these visualizations present the supplied values and do not independently validate the underlying building model or simulation settings.
