"""
Extractor Generico de Archivos CSV (Comma Separated Values)

Responsabilidades:

1. Verficar que el archivo exista
2. Abrir el archivo
3. Leer encabezados
4. Validar el contrato
5. Leer registros
6. Regresar list[dict]

No realiza todavia:

- Conversion de tipos
- Validacion de fechas
- Tratamiento de nulos
- Reglas del negocio
- Eliminacion de duplicados



"""

import csv
import logging
from pathlib import Path 
logger = logging.getLogger(__name__)

# Importamos el path por que el extractor no construye la ruta del proyecto, pero si recibe un objeto PATH

# ================================ Funcion que valida la existencia de un archivo y que sea un archivo  ==========================
def validate_file(file_path: Path) -> None:
    """
    Valida que la ruta exista y sea un archivo
    """

    # file_path -> esta en el paquete pathlib y verifica si el archivo existe
    if not file_path.exists():
        raise FileNotFoundError(f"No existe el archivo: {file_path}")

    # is_file() -> Verifica que el csv sea un archivo no una carpeta
    if not file_path.is_file():
        raise ValueError(f"La ruta no corresponde a un archivo: {file_path}")

    # raise -> genera una excepcion y detiene el flujo normal

    # ================================ Funcion que valida las columnas ==========================

def validate_columns(
        actual_columns: list[str],
        required_columns: list[str]
) -> None:
    """
    Valida estrictamente la estructura del archivo
    """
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

    if missing_columns or duplicated_columns:
        message = "El archivo no cumple con el contrato estructural."

        if missing_columns or duplicated_columns:
            message = f"\nColumnas faltantes: {sorted(missing_columns)}"

        raise ValueError(message)

def extract_csv(
        file_path: Path,
        required_columns: list[str]
) -> list[dict[str, str]]:
    """
    Extrae registros despued de validar la estructura del CSV
    """

    # TODO: Terminar la funcion extract_csv

    logger.info("Iniciando extraccion del archivo: %s", file_path.name)

    validate_file(file_path)
    
    logger.info("Archivo localizado correctamente: %s", file_path)

    with open(
        file_path, 
        mode="r", 
        encoding="utf-8-sig",
        newline="",
    ) as csv_file:

        reader = csv.DictReader(csv_file)

        if reader.fieldnames is None:
            raise ValueError(" El archivo csv no contiene encabezados ")

        actual_columns: list[str] = []

        for column in reader.fieldnames:
            actual_columns.append(column.strip())

        validate_columns(actual_columns, required_columns)

        reader.fieldnames = actual_columns

        logger.info("Contracto estructural validado correctamente")

        records = list(reader)

        logger.info("Registros extraidos: %s", len(records))

        return records