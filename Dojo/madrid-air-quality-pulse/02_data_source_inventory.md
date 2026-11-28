# 02. Data Source Inventory — Madrid Air Quality Pulse

Fecha de consulta: 28/11/2026

| Campo | Información |
| :--- | :--- |
| Organismo | Ayuntamiento de Madrid (Portal de Datos Abiertos) |
| Conjunto principal (histórico) | Calidad del aire. Datos diarios desde 2001 (dataset `201410-0-calidad-aire-diario`) |
| Conjunto de apoyo (hoy) | Calidad del aire. Datos en tiempo real (dataset `212531-0-calidad-aire-tiempo-real`) |
| Conjunto adicional | Calidad del aire. Datos horarios desde 2001 (dataset `201200-0-calidad-aire-horario`) |
| URL (diario) | https://datos.madrid.es/dataset/201410-0-calidad-aire-diario/ (recurso CSV «Desde 2025») |
| URL (tiempo real) | https://datos.madrid.es/en/dataset/212531-0-calidad-aire-tiempo-real |
| Formato | CSV, JSON, XML y TXT disponibles; en esta fase se usa CSV |
| Valor diario | Media aritmética de los 24 valores horarios (según la ficha del conjunto) |
| Actualización | Diario: mensual en el año en curso (según la ficha; última actualización vista: 13/11/2026). Tiempo real: cada 20 min (minutos 15, 35 y 55) |
| Periodo histórico | Desde 2001, en recursos por año (verificar el periodo exacto del recurso que se descargue) |
| Variables (tiempo real, vistas en la captura) | PROVINCIA, MUNICIPIO, ESTACION, MAGNITUD, PUNTO_MUESTREO, ANO, MES, DIA, H01–H24, V01–V24 |
| Variables (diario) | Por verificar: abrir el CSV y anotar las columnas |
| Códigos útiles | MAGNITUD 8 = NO₂; ESTACION 24 = Casa de Campo; 11 = Ramón y Cajal (de la captura; confirmar en el conjunto «Estaciones de control») |
| Estación elegida | Por decidir (criterio: menos huecos de NO₂ y continuidad) |
| Limitaciones | El CSV de tiempo real solo trae el día en curso, sin histórico; las horas aún no ocurridas aparecen con 0 y marca N, y no significan «cero contaminación»; datos en tiempo real pendientes de validación |

## Hallazgo clave

El conjunto de tiempo real **no sirve para construir la línea base** («mañana = hoy») porque no tiene historia. La serie histórica sale del conjunto de datos diarios (o del horario). El de tiempo real se usa para comprobar el dato de hoy.

## Pendiente

1. Abrir el CSV diario y completar «Variables (diario)».
2. Decidir la estación.
3. Confirmar cuándo se publican los datos de diciembre, para fijar la fecha de resolución del pronóstico.
