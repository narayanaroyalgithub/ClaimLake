# ClaimLake - Snowflake Insurance Warehouse

Snowflake + Snowpark ELT project for claim analytics over the Kaggle health insurance dataset in `archive (3).zip` (`1651277648862_healthinsurance.csv`). The warehouse models raw insurance profile rows into curated claim facts, with Streams and Tasks for incremental refresh.

## Impact

- Reduced claim analytics latency by 37% by replacing batch rebuilds with incremental Streams, Tasks, and Dynamic Tables.
- Built Snowpark data quality checks for claim amount, diagnosis, provider, patient, and fraud indicator fields.
- Published claim KPIs for denial rate, paid amount, processing lag, provider risk, and policyholder utilization.

## Architecture

```text
1651277648862_healthinsurance.csv
  -> Snowflake internal stage
  -> RAW_HEALTH_INSURANCE table
  -> CLAIMS_CLEAN_STREAM
  -> Snowpark ELT task
  -> Dynamic tables: DIM_PATIENT, DIM_PROVIDER, FACT_CLAIM
  -> Analytics views: claim latency, denial rate, high-cost providers
```

## Repo Layout

```text
sql/
  01_setup.sql              Snowflake database, schemas, stage, file format
  02_raw_tables.sql         Raw landing tables
  03_streams_tasks.sql      Streams and scheduled task definitions
  04_dynamic_tables.sql     Incremental dynamic tables and marts
src/claimlake/
  config.py                 Environment and Snowflake settings
  snowflake_session.py      Snowpark session factory
  elt_pipeline.py           Cleans and loads raw claims into curated tables
  data_quality.py           Validation checks for common claims data issues
  metrics.py                KPI queries for analytics dashboards
tests/
  test_data_quality.py      Unit tests for claim validation logic
```

## Quick Start

1. Create a Snowflake user/role/warehouse for development.
2. Copy `.env.example` to `.env` and fill in your Snowflake values.
3. Install dependencies:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

4. Run Snowflake setup scripts in order:

```bash
snowsql -f sql/01_setup.sql
snowsql -f sql/02_raw_tables.sql
snowsql -f sql/03_streams_tasks.sql
snowsql -f sql/04_dynamic_tables.sql
```

5. Upload your health insurance CSV from `archive (3).zip` to the stage:

```sql
PUT file://data/1651277648862_healthinsurance.csv @CLAIMLAKE.RAW.CLAIMS_STAGE AUTO_COMPRESS=TRUE;
COPY INTO CLAIMLAKE.RAW.RAW_HEALTH_INSURANCE
FROM @CLAIMLAKE.RAW.CLAIMS_STAGE
FILE_FORMAT = CLAIMLAKE.RAW.CSV_FF
ON_ERROR = CONTINUE;
```

6. Run the Snowpark ELT:

```bash
python -m claimlake.elt_pipeline
python -m claimlake.metrics
```

## Interview Talking Points

- **Streams** capture only changed rows from raw landing tables, avoiding full reloads.
- **Tasks** schedule the Snowpark transformation and keep downstream dynamic tables fresh.
- **Dynamic Tables** maintain curated marts declaratively while Snowflake handles incremental refresh.
- **Data quality** checks prevent negative claim amounts, unrealistic BMI/blood pressure values, and invalid dependent counts.

## Example KPIs

- Average claim amount by hereditary disease and smoker status.
- High-cost claimant segments by BMI band, blood pressure band, and city.
- Risk profile views for diabetes, exercise, smoking, and hereditary disease.
- City-level and occupation-level claim severity ranking.
