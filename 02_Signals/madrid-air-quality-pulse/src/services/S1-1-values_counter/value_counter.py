from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[3]
CSV_PATH = BASE_DIR / "data" / "raw" / "201200-1-calidad-aire-horario-csv.csv"

df = pd.read_csv(CSV_PATH, sep=";")

print(df["MAGNITUD"].value_counts().sort_index())   # filas por gas
print(df["V01"].unique())                           # ¿qué flags existen?
print(df["PUNTO_MUESTREO"].nunique())               # sensores distintos

print(df[["ANO", "MES"]].drop_duplicates().sort_values(["ANO", "MES"]).tail(3))

