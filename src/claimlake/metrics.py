from claimlake.snowflake_session import create_session


KPI_QUERIES = {
    "denial_rate": """
        SELECT CITY, ROUND(AVG(CLAIM_AMOUNT), 2) AS AVG_CLAIM_AMOUNT, ROUND(AVG(RISK_SCORE), 2) AS AVG_RISK_SCORE
        FROM CLAIMLAKE.CURATED.CLAIMS_CLEAN
        GROUP BY CITY
        ORDER BY AVG_CLAIM_AMOUNT DESC
    """,
    "provider_outliers": """
        SELECT CITY, CLAIM_COUNT, AVG_CLAIM_AMOUNT, AVG_RISK_SCORE
        FROM CLAIMLAKE.ANALYTICS.DIM_CITY
        WHERE AVG_CLAIM_AMOUNT > (
            SELECT PERCENTILE_CONT(0.95) WITHIN GROUP (ORDER BY AVG_CLAIM_AMOUNT)
            FROM CLAIMLAKE.ANALYTICS.DIM_CITY
        )
        ORDER BY AVG_CLAIM_AMOUNT DESC
    """,
}


def print_kpis() -> None:
    session = create_session()
    for name, sql in KPI_QUERIES.items():
        print(f"\n{name}")
        session.sql(sql).show()
    session.close()


if __name__ == "__main__":
    print_kpis()
