"""Extraction of the two UCI wine datasets."""

from __future__ import annotations

import pandas as pd

WINE_URL = "https://archive.ics.uci.edu/ml/machine-learning-databases/wine/wine.data"
WINE_QUALITY_URL = "https://archive.ics.uci.edu/ml/machine-learning-databases/wine-quality/winequality-red.csv"

WINE_COLUMNS = [
    "class", "alcohol", "malic_acid", "ash", "alcalinity_of_ash",
    "magnesium", "total_phenols", "flavanoids", "nonflavanoid_phenols",
    "proanthocyanins", "color_intensity", "hue",
    "od280_od315_of_diluted_wines", "proline",
]


def extract_wine(url: str = WINE_URL) -> pd.DataFrame:
    """Read the UCI wine dataset."""
    return pd.read_csv(url, header=None, names=WINE_COLUMNS)


def extract_wine_quality(url: str = WINE_QUALITY_URL) -> pd.DataFrame:
    """Read the UCI red wine quality dataset."""
    return pd.read_csv(url, sep=";")


def extract_all() -> tuple[pd.DataFrame, pd.DataFrame]:
    """Extract both datasets."""
    return extract_wine(), extract_wine_quality()
