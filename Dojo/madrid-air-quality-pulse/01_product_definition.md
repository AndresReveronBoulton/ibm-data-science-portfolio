1. MI OBJETIVO
# 01. Product Definition — Madrid Air Quality Pulse

Qué es el $\text{NO}_2$: un gas contaminante (dióxido de nitrógeno) asociado principalmente a combustión —en entornos urbanos como Madrid, muy vinculado al tráfico rodado— y a procesos que irritan las vías respiratorias 
y participan en reacciones fotoquímicas atmosféricas.

Qué mide una estación: concentra gases o partículas en el aire ambiente de un punto concreto mediante sensores/analizadores automáticos, no la contaminación media uniforme 
de toda la ciudad.Unidades ($\mu\text{g/m}^3$): microgramos por metro cúbico; expresa la masa del contaminante presente en un volumen dado de aire.Medición horaria: el valor reportado para una franja/hora resume el 
comportamiento de ese periodo (no es un instante aislado de un segundo, sino una agregación horaria).

Distribución de estaciones en Madrid: la red municipal distribuye estaciones por distintas zonas de la ciudad (tráfico, 
fondo urbano, parques/zonas periféricas) con entornos distintos; elegir una no debe hacerse "por fama" o centralidad, sino por criterios de datos en la siguiente fase.   

Quién publica los datos: el Ayuntamiento de Madrid a través de su portal de datos abiertos (y replicado/enlazado en catálogos como datos.gob.es).   

Limitaciones de una predicción local: predice en una estación concreta a 24 horas vista usando información disponible al emitir el pronóstico; un dato puntual no equivale al aire exacto de cada calle o portal, 
ni sustituye alertas oficiales o asesoramiento médico. 


Contaminantes habituales
• Dióxido de nitrógeno (NO₂) y óxidos de nitrógeno (NOₓ): gases asociados principalmente al tráfico rodado y a calderas o industrias.
• Ozono troposférico (O₃): contaminante secundario que se forma por reacciones químicas con la luz solar a partir de otros gases contaminantes.
• Partículas en suspensión (PM10 y PM2,5): partículas microscópicas (de 10 micras o menos, y de 2,5 micras o menos) procedentes del tráfico, combustiones, polvo o procesos industriales.
• Monóxido de carbono (CO): gas incoloro generado por combustiones incompletas.
• Dióxido de azufre (SO₂): gas vinculado sobre todo a ciertos procesos industriales y combustibles con azufre.

• Otros contaminantes (según la estación): benceno, compuestos orgánicos volátiles (COV), amoníaco (NH₃), ácido sulfhídrico (H₂S) o metales pesados.


Variables meteorológicas

• Velocidad y dirección del viento: determinan hacia dónde se mueve la contaminación y si se concentra o dispersa.
• Temperatura, humedad relativa y presión atmosférica: influyen en las reacciones químicas del aire, en la estabilidad atmosférica y en la calibración o corrección de las lecturas.

Segun accuweather ahora son 
NO 2 Mala51 28 µg/m³ amarillo Factor descicivo 
La inhalación de altos niveles de dióxido de nitrógeno aumenta el riesgo de afecciones respiratorias. La tos y la dificultad para respirar son un síntoma habitual, pero hay asociados problemas de salud más graves, 
como las infecciones respiratorias, que pueden aparecer tras una exposición más prolongada.

PM 2.5 Buena 43 13 µg/m³ verde
Las partículas finas son partículas contaminantes inhalables con un diámetro inferior a 2,5 micrómetros que pueden entrar en los pulmones y en el torrente sanguíneo y provocar graves problemas de salud. 
Afectan de forma más grave a los pulmones y al corazón. La exposición a estas partículas puede provocar tos o dificultad para respirar, agravar el asma y desarrollar enfermedades respiratorias crónicas.

PM 10 Buena 20 15 µg/m³ verde
La materia particulada está formada por partículas contaminantes inhalables con un diámetro inferior a 10 micrómetros. Las partículas de más de 2,5 micrómetros pueden depositarse en las vías respiratorias
 y provocar problemas de salud. La exposición puede provocar irritación de ojos y garganta, tos, dificultad para respirar y puede agravar el asma. Una exposición más frecuente y excesiva puede tener efectos más graves para la salud.

O3Excelente 5 14 µg/m³azul
El ozono a nivel del suelo puede agravar las enfermedades respiratorias existentes y también provocar irritación de garganta, dolores de cabeza y dolor de pecho.

SO 2 Excelente 4 4 µg/m³
La exposición al dióxido de azufre puede provocar irritación de garganta y ojos, y agravar el asma y la bronquitis crónica.

CO Excelente 2 199 µg/m³ azul
El monóxido de carbono es un gas incoloro e inodoro y, cuando se inhala en altos niveles, puede causar dolor de cabeza, náuseas, mareos y vómitos. La exposición prolongada a largo plazo puede provocar enfermedades cardíacas.


Contaminante		Excelente	Bueno		    Regular		    Malo		    Muy malo	    Peligro
			        Azul		verde		    narnaja		    Amarillo	    Rojo		    negro
