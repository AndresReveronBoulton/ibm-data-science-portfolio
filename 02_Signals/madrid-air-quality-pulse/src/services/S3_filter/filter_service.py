import pandas as pd


def count_gaps(df_long, magnitude="8"):
    """
    Entra: df largo (salida de S2) y una magnitud como texto ("8" = NO2).
    Sale:  tabla por estación con huecos (horas N), horas totales y % de huecos,
           ordenada de menos a más huecos.
    """
    gas = df_long[df_long["MAGNITUD"] == magnitude]
    # Se cuenta con True/False por fila para que salgan también
    # las estaciones con 0 huecos (las mejores).
    is_gap = gas["valid"] == "N"
    out = is_gap.groupby(gas["ESTACION"]).agg(["sum", "count"])
    out.columns = ["huecos", "horas"]
    out["pct"] = out["huecos"] / out["horas"] * 100
    return out.sort_values("pct").round({"pct": 2})


def filter_valid(df_long, station, magnitude="8"):
    """
    Entra: df largo (salida de S2), una estación y una magnitud (texto).
    Sale:  solo las filas de esa estación y magnitud con valid == "V",
           con la columna value convertida a número.
    """
    mask = (
        (df_long["ESTACION"] == station)
        & (df_long["MAGNITUD"] == magnitude)
        & (df_long["valid"] == "V")
    )
    out = df_long[mask].copy()
    out["value"] = pd.to_numeric(out["value"])
    return out


if __name__ == "__main__":
    # Prueba de juguete: 2 estaciones de NO2 y una fila de otro gas
    toy = pd.DataFrame({
        "ESTACION": ["11"] * 4 + ["24"] * 4 + ["11"],
        "MAGNITUD": ["8"] * 8 + ["7"],
        "hour": [1, 2, 3, 4, 1, 2, 3, 4, 1],
        "value": ["10", "20", "30", "40", "5", "6", "7", "8", "99"],
        "valid": ["V", "V", "N", "V", "N", "N", "V", "V", "V"],
    })
    print(count_gaps(toy))
    res = filter_valid(toy, "11")
    print(res)
    print(res["value"].dtype)