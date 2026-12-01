# Power BI · CO₂ de escape en el catálogo vehicular de EE. UU.

Análisis de **15.455 configuraciones de 63 marcas** para los años-modelo **2015–2026**. El informe compara emisiones de escape en **gramos de CO₂ por milla** por año-modelo, marca, clase vehicular y motorización.

[Proyecto editable en Power BI Desktop](CO2%20vehicular.pbip) · [Datos del proyecto](datos/vehiculos_2026-06-16.csv) · [Modelo y medidas](CO2%20vehicular.SemanticModel/definition/tables/Vehiculos.tmdl)

[Vista previa del informe en PDF](docs/Informe%20CO2%20vehicular.pdf)

![Vista Resumen del informe en Power BI Desktop](docs/capturas/pagina-1.png)

[Comparación](docs/capturas/pagina-2.png) · [Detalle](docs/capturas/pagina-3.png)

## Qué muestra el informe

| Página | Pregunta |
|---|---|
| **Resumen** | ¿Cómo cambian la tasa media, la mediana y la proporción de eléctricos dentro del catálogo? |
| **Comparación** | ¿Cómo varían las tasas por motorización y marca? ¿Cuántas configuraciones respaldan cada comparación? |
| **Detalle** | ¿Qué valores corresponden a la marca o el modelo elegido? ¿Qué configuración tiene la tasa máxima bajo esos filtros? |

## Resultados del catálogo

| Indicador | 2020 | 2025 |
|---|---:|---:|
| Configuraciones EPA | 1.258 | 1.273 |
| CO₂ de escape medio, g/milla | 386,15 | 286,43 |
| CO₂ medio entre registros con valor positivo, g/milla | 399,49 | 386,67 |
| Eléctricos a batería | 38 (3,02 %) | 326 (25,61 %) |

El promedio general cae mientras cambia la composición de las configuraciones disponibles. La caída entre registros con CO₂ mayor que cero es menor. El catálogo asigna el mismo peso a cada ID y carece de ponderaciones por ventas, parque circulante o distancia recorrida. Los ceros son tasas de escape. El alcance excluye la generación eléctrica, la producción de combustible, la fabricación y otras emisiones de ciclo de vida.

## Abrir y actualizar

1. Cloná o descargá el repositorio completo. Abrí [CO2 vehicular.pbip](CO2%20vehicular.pbip) con **Power BI Desktop**. Conservá las carpetas `.Report` y `.SemanticModel` junto al archivo. En Power BI Desktop de junio de 2025, activá la opción de proyecto PBIP y **Almacenar informes utilizando un formato de metadatos mejorado (PBIR)** en Archivo → Opciones y configuración → Opciones → Características de versión preliminar, y reiniciá la aplicación.
2. Seleccioná **Inicio → Actualizar**. Si Power BI solicita credenciales para `raw.githubusercontent.com`, elegí **Anónimo**. El parámetro `RutaCSV` vacío carga la captura fechada y publicada en este repositorio.
3. Para actualizar sin conexión, abrí **Transformar datos → Administrar parámetros**, asigná a `RutaCSV` la ruta absoluta al [CSV incluido](datos/vehiculos_2026-06-16.csv) y aplicá los cambios.

El proyecto versiona los visuales en **PBIR** y el modelo en **TMDL**. El PBIX y las exportaciones de la primera versión se conservan como referencia histórica. El proyecto editable de arriba corresponde a estas cifras.

## Fuente, preparación y medidas

**Courtesy of FuelEconomy.gov, U.S. Dept. of Energy.** Fuente primaria: [FuelEconomy.gov DOE/EPA](https://www.fueleconomy.gov/feg/download.shtml). Se utilizó una [copia archivada en un commit fijo](https://raw.githubusercontent.com/firefly1248/hybrid-causal-inference/f30e6fd32b3cad0eec33a9ba6ec5d7de5cc0d7de/vehicles.csv) de la descarga oficial, fechada por el servidor el **16/06/2026** y descargada por quien la archivó el **02/07/2026**. El MD5 del archivo completo coincide con `1d4a8e48f98e7f3c685e4d77e585f0b9`. El CSV del repositorio conserva 13 campos originales para todos los IDs 2015–2026 de esa captura. [Proveniencia de la copia](https://github.com/firefly1248/hybrid-causal-inference#data-provenance) · [Diccionario de la EPA](https://fueleconomy.gov/feg/ws/)

- **Grano y fechas.** Una fila por ID de configuración EPA (`id`). `year` es el año-modelo del vehículo. Una marca y un modelo pueden aparecer varias veces por año.
- **Power Query.** Importa el CSV en UTF-8 y usa configuración regional `en-US` para interpretar la cilindrada y el CO₂ como decimales. Los valores de CO₂ negativos o faltantes se cargan como nulos. Los ceros válidos se conservan.
- **Motorización.** La clasificación usa `atvType` y los combustibles primario y secundario. Distingue combustión, híbridos, enchufables, eléctricos a batería, hidrógeno, combustibles alternativos y casos sin clasificar.
- **DAX.** La media, mediana y máxima usan el mismo contexto explícito de filtros. Se cuenta el ID oficial. Si hay empate en el máximo, la tarjeta elige el menor ID EPA y la tabla permite ver las configuraciones.
- **Controles.** La captura tiene 15.455 IDs únicos y tasas entre 0 y 979 g CO₂/milla. Se verifican la cantidad, la cobertura, los decimales y las cifras de la tabla con el script incluido.

```bash
python scripts/verificar_datos.py
```
