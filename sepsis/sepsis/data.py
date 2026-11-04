import pandas as pd
from sepsis.config import SEPSIS_PARQUET

CIBLE = "SepsisLabel"
COLS_CONTINUES = ["HR", "O2Sat", "Temp", "SBP", "MAP", "DBP", "Resp", "Platelets",
                  "WBC", "Creatinine", "Lactate", "Bilirubin_total", "Age",
                  "ICULOS", "HospAdmTime"]


def charger_donnees_propres():
    """Charge les données et limite les valeurs aberrantes (bornes calculées sur le train)."""
    df = pd.read_parquet(SEPSIS_PARQUET)
    features = [c for c in df.columns
                if c != CIBLE and pd.api.types.is_numeric_dtype(df[c])]
    train = df[df["split"] == "train"]

    q1 = train[COLS_CONTINUES].quantile(0.25)
    q3 = train[COLS_CONTINUES].quantile(0.75)
    iqr = q3 - q1
    bas, haut = q1 - 3 * iqr, q3 + 3 * iqr
    for c in ["Lactate", "Bilirubin_total"]:
        bas[c] = train[c].quantile(0.001)
        haut[c] = train[c].quantile(0.999)

    df[COLS_CONTINUES] = df[COLS_CONTINUES].clip(lower=bas, upper=haut, axis=1)
    return df, features