"""Command-line entry point for the wine ETL pipeline."""

from __future__ import annotations

import argparse
from pathlib import Path

from .extract import extract_all
from .load import get_database_engine, load_to_database, save_csv, test_connection
from .transform import transform_all


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the wine ETL pipeline.")
    parser.add_argument("--output-dir", default="data", help="Directory for transformed CSV files.")
    parser.add_argument("--load-db", action="store_true", help="Also load transformed data into Neon/PostgreSQL.")
    args = parser.parse_args()

    wine_df, wine_quality_df = extract_all()
    wine_df, wine_quality_df = transform_all(wine_df, wine_quality_df)

    output_dir = Path(args.output_dir)
    save_csv(wine_df, output_dir / "wine_transformed.csv")
    save_csv(wine_quality_df, output_dir / "wine_quality_red_transformed.csv")
    print(f"CSV files saved to {output_dir.resolve()}")

    if args.load_db:
        engine = get_database_engine()
        if not test_connection(engine):
            raise RuntimeError("Database connection test failed.")
        load_to_database(wine_df, wine_quality_df, engine)
        print("Data loaded into tables: wine, wine_quality_red")


if __name__ == "__main__":
    main()
