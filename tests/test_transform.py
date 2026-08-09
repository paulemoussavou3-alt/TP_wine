import pandas as pd

from wine_etl.transform import transform_wine, transform_wine_quality


def test_transform_wine_types():
    df = pd.DataFrame({"class": [1, 2], "alcohol": [14, 13.5]})
    result = transform_wine(df)
    assert str(result["class"].dtype) == "category"
    assert result["alcohol"].dtype == "float64"


def test_transform_wine_quality_removes_duplicates_and_adds_features():
    df = pd.DataFrame(
        {
            "fixed acidity": [7.4, 7.4],
            "volatile acidity": [0.7, 0.7],
            "alcohol": [9.4, 9.4],
            "density": [0.9978, 0.9978],
        }
    )
    result = transform_wine_quality(df)
    assert len(result) == 1
    assert "acid_ratio" in result.columns
    assert "alcohol_density" in result.columns
    assert result.loc[0, "acid_ratio"] > 10
