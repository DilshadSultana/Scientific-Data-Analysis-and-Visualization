# Scientific Data Analysis & Visualization

Python plotting exercises using supplied numerical values for two engineering topics: biodiesel process parameters and building energy performance. The repository contains visualization scripts and figures; it does not contain the underlying biodiesel experimental records or DesignBuilder project files.

## Biodiesel Process-Parameter Analysis

Comparative visualization of biodiesel yield for KOH and NaOH catalyst cases across methanol-to-oil molar ratio, catalyst concentration, reaction temperature, reaction time, and Mahogany–Castor blend ratio.

![Biodiesel yield by methanol-to-oil molar ratio](biodiesel-analysis/figures/biodiesel_yield_right_style.svg)

**Files:** [`biodiesel.py`](biodiesel-analysis/biodiesel.py) · [`biodiesel.ipynb`](biodiesel-analysis/biodiesel.ipynb) · [figures](biodiesel-analysis/figures/)

[Project details](biodiesel-analysis/README.md)

## Building Energy Performance

Visualization of monthly solar gains, monthly cooling electricity consumption, annual cooling electricity consumption, and cooling-energy savings across single, double, and aerogel-integrated double glazing configurations.

![Annual cooling electricity by glazing configuration](building-energy-analysis/figures/Annual_Cooling_Electricity.svg)

**Files:** [`design_builder.py`](building-energy-analysis/design_builder.py) · [`design_builder.ipynb`](building-energy-analysis/design_builder.ipynb) · [figures](building-energy-analysis/figures/)

[Project details](building-energy-analysis/README.md)

## Repository layout

```text
.
├── README.md
├── biodiesel-analysis/
│   ├── README.md
│   ├── biodiesel.py
│   ├── biodiesel.ipynb
│   └── figures/
└── building-energy-analysis/
    ├── README.md
    ├── design_builder.py
    ├── design_builder.ipynb
    └── figures/
```

The Python scripts are portable versions of the supplied Colab scripts. They keep the supplied numerical values and plotting logic, save PNG, PDF, and SVG figures into their local `figures/` folders, and omit Colab-only download commands. The notebooks are clean, runnable Jupyter versions built from the portable plotting scripts. Each keeps the plotting code in a main code cell; saved outputs are omitted because the figures are included separately.
