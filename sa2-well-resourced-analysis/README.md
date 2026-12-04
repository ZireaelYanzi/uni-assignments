# Greater Sydney SA2 "Well-Resourced" Analysis (DATA2001, group project)

Group Class15Group9. We built a spatial database for Greater Sydney's SA2 (Statistical Area Level 2) regions and computed a composite score of how well-resourced each region is.

## What we did

- Loaded and cleaned ABS SA2 boundaries, NSW school catchments, business counts, public transport stops, population and income data with **GeoPandas/pandas**. All geometries were reprojected to GDA94 (EPSG:4283).
- Designed a **PostgreSQL + PostGIS** schema (`Assignment.sql`) with GiST spatial indexes and ingested the data through SQLAlchemy.
- Pulled points of interest for selected SA4 regions from the **NSW POI ArcGIS REST API**.
- Calculated per-region metrics with spatial SQL: businesses per 1,000 people, stop counts (`ST_Contains`), school catchments per young person and POIs. These were standardised and combined into a single score.
- Analysed how the score relates to median income and presented the findings in a report.

## Tech

Python · GeoPandas · pandas · SQLAlchemy/psycopg2 · PostgreSQL/PostGIS · requests · matplotlib · Jupyter

## Files

- `Assignment.ipynb`: data cleaning, ingestion, metrics, scoring and analysis
- `Assignment.sql`: database schema
- `Greater Sydney SA2 Well-Resourced Analysis.pdf`: final report with results and discussion

## Running

The source datasets (SA2 shapefile, catchments, `Businesses.csv`, `Stops.txt`, `Population.csv`, `Income.csv`) are not included. The notebook reads database settings from a `Credentials.json` that is not committed. It should contain `host`, `port`, `user`, `password` and optionally `poi_api_key`.
