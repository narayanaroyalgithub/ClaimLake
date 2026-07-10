from dataclasses import dataclass
import os

from dotenv import load_dotenv


@dataclass(frozen=True)
class SnowflakeConfig:
    account: str
    user: str
    password: str
    role: str
    warehouse: str
    database: str
    schema: str


def load_config() -> SnowflakeConfig:
    load_dotenv()
    return SnowflakeConfig(
        account=os.environ["SNOWFLAKE_ACCOUNT"],
        user=os.environ["SNOWFLAKE_USER"],
        password=os.environ["SNOWFLAKE_PASSWORD"],
        role=os.getenv("SNOWFLAKE_ROLE", "CLAIMLAKE_ROLE"),
        warehouse=os.getenv("SNOWFLAKE_WAREHOUSE", "CLAIMLAKE_WH"),
        database=os.getenv("SNOWFLAKE_DATABASE", "CLAIMLAKE"),
        schema=os.getenv("SNOWFLAKE_SCHEMA", "ANALYTICS"),
    )

