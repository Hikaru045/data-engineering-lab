"""
Contrato estructural de la fuente ventas.csv

Politica del contrato:

El contracto sera estricto:

- Cuando falta una columna -> ERROR
- Aparece una columna desconocida -> ERROR
- Hay un encabezado duplicado -> ERROR

Los siguientes casos pueden pasar:

- Fecha invalida -> ABC
- Cantidad negativa -> 0
- NULL

Por que son problemas de contenido, no de estructura

"""

REQUIRED_COLUMNS = [
    "venta_id",
    "linea_id",
    "fecha",
    "cliente_id",
    "producto_id",
    "sucursal_id",
    "cantidad",
    "precio_unitario",
    "descuento_pct",
];

# El contrato define "Que esperamos", mientras que el extractor define "Como leemos el csv"