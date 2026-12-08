# European Football Data Visualisation

Visual analysis of team performance across Europe's five major football leagues. The project covers general, attacking and defensive indicators through prepared team-season data and Power BI dashboards.

![League offensive statistics](snapshots%20-%20Power%20BI%20Dashboard/League%20-%20Offensive%20Statistics.PNG)

The [Python preprocessing implementation](coursework_data_quality_checks_%26_data_cleaning.py) supports data-quality inspection and transformation. The dataset directory contains original and processed tables, correlation statistics and missing-value summaries.

The maintained extended Python analysis and primary project documentation are available in [European Top Five Leagues](https://github.com/LeonardLeo/Analysing-Europes-Top-5-Leagues-and-Highlighting-Key-Performance-Indicators-for-Success). The local Power BI file is `coursework_visuals.pbix`.


## Explore the browser report

Explore the available leagues and seasons, compare clubs by points, goals and defensive performance, and inspect a club's season history. Matches played count team appearances, not distinct fixtures.

![Desktop browser report](docs/screenshots/desktop.jpg)

### Filtered league comparison

![Club rankings and history for the selected league](docs/screenshots/filtered.jpg)

### Mobile report

<img src="docs/screenshots/mobile.jpg" alt="Mobile league comparison with club history" width="390">

Generate the standalone report locally:

```bash
python interactive_report.py
```

Open `results/explorer.html` in a browser. The report runs offline using the supplied source data. The original Power BI report is available separately; these screenshots show the independently tested browser report, not the Power BI interface.

[Browser validation results](https://github.com/LeonardLeo/European-Football-Data-Visualisation/actions/runs/48046787741)


## Extended Python analysis

The [maintained performance analytics project](https://github.com/LeonardLeo/Analysing-Europes-Top-5-Leagues-and-Highlighting-Key-Performance-Indicators-for-Success) uses the same source CSV and extends this visual presentation with seven analytical figures, league-relative KPI associations and a chronological next-season forecasting experiment. The regression evaluation covers 169 returning-team observations in the final two seasons, with MAE of 0.2243 points per game versus 0.2442 for previous-season persistence. [Verified Python execution](https://github.com/LeonardLeo/Analysing-Europes-Top-5-Leagues-and-Highlighting-Key-Performance-Indicators-for-Success/actions/runs/47798722937).

This repository retains the Power BI presentation and its prepared tables; the Python implementation and reproducible numerical results are maintained in the linked project rather than duplicated here. The PBIX has not been freshly executed in Power BI Desktop.
