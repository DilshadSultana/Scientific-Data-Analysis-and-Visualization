# Building Energy Performance

This project visualizes building-energy indicators across single glazing, double glazing, and aerogel-integrated double glazing configurations.

## Indicators visualized

- Monthly solar gains through exterior windows
- Monthly cooling electricity consumption
- Annual cooling electricity consumption
- Cooling-energy savings relative to single glazing

## Files

- [`design_builder.py`](design_builder.py) — portable Python plotting script
- [`design_builder.ipynb`](design_builder.ipynb) — supplied Jupyter/Colab notebook
- [`figures/`](figures/) — exported vector SVG figures

## Run

From the repository root:

```bash
python building-energy-analysis/design_builder.py
```

The script saves the figures in `building-energy-analysis/figures/`. Required packages: `numpy`, `pandas`, `matplotlib`, and `seaborn`.

The numerical values are embedded in the supplied script and notebook. No separate DesignBuilder project file or raw simulation export was included in the archive, so these visualizations present the supplied values and do not independently validate the underlying building model or simulation settings.
