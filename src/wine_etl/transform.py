"""Transformations applied to the wine datasets."""

from __future__ import annotations

import pandas as pd


def transform_wine(df: pd.DataFrame) -> pd.DataFrame:
    """Clean types in the classic wine dataset."""
    result = df.copy()
    result["class"] = result["class"].astype("category")
    result["alcohol"] = result["alcohol"].astype(float)
    return result


def transform_wine_quality(df: pd.DataFrame) -> pd.DataFrame:
    """Clean and enrich the red wine quality dataset."""
    result = df.drop_duplicates().copy()
    result.columns = result.columns.str.lower().str.replace(" ", "_", regex=False)
    result["acid_ratio"] = result["fixed_acidity"] / (result["volatile_acidity"] + 1e-6)
    result["alcohol_density"] = result["alcohol"] / result["density"]
    return result


def transform_all(
    wine_df: pd.DataFrame, wine_quality_df: pd.DataFrame
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Transform both datasets."""
    return transform_wine(wine_df), transform_wine_quality(wine_quality_df)
