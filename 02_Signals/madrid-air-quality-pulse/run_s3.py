from pathlib import Path

from src.services.ingestion_service import load_raw_file
from src.services.S2_melt_merge.melt_merge import wide_to_long
from src.services.S3_filter.filter_service import count_gaps, filter_valid

BASE_DIR = Path(__file__).resolve().parent
CSV_PATH = BASE_DIR / "data" / "raw" / "201200-1-calidad-aire-horario-csv.csv"
STATION = "4"  # paso 2: pon aquí la mejor estación, como texto, por ejemplo "11"

raw = load_raw_file(CSV_PATH)
raw = raw[raw["MAGNITUD"] == "8"]      # solo NO2: S2 trabaja con menos filas
df_long = wide_to_long(raw)
print(count_gaps(df_long).head(8))

if STATION is not None:
    out = filter_valid(df_long, STATION)
    print(out.shape)
    print("sensores:", out["PUNTO_MUESTREO"].nunique())
    print(out["value"].describe())
