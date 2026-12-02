# Bitácora de reconstrucción del informe de CO₂

Esta bitácora registra cómo se pasó del PBIX original a un proyecto editable, qué cambió en las métricas y cómo se verificó el resultado. Está dirigida a quien quiera revisar el trabajo o repetir la validación.

| Hito | Referencia |
|---|---|
| Publicación del informe inicial | [Commit 227f7b0](https://github.com/ferlusa90/Portfolio-Data-Science/commit/227f7b0) |
| Reconstrucción del modelo, las páginas y las exportaciones | [Commit 27d1c2b](https://github.com/ferlusa90/Portfolio-Data-Science/commit/27d1c2b) |
| Actualización de la ficha del CV y retiro de la ficha duplicada | [Commit 0d83c9d](https://github.com/ferlusa90/Curriculum_fer/commit/0d83c9d) |

## Segunda edición

- Se reemplazó el gráfico de proporción de eléctricos por una composición anual de todas las motorizaciones. La proporción eléctrica se conservó como KPI de la selección visible.
- Se añadió una tabla de marcas con recuento, mediana e intervalo intercuartílico, y un umbral ajustable de N. Se agregó la página Comparables para seleccionar un único año-modelo y una clase EPA.
- Se incorporaron el resumen de filtros y el botón de limpieza de segmentadores por página. Se explicitó en el informe que el CO₂ corresponde al combustible principal.
- Se agregó una [consulta DAX](validacion.dax) para comprobar filtros sin filas, tasas de cero, proporción eléctrica, umbral por marca y la comparación de SUV pequeños 4WD. [Análisis ampliado](analisis.md)
- Se configuró GitHub Actions para ejecutar los controles del catálogo y el análisis cuando cambien sus insumos.

## Pasos de la reconstrucción inicial

1. **Auditar el informe anterior.** Se contrastaron el CSV, el modelo cargado, la consulta M, las medidas DAX y las tres exportaciones. El CSV anterior tenía 15.301 registros de 63 marcas, mientras que el PBIX cargaba 8.487 de 13 marcas. Se detectó que la cilindrada `3.5` se importaba como `35` y que algunas tarjetas usaban filtros distintos aunque aparecieran juntas. [PBIX original](../Power%20BI/Emisiones%20Co2.pbix)
2. **Fijar el catálogo de trabajo.** Se tomó una copia archivada de FuelEconomy.gov, con fecha de origen **16/06/2026**. Se verificó el MD5 de la descarga completa, se conservaron 13 columnas originales y se seleccionaron todos los años-modelo 2015–2026. El resultado contiene **15.455 IDs EPA únicos de 63 marcas**. [Copia archivada](https://raw.githubusercontent.com/firefly1248/hybrid-causal-inference/f30e6fd32b3cad0eec33a9ba6ec5d7de5cc0d7de/vehicles.csv) · [CSV preparado](../datos/vehiculos_2026-06-16.csv)
3. **Reconstruir Power Query.** La consulta acepta el CSV público por defecto o una ruta local mediante `RutaCSV`. Importa UTF-8, convierte los campos numéricos con `en-US` y conserva los decimales. Clasifica la motorización con `atvType`, combustible principal y secundario. Mantiene los ceros de CO₂ y trata las tasas negativas o faltantes como nulas. [Consulta M y modelo](../CO2%20vehicular.SemanticModel/definition/tables/Vehiculos.tmdl#L112)
4. **Unificar las medidas.** El recuento usa IDs distintos. Media, mediana y máximo usan las configuraciones visibles bajo los filtros. El máximo de Detalle muestra la marca, el modelo y el año de una configuración con esa tasa. Si hay empate, elige el menor ID EPA. Se sustituyó el gráfico «Emisión Total» por comparaciones de tasas y recuentos por grupo. [Medidas DAX](../CO2%20vehicular.SemanticModel/definition/tables/Vehiculos.tmdl#L1)
5. **Diseñar y revisar las tres páginas.** Resumen presenta KPIs y dos series de CO₂ junto al porcentaje de eléctricos. Comparación muestra tasas y tamaños de muestra por motorización, además de la evolución y la comparación por marca. Detalle permite seleccionar marca y modelo y consultar la tabla con ID EPA. La exportación final se revisó página por página en Power BI Desktop. [PDF del informe](Informe%20CO2%20vehicular.pdf)
6. **Validar y publicar.** Se verificó el esquema de PBIR, se abrió el proyecto en Desktop y se actualizó primero con el CSV local y luego desde un clon limpio con `RutaCSV` vacío y acceso anónimo a GitHub. La ficha publicada en el CV enlaza al repositorio documentado. [CV en Vercel](https://curriculum-fer.vercel.app/#proyectos)

## Controles reproducibles

Desde la raíz del repositorio, ejecutá:

```bash
python scripts/verificar_datos.py
```

El script comprueba el SHA-256 de la captura, la unicidad de IDs, la cobertura de años y marcas, ejemplos de cilindrada decimal, recuentos por tecnología EPA y los resultados de 2020 y 2025. [Script de verificación](../scripts/verificar_datos.py)

En **Vista de consultas DAX** podés repetir estos casos después de actualizar:

```dax
EVALUATE
ROW(
    "Configuraciones", [Configuraciones],
    "Media", [CO2 medio],
    "Mediana", [CO2 mediano],
    "Máximo", [CO2 máximo],
    "Cilindrada máxima", MAX(Vehiculos[Cilindrada])
)

EVALUATE
CALCULATETABLE(
    ROW(
        "Configuraciones", [Configuraciones],
        "Media", [CO2 medio],
        "Máximo", [CO2 máximo],
        "Configuración máxima", [Configuración máxima]
    ),
    Vehiculos[Marca] = "Audi",
    Vehiculos[Modelo] = "A4 quattro"
)
```

| Caso | Resultado verificado |
|---|---|
| Catálogo completo | 15.455 configuraciones. Media **364,50**, mediana **385** y máximo **979 g CO₂/milla**. Cilindrada máxima **8,4 L**. |
| Audi A4 quattro | 15 configuraciones. Media **328,33** y máximo **364 g CO₂/milla**. La tarjeta identifica **Audi A4 quattro (2015)**. |
| Refresco de un clon limpio | El CSV público cargó las 15.455 configuraciones y reprodujo las cifras globales. |

## Límites de interpretación

La unidad es la configuración del catálogo. El año indica el año-modelo y el CO₂ corresponde al escape por milla, con tasas de cero cuando corresponde. Los resultados describen la captura fechada. Una estimación de ventas, emisiones de la flota o impacto de ciclo de vida requiere otras fuentes y denominadores. [Diccionario oficial](https://fueleconomy.gov/feg/ws/)