PM2,5 (media 24h)	0 – 10		11 – 20		    21 – 25		    26 – 50		    51 – 75		    > 75
PM10  (media 24h)	0 – 20		21 – 40		    41 – 50		    51 – 100	    101 – 150	    > 150
NO₂ (media 1h)		0 – 40		41 – 90		    91 – 120	    121 – 230	    231 – 340	    > 340
O₃ (media 8h)		0 – 50		51 – 100	    101 – 130	    131 – 240	    241 – 380	    > 380
SO₂ (media 1h)		0 – 20		21 – 125	    126 – 350	    351 – 500	    501 – 750	    > 750
CO (media 8h)		0 – 4.000	4.001 – 7.000	7.001 – 10.000	10.001 – 20.000	20.001 – 30.000	> 30.000


Description
El Sistema Integral de la Calidad del Aire del Ayuntamiento de Madrid permite conocer en cada momento los niveles de contaminación atmosférica en el municipio. En este conjunto de datos puede obtener la información actualizada en tiempo real, actualizándose estos datos cada 20 minutos, y esta actualización se realizará en los minutos 15, 35 y 55. Importante: estos datos en tiempo real son los que salen automáticamente de las estaciones de medición y están pendientes de revisión y validación. Ver el fichero "Interpretación de datos de calidad del aire" que se encuentra más abajo en la sección "documentación asociada". En este portal tambien están disponibles otros conjuntos de datos relacionados con la calidad del aire: * Calidad del aire: Datos horarios desde 2001 * Calidad del aire: Datos diarios desde 2001 * Calidad del aire: Estaciones de control Asímismo, puedes encontrar más información sobre estos datos en el Portal de transparencia > Aire. También puede consultar los datos de calidad del aire en el Mapa de la Red Vigilancia de la Calidad del Aire del Ayuntamiento de Madrid

Notas importantes sobre la lectura

• El peor contaminante manda: El índice general de una estación no es un promedio; toma directamente la categoría del contaminante que esté en peor estado en ese momento.
• NOₓ frente a NO₂: Las estaciones miden tanto NO (monóxido de nitrógeno) como NO₂ (dióxido de nitrógeno), y su suma constituye los NOₓ. Sin embargo, los índices de salud y alertas solo tienen rangos establecidos para el NO₂, ya que es el gas realmente nocivo para las vías respiratorias.
• Unidades del CO: El monóxido de carbono suele expresarse en mg/m³ en los paneles oficiales porque sus concentraciones son mucho más altas (por ejemplo, 10.000 µg/m³ equivalen a 10 mg/m³, que es el límite legal diario en España).
• Tiempos de medición: Gases como el NO₂ y el SO₂ se evalúan hora a hora porque provocan irritación aguda inmediata, mientras que las partículas (PM2,5 y PM10) y el ozono se calculan con medias móviles de 8 o 24 horas.

Condicion de aprobación anticipara a al menos NO2/NOx.  y se anexan segun eninciado arriba.

CSV
https://datos.madrid.es/en/en/dataset/212531-0-calidad-aire-tiempo-real/resource/212531-2-calidad-aire-tiempo-real/download/212531-2-calidad-aire-tiempo-real.csv 

## 1. ¿Qué queremos predecir?
La concentración horaria de dióxido de nitrógeno (NO₂, en µg/m³) en una estación de medición de Madrid con 24 horas de antelación, utilizando únicamente información disponible en el momento de emitir el pronóstico..

## 2. ¿Dónde se mide?
En una estación fija de la Red de Vigilancia de la Calidad del Aire del Ayuntamiento de Madrid, es la que he encontrado en datos libres
## 3. ¿Por qué interesa anticipar su concentración?
Porque el NO₂ varía con la actividad urbana, el tráfico y las condiciones atmosféricas; anticipar su evolución horaria ayuda a planificar rutinas y a entender sus patrones diarios y semanales.

## 4. ¿Quién podría utilizar la información?
Usuarios potenciales (no validados): ciudadanos interesados en la calidad del aire, personas que hacen actividad al aire libre, estudiantes e investigadores.

## 5. ¿Qué no puede garantizar nuestro producto?
- Exactitud en calles o zonas distintas a la estación elegida.
- Certeza absoluta ante cambios bruscos o eventos meteorológicos inesperados.
- No constituye un sistema oficial de alerta sanitaria ni sustituye recomendaciones médicas.

## 2. Fase 2: Descubrimiento de datos (`02_data_source_inventory.md`)

En esta fase verificas de dónde salen los datos, cómo se estructuran y qué trampas tiene el archivo antes de procesarlo.

