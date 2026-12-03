# Building Energy Performance Visualization

Python plotting workflow for comparing building-energy indicators across single glazing, double glazing, and aerogel-integrated double glazing.

## Visualizations

- Monthly solar gains through exterior windows
- Monthly cooling electricity consumption
- Annual cooling electricity consumption
- Cooling-energy savings relative to single glazing

## Data provenance and limitations

The numerical values are embedded in the supplied Python and Colab files. The uploaded archive did not include the DesignBuilder model file or raw simulation exports. The figures therefore visualize the supplied values and do not independently validate the underlying building model or simulation settings.

## Reproducibility

From the repository root:

```bash
python -m pip install -r requirements.txt
python building-energy-analysis/scripts/building_energy_visualization.py
```

Figures are exported to this directory's `figures/` folder.
