# Diccionario maestro con los contaminantes oficiales del Ayuntamiento de Madrid
# La clave (entero) es el codigo MAGNITUD que aparece en los ficheros de calidad del aire
POLLUTANT_CATALOG = {
    # Codigo 1: Dioxido de azufre en microgramos por metro cubico
    1: {"symbol": "SO2", "name": "Dioxido de Azufre", "kind": "gas", "unit": "ug/m3"},
    # Codigo 6: Monoxido de carbono en miligramos por metro cubico
    6: {"symbol": "CO", "name": "Monoxido de Carbono", "kind": "gas", "unit": "mg/m3"},
    # Codigo 7: Monoxido de nitrogeno en microgramos por metro cubico
    7: {"symbol": "NO", "name": "Monoxido de Nitrogeno", "kind": "gas", "unit": "ug/m3"},
    # Codigo 8: Dioxido de nitrogeno (contaminante inicial objetivo)
    8: {"symbol": "NO2", "name": "Dioxido de Nitrogeno", "kind": "gas", "unit": "ug/m3"},
    # Codigo 9: Particulas finas menores de 2.5 micras
    9: {"symbol": "PM25", "name": "Particulas < 2.5 um", "kind": "particle", "unit": "ug/m3"},
    # Codigo 10: Particulas menores de 10 micras
    10: {"symbol": "PM10", "name": "Particulas < 10 um", "kind": "particle", "unit": "ug/m3"},
    # Codigo 12: Oxidos de nitrogeno totales
    12: {"symbol": "NOX", "name": "Oxidos de Nitrogeno", "kind": "gas", "unit": "ug/m3"},
    # Codigo 14: Ozono troposferico
    14: {"symbol": "O3", "name": "Ozono", "kind": "gas", "unit": "ug/m3"},
}


def get_pollutant_info(magnitude_code: int) -> dict:
    # Convertimos el codigo a entero por si llega como texto desde un CSV
    code_int = int(magnitude_code)

    # Validamos que el codigo exista en el catalogo antes de devolverlo
    if code_int not in POLLUTANT_CATALOG:
        raise ValueError(
            f"Codigo de magnitud {code_int} no soportado. "
            f"Disponibles: {sorted(POLLUTANT_CATALOG.keys())}"
        )

    # Devolvemos una copia para proteger el diccionario original
    return POLLUTANT_CATALOG[code_int].copy()