### Cómo leer tu captura del CSV
* **`PROVINCIA` (`28`) y `MUNICIPIO` (`079`):** identifican Madrid capital.
* **`ESTACION` (`11`, `16`, `17`, `18`, `24`...):** código de cada estación de control (por ejemplo, `24` es Casa de Campo y `11` es Ramón y Cajal).
* **`MAGNITUD`:** código numérico del contaminante medido (`7` = $\text{NO}$, `8` = $\text{NO}_2$, `9` = $\text{PM}_{2,5}$, `10` = $\text{PM}_{10}$, `12` = $\text{NO}_x$, `14` = $\text{O}_3$).
* **`PUNTO_MUESTREO`:** identificador compuesto que une estación, magnitud y técnica de medida.
* **`H01`–`H24` y `V01`–`V24`:** cada hora tiene su valor (`Hxx`) y su marca de validez (`Vxx`, donde `V` indica dato válido y `N` no válido). En tu captura, las horas posteriores (`H20`–`H24`) aparecen con `0` y `N` porque aún no habían ocurrido al momento de la captura; eso **nunca** es contaminación cero.

# 02. Data Source Inventory — Madrid Air Quality Pulse

| Campo | Información |
| :--- | :--- |
| Organismo | Ayuntamiento de Madrid (Portal de Datos Abiertos) |
| Nombre del conjunto | Calidad del aire. Datos en tiempo real (apoyado en históricos horarios desde 2001 para continuidad) |
| URL | https://datos.madrid.es/en/dataset/212531-0-calidad-aire-tiempo-real/resource/212531-2-calidad-aire-tiempo-real/download/212531-2-calidad-aire-tiempo-real.csv |
| Formato | CSV delimitado por punto y coma (;) |
| Fecha de consulta | 28/11/2026 |
| Frecuencia | Actualización cada 20 minutos (minutos 15, 35 y 55); valores horarios H01–H24 |
| Variables disponibles | PROVINCIA, MUNICIPIO, ESTACION, MAGNITUD, PUNTO_MUESTREO, ANO, MES, DIA, H01–H24 y V01–V24 |
| Periodo histórico | Tiempo real (día en curso); series históricas horarias disponibles en el portal desde 2001 |
| Limitaciones | Datos en tiempo real pendientes de validación definitiva; formato ancho (24 pares H/V por fila); horas no ocurridas marcadas con 0 y N (no son cero contaminación) |

## 3. Fase 3: Adquisición y organización (`notebooks/01_data_acquisition.ipynb`)

Aquí preparas la estructura de carpetas y escribes un flujo reproducible para descargar el CSV, guardar una copia intacta en `data/raw/`, inspeccionarlo con Pandas y filtrar $\text{NO}_2$ (`MAGNITUD == 8`) para una estación.

### Estructura de carpetas recomendada

```text
madrid-air-quality-pulse/
├── data/
│   ├── raw/
│   └── processed/
├── notebooks/
│   └── 01_data_acquisition.ipynb
├── 01_product_definition.md
└── 02_data_source_inventory.md
```[cite: 1]

### Código para `notebooks/01_data_acquisition.ipynb`

```python
import os
import pandas as pd
import requests

URL_CSV = (
    "https://datos.madrid.es/en/dataset/212531-0-calidad-aire-tiempo-real/"
    "resource/212531-2-calidad-aire-tiempo-real/download/"
    "212531-2-calidad-aire-tiempo-real.csv"
)
RAW_FILE = "../data/raw/calidad_aire_tiempo_real.csv"

# 1. Asegurar que existe la carpeta de datos crudos
os.makedirs("../data/raw", exist_ok=True)

# 2. Descargar y guardar una copia original sin tocar
resp = requests.get(URL_CSV, timeout=30)
resp.raise_for_status()
with open(RAW_FILE, "wb") as f:
    f.write(resp.content)

# 3. Cargar con separador ';' (estándar en CSV oficiales en España)
df = pd.read_csv(RAW_FILE, sep=";")

# 4. Inspección inicial
print("Filas y columnas:", df.shape)
print("Columnas:", list(df.columns))
print("Tipos de datos (primeras 8):\n", df.dtypes.head(8))
print(df.head(10))

# 5. Filtrar NO2 (MAGNITUD == 8) y comprobar estaciones presentes
df_no2 = df[df["MAGNITUD"] == 8].copy()
print("Estaciones con NO2:", sorted(df_no2["ESTACION"].unique()))

# 6. Filtrar una estación, ordenar cronológicamente y exportar muestra
estacion_id = 24  # Ejemplo: Casa de Campo (verificar continuidad en Fase 2/4)
df_est = df_no2[df_no2["ESTACION"] == estacion_id].sort_values(
    by=["ANO", "MES", "DIA"]
)

df_est.to_csv(f"../data/raw/muestra_no2_est_{estacion_id}.csv", index=False)
print(f"Guardada muestra de estación {estacion_id} con {len(df_est)} filas.")
```[cite: 1, 2, 3]

### Por qué cada paso importa
* **Guardar en `data/raw/` sin editar:** garantiza trazabilidad; si algo sale mal en la limpieza, siempre puedes volver al archivo original.
* **`sep=";"`:** en archivos en español el punto y coma separa columnas para no chocar con la coma decimal.
* **No limpiar valores `N` todavía:** en este primer notebook solo adquieres, inspeccionas y extraes una muestra reproducible; la depuración de `V`/`N`, tipos numéricos y formato horario irá en la Fase 4.

