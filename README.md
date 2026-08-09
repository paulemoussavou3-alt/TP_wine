# Wine ETL

Projet ETL basé sur les deux jeux de données UCI Wine et Wine Quality (rouge).

## Architecture

```text
TON_PROJET/
├── pyproject.toml
├── README.md
├── LICENSE
├── .gitignore
├── .env.example
├── src/
│   └── wine_etl/
│       ├── __init__.py
│       ├── extract.py
│       ├── transform.py
│       ├── load.py
│       └── cli.py
├── tests/
│   └── test_transform.py
├── notebooks/
│   └── TP_ETL.ipynb
└── data/
    ├── wine_transformed.csv
    └── wine_quality_red_transformed.csv
```

## Installation

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# Linux/macOS: source .venv/bin/activate
pip install -e ".[dev]"
```

## Configuration de Neon/PostgreSQL

Copier `.env.example` vers `.env` puis renseigner `NEON_DATABASE_URL`.
Ne jamais versionner `.env`.

## Exécution

Générer les CSV transformés :

```bash
wine-etl
```

Ou :

```bash
python -m wine_etl.cli
```

Générer les CSV et charger les tables PostgreSQL/Neon :

```bash
wine-etl --load-db
```

Les tables créées sont `wine` et `wine_quality_red`.

## Tests

```bash
pytest
```
