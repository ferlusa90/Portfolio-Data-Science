# Hallazgos del catálogo de CO₂ vehicular

El análisis usa la [captura fechada](../datos/vehiculos_2026-06-16.csv) de FuelEconomy.gov. La unidad es una configuración EPA. El año indica el año-modelo. Las tasas corresponden al **CO₂ de escape del combustible principal** en g/milla. Cada configuración cuenta igual. [Definiciones oficiales](https://fueleconomy.gov/feg/ws/)

## 1. Cambió principalmente la composición del catálogo

De 2020 a 2025 la media total pasó de **386,15 a 286,43 g/milla**. Las configuraciones eléctricas aumentaron de **38 a 326** y las de combustión bajaron de **1.064 a 644**. Dentro del grupo Combustión, la media subió de **412,21 a 419,34**.

| Factor | Aporte al cambio de la media en g/milla |
|---|---:|
| Cambios en las proporciones de las motorizaciones | −106,80 |
| Cambios de las medias dentro de cada motorización | +7,08 |
| Cambio total | **−99,72** |

La descomposición es simétrica. Para el primer componente, se multiplica el cambio en peso de cada grupo por su media de ambos años. Para el segundo, se multiplica el cambio en media por el peso medio de cada grupo. Ambos componentes suman la diferencia total. Son contribuciones aritméticas de esta captura. El catálogo no contiene ventas ni distancia recorrida. [Cálculo reproducible](../scripts/analizar_catalogo.py)

## 2. Comparar dentro de la misma clase hace visibles diferencias y solapamientos

En **SUV pequeños 4WD, año-modelo 2025**, quedaron estas configuraciones:

| Motorización | N | Media | Mediana | P25–P75 |
|---|---:|---:|---:|---:|
| Combustión | 134 | 380,34 | 370,00 | 338,25–419,75 |
| Híbrido | 36 | 304,97 | 317,50 | 239,25–358,00 |
| Híbrido enchufable | 13 | 150,38 | 120,00 | 89,00–122,00 |
| Eléctrico | 50 | 0,00 | 0,00 | 0,00–0,00 |

Todas las tasas están en g CO₂/milla. La mediana híbrida quedó **52,50 g/milla** por debajo de combustión, pero los rangos intercuartílicos se solapan entre **338,25 y 358,00**. La media de enchufables se basa en **13 configuraciones**. El cero de los eléctricos se refiere al escape y no incorpora la generación de electricidad. El año y la clase mejoran la comparabilidad, aunque dentro de cada grupo siguen variando los modelos y sus características. [Comparables en el informe](Informe%20CO2%20vehicular.pdf)

## 3. El tamaño de muestra cambia la lectura del ranking

**14 de 63 marcas** tienen menos de 10 configuraciones. Por ejemplo, Pagani tiene 4 y Koenigsegg 3. El ranking usa **N mínimo = 10** como valor predeterminado y permite cambiarlo en Comparación. Es un criterio de lectura, no una prueba estadística. La tabla acompaña cada media con mediana, P25, P75 y rango intercuartílico para mostrar cuánta dispersión hay dentro de la marca.

**Lectura de «Combustible alternativo».** La categoría agrupa tecnologías aptas para combustibles alternativos, según los campos DOE/EPA. En las **424 configuraciones flex-fuel** el combustible principal es gasolina regular o premium. Sus tasas son las del combustible principal, por lo que la categoría no estima el efecto de usar E85. [Diccionario DOE/EPA](https://fueleconomy.gov/feg/ws/)

## Reproducir el análisis

```bash
python scripts/verificar_datos.py
python scripts/analizar_catalogo.py
```

Las verificaciones del modelo y los casos de filtros están en la [bitácora](bitacora.md) y en la [consulta DAX](validacion.dax).
