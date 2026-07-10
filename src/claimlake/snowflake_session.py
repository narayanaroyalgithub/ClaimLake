from snowflake.snowpark import Session

from claimlake.config import SnowflakeConfig, load_config


def create_session(config: SnowflakeConfig | None = None) -> Session:
    cfg = config or load_config()
    return Session.builder.configs(
        {
            "account": cfg.account,
            "user": cfg.user,
            "password": cfg.password,
            "role": cfg.role,
            "warehouse": cfg.warehouse,
            "database": cfg.database,
            "schema": cfg.schema,
        }
    ).create()

