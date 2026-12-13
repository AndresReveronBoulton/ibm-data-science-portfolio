from pathlib import Path
import pandas as pd


def load_raw_file(filepath: str | Path) -> pd.DataFrame:
    # Convertimos la ruta recibida a objeto Path para operar de forma segura
    path = Path(filepath)

    # Comprobamos que el fichero exista antes de leerlo
    if not path.exists():
        raise FileNotFoundError(f"No se encontro el archivo raw: {path}")

    # Obtenemos la extension en minusculas para decidir como leerlo
    suffix = path.suffix.lower()

    # Si es CSV, probamos primero utf-8-sig y luego latin-1 (habitual en ficheros en espanol)
    if suffix == ".csv":
        try:
            df = pd.read_csv(path, sep=None, engine="python", dtype=str, encoding="utf-8-sig")
        except UnicodeDecodeError:
            df = pd.read_csv(path, sep=None, engine="python", dtype=str, encoding="latin-1")

    # Si es Excel (.xlsx o .xls), leemos los valores como texto en esta fase inicial
    elif suffix in [".xlsx", ".xls"]:
        df = pd.read_excel(path, dtype=str)

    # Si el formato no esta soportado, lanzamos un error claro
    else:
        raise ValueError(f"Formato de archivo no soportado: {suffix}")

    # Limpiamos espacios y pasamos nombres de columnas a mayusculas para evitar fallos por formato
    df.columns = [str(col).strip().upper() for col in df.columns]

    # Devolvemos el DataFrame original sin alterar sus registros
    return df
