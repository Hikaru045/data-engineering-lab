
def validate_columns (
        actual_columns: list[str],
        required_columns: list[str]
) -> None:

    # Guardamos en una variable el equivalente a un set de la lista actual_columns y required_columns
    actual_set = set(actual_columns)
    required_set = set(required_columns)

    missing_columns = required_set - actual_set

    seen_columns: set[str] = set()
    duplicated_columns: set[str] = set()

    for column in actual_columns:
        if column in seen_columns:
            duplicated_columns.add(column)
        else:
            seen_columns.add(column)

    if missing_columns:
        raise ValueError(f"Columnas Obligatorias Faltantes: {sorted(missing_columns)}")

    if duplicated_columns:
        raise ValueError(f"Columnas Duplicadas: {sorted(duplicated_columns)}")

#====================================== Caso 1 ==========================

required_columns = [
    "ventas_id",
    "fecha", 
    "producto_id"
]

actual_columns = [
    "ventas_id",
    "fecha",
    "producto_id"
]

validate_columns(actual_columns, required_columns)
print("Estructura Correcta")

##====================================== Caso 2 ==========================

actual_columns = [
    "ventas_id",
    "fecha",
    "producto_id",
    "fecha"
]

validate_columns(actual_columns, required_columns)

print("Estructura Correcta")