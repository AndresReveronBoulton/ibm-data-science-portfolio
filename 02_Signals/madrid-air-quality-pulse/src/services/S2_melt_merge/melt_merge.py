import pandas as pd

ID_COLS = ["ESTACION", "MAGNITUD", "PUNTO_MUESTREO", "ANO", "MES", "DIA"]


def wide_to_long(df):
    """
    Entra: df crudo (1 fila = 1 día x estación x magnitud; H01..H24 y V01..V24).
    Sale:  df largo (1 fila = 1 hora) con ID_COLS + hour (1-24), value, valid.
    """
    # Paso 1: melt de H01..H24 -> columnas hour, value
    h_cols = [f"H{h:02d}" for h in range(1, 25)]
    values = df.melt(
        id_vars=ID_COLS,
        value_vars=h_cols,
        var_name="hour",
        value_name="value",
    )

    # Paso 2: melt de V01..V24 -> columnas hour, valid
    v_cols = [f"V{h:02d}" for h in range(1, 25)]
    valids = df.melt(
        id_vars=ID_COLS,
        value_vars=v_cols,
        var_name="hour",
        value_name="valid",
    )

    # Paso 3: convertir "H01".."H24" / "V01".."V24" a entero 1..24 y unir ambos DataFrames
    values["hour"] = values["hour"].str.extract(r"(\d+)$").astype(int)
    valids["hour"] = valids["hour"].str.extract(r"(\d+)$").astype(int)

    merged = pd.merge(values, valids, on=ID_COLS + ["hour"], how="inner")
    return merged



if __name__ == "__main__":
    # Prueba con una fila de juguete (solo corre al ejecutar este archivo)
    toy = pd.DataFrame([{
        "ESTACION": 11, "MAGNITUD": 8, "PUNTO_MUESTREO": "toy",
        "ANO": 2025, "MES": 1, "DIA": 1,
        **{f"H{h:02d}": h * 10 for h in range(1, 25)},
        **{f"V{h:02d}": "V" for h in range(1, 25)},
    }])
    toy.loc[0, "V24"] = "N"
    out = wide_to_long(toy)
    print(out.shape)
    print(out[out["hour"].isin([3, 24])])