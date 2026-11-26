import pandas as pd

# 1. Tabla original con los datos completos

df_original = pd.DataFrame(
    {
        "source_row_number": [0,1,2,3],
        "producto": ["Laptop", "Mouse", "Teclado", "Monitor"],
        "precio": [1200, 25, 45, 300],
    }
)

# 2. Tabla de problemas (detecto errores en las filas 1 y 3)

diagnostico_problemas = pd.DataFrame(
    {
        "source_row_number": [1,3],
        "tipo_error": ["Precio sospechoso", "Sin stock registrado"]
    }
)

# 3. Aplicamos el merge con los parametros de control
df_investigacion = diagnostico_problemas.merge(
    df_original, 
    on="source_row_number", # Columna a relacionar
    how="left",
    validate="one_to_one", # Impedir duplicaciones en la union
    indicator=True # Indicar si encontro coincidencia
)

"""
    Desglosa de lo que hace el merge en esta instruccion:

    how="left" -> Como la df de la izquierda es diagnostico_problemas (que solo tenia las filas 1 y 3)
    El resultado final solo trajo estas dos filas enriqueciendolas con el nombre del producto y el precio correspondiente
    de df_original

    validate="one_to_one" -> Pandas reviso internamente que source_row_number fuera unico en ambas tablas,
    como no hay duplicidad de ese numero ni en la izquierda ni en la derecha la operacion paso la prueba
"""

print("DataFrame original")
print(df_original)
print("DataFrame con problemas")
print(diagnostico_problemas)
print("DataFrame resultante despues del merge")
print(df_investigacion)

df_investigacion.drop(columns=["_merge"], inplace=True)
print("DataFrame resultante sin la columna _merge")
print(df_investigacion)