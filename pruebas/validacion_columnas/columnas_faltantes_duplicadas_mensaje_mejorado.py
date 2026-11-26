def validate_columns (
    actual_columns: list[str],
    required_columns: list[str]
) -> None:

    # Guardamos en una variable el equivalente a un set de la lista de actual_columns y required_columns
    actual_set = set(actual_columns)
    required_set = set(required_columns)

    missing_columns = required_set - actual_set

    seen_columns: set[str] = set()
    dupplicated_columns: set[str] = set ()

    for column in actual_columns:
        if column in seen_columns:
            dupplicated_columns.add(column)
        else:
            seen_columns.add(column)

    if missing_columns or dupplicated_columns:
        message = 'El archivo no cumple con el contrato estructural'

        if missing_columns:
            message+= f"\nColumnas faltantes: {sorted(missing_columns)}"

        if dupplicated_columns:
            message+= f"\nColumnas duplicadas: {sorted(dupplicated_columns)}"

    raise ValueError(message)

# print("================================== Caso 1 ==================================")

# required_columns = ["vventa_id", "fecha", "producto_id"]

# actual_columns= ["venta_id", "fecha", "producto_id"]

# validate_columns(actual_columns, required_columns)

# print ("Termina el caso - Estructura correcta")
# print("\n============================ Caso 2 ============================ ")

# required_columns = ["vventa_id", "fecha", "producto_id"]

# actual_columns= ["venta_id", "fecha", "producto_id"]

# validate_columns(actual_columns, required_columns)

# print("Termina el caso")

# print("\n============================ Caso 3 ============================ ")

#required_columns= ["venta_id", "fecha", "producto_id"]

# actual_columns= ["fecha", "producto_id"]

# validate_columns(actual_columns, required_columns)

# print("Termina el caso")

print("\n============================ Caso 4 ============================ ")

required_columns= ["venta_id", "fecha", "producto_id"]

actual_columns= ["fecha", "producto_id", "fecha"]

validate_columns(actual_columns, required_columns)

print("Termina el caso")

print("\n============================ Caso 5 ============================ ")

required_columns= ["venta_id", "fecha", "producto_id"]

actual_columns= ["venta_id", "fecha", "producto_id", "comentarios"]

validate_columns(actual_columns, required_columns)

print("Termina el caso")