"""Loading transformed datasets to CSV and PostgreSQL/Neon."""

from __future__ import annotations

import os
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine


def save_csv(df: pd.DataFrame, path: str | Path) -> Path:
    """Save a dataframe to CSV."""
    output = Path(path)
    output.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output, index=False)
    return output


def get_database_engine(database_url: str | None = None) -> Engine:
    """Create a SQLAlchemy engine from an explicit URL or NEON_DATABASE_URL."""
    if database_url is None:
        load_dotenv()
        database_url = os.getenv("NEON_DATABASE_URL")
    if not database_url:
        raise ValueError("NEON_DATABASE_URL is not configured.")
    return create_engine(database_url)


def test_connection(engine: Engine) -> bool:
    """Check that the database connection works."""
    with engine.connect() as conn:
        return conn.execute(text("SELECT 1")).scalar_one() == 1


def load_to_database(
    wine_df: pd.DataFrame,
    wine_quality_df: pd.DataFrame,
    engine: Engine,
) -> None:
    """Replace the two target tables with transformed data."""
    wine_df.to_sql("wine", engine, if_exists="replace", index=False)
    wine_quality_df.to_sql("wine_quality_red", engine, if_exists="replace", index=False)
