"""
Pensar en un set como una coleccion donde:

- No importa el orden
- No permiten duplicados
- Es muy util para responder preguntas de pertenencia; esta esto?, que falta?, que sobra?

"""

columns = ["ventas_id", "fecha", "producto_id", "fecha"]

print(columns)
print(set(columns))  # convierte la lista en un set y elimina duplicados

#
# Ejercicio parecido a lo trabajado en el extractor
#

required_columns = {"ventas_id", "fecha", "producto_id"}

actual_columns = {"ventas_id", "producto_id"}

required_set = set(required_columns)
actual_set = set(actual_columns)

print(required_set)
print(actual_set)

print(required_set - actual_set)  # que falta
print(actual_set - required_set)  # que sobra

actual_columns = ["ventas_id", "fecha", "producto_id", "comentarios"]

actual_set = set(actual_columns)

print(required_set - actual_set)  # que falta
print(actual_set - required_set)  # que sobra

# No se encuentran columnas faltantes 
missing_columns = required_set - actual_set
print(missing_columns)

# Se encuantra una columna faltante
actual_columns = ["ventas_id", "fecha", "comentarios"]
actual_set = set(actual_columns)

missing_columns = required_set - actual_set
print(missing_columns)

# Columnas extras
actual_columns = ["ventas_id", "fecha", "producto_id", "comentarios"]
actual_set = set(actual_columns)

extra_columns = actual_set - required_set
print(extra_columns)