# Scientific Data Analysis & Visualization

Python-based visualization workflows for two engineering research datasets: biodiesel process parameters and building energy performance.

## Projects

- **[Biodiesel process-parameter visualization](biodiesel-analysis/README.md)** — KOH/NaOH yield comparisons across methanol-to-oil ratio, catalyst concentration, reaction temperature, reaction time, and Mahogany–Castor blend ratio.
- **[Building energy performance visualization](building-energy-analysis/README.md)** — monthly solar gains, monthly and annual cooling electricity, and cooling-energy savings across three glazing configurations.

The original four Google Colab source files are preserved in `original_colab_files/`. The supplied archive contained embedded numerical values, not separate raw experimental datasets or DesignBuilder model exports.

## Data provenance and limitations

The biodiesel source labels its blend dataset **Mahogany–Castor**; it is not identified as the Jojoba–Sesbania dataset from a separate paper. The plots visualize values embedded in the supplied source files and do not independently validate experimental measurements or building simulation results. See each project README for details.

## Reproducibility

Python 3.10+ is recommended.

```bash
python -m pip install -r requirements.txt
python biodiesel-analysis/scripts/biodiesel_visualization.py
python building-energy-analysis/scripts/building_energy_visualization.py
python -m unittest discover -s tests
```

## Citation and reuse

See [CITATION.cff](CITATION.cff). No license is declared; please contact the repository owner before reusing the code or figures.
