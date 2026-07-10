from snowflake.snowpark import functions as F

from claimlake.snowflake_session import create_session


def run_pipeline() -> None:
    session = create_session()
    raw = session.table("CLAIMLAKE.RAW.RAW_HEALTH_INSURANCE")

    clean = (
        raw.filter(F.col("CLAIM") >= 0)
        .filter((F.col("AGE") >= 0) & (F.col("AGE") <= 120))
        .with_column("CLAIM_ID", F.sha2(F.concat_ws(F.lit("|"), F.col("AGE"), F.col("SEX"), F.col("BMI"), F.col("CITY"), F.col("JOB_TITLE"), F.col("CLAIM")), 256))
        .with_column("CUSTOMER_HASH", F.sha2(F.concat_ws(F.lit("|"), F.col("AGE"), F.col("SEX"), F.col("WEIGHT"), F.col("BMI"), F.col("CITY")), 256))
        .with_column("SEX", F.upper(F.trim(F.col("SEX"))))
        .with_column("CITY", F.initcap(F.trim(F.col("CITY"))))
        .with_column("JOB_TITLE", F.initcap(F.trim(F.col("JOB_TITLE"))))
        .with_column("HEREDITARY_DISEASES", F.upper(F.trim(F.col("HEREDITARY_DISEASES"))))
        .with_column("CLAIM_AMOUNT", F.col("CLAIM"))
        .with_column("BMI_BAND", F.when(F.col("BMI") < 18.5, "UNDERWEIGHT").when(F.col("BMI") < 25, "NORMAL").when(F.col("BMI") < 30, "OVERWEIGHT").otherwise("OBESE"))
        .with_column("BLOODPRESSURE_BAND", F.when(F.col("BLOODPRESSURE") < 80, "LOW").when(F.col("BLOODPRESSURE") <= 120, "NORMAL").otherwise("HIGH"))
        .with_column("RISK_SCORE", F.least(F.lit(100), F.iff(F.col("SMOKER"), 25, 0) + F.iff(F.col("DIABETES"), 20, 0) + F.iff(F.col("REGULAR_EX"), -10, 0) + F.iff(F.col("BMI") >= 30, 20, F.iff(F.col("BMI") >= 25, 10, 0)) + F.iff(F.col("BLOODPRESSURE") > 120, 15, 0) + F.iff(F.col("HEREDITARY_DISEASES") != "NODISEASE", 20, 0)))
        .with_column("UPDATED_AT", F.current_timestamp())
    )

    clean.write.mode("overwrite").save_as_table("CLAIMLAKE.CURATED.CLAIMS_CLEAN")
    session.close()


if __name__ == "__main__":
    run_pipeline()
