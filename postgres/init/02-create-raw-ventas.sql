"""
Punto de entrada principal del pipeline
"""

import logging
from pathlib import Path

from src.config.logging_config import setup_logging
from src.contracts.ventas_contract import REQUIRED_COLUMNS
from src.extract.csv_extractor import extract_csv
from src.quality.ventas_quality import (
    diagnosticar_calidad_detallada,
    construir_vista_investigacion,
)

from src.quality.ventas_policy import (
    aplicar_politica_calidad,
    separar_por_estado,
    preparar_aptos,
)

from src.transform.ventas_transformer import transform_ventas


PROJECT_ROOT = Path(__file__).resolve().parent.parent

VENTAS_FILE = PROJECT_ROOT / "data" / "incoming" / "ventas.csv"
# VENTAS_FILE = PROJECT_ROOT / "data" / "test_cases" / "ventas_cantidad_invalida.csv"


logger = logging.getLogger(__name__)


def main() -> None:
    """
    Coordina la extracción, transformación y calidad de ventas
    """

    setup_logging(PROJECT_ROOT)
    logger.info("Inicio del Pipeline")

    try:
        records = extract_csv(VENTAS_FILE, REQUIRED_COLUMNS)
        logger.info("Extraccion Finalizada Correctamente")

        if records:
            df_ventas = transform_ventas(records)
            logger.info("Transformación inicial de ventas finalizada correctamente.")
            df_diagnostico = diagnosticar_calidad_detallada(df_ventas)
            df_clasificado = aplicar_politica_calidad(df_diagnostico)
            df_aptos_final = preparar_aptos(df_ventas, df_clasificado)
            df_investigacion = construir_vista_investigacion(records, df_clasificado)
            _, df_rechazados_final, df_revision_final = separar_por_estado(
                df_investigacion
            )

            total_registros = len(df_diagnostico)
            total_con_problemas = int(df_diagnostico["tiene_problemas"].sum())
            logger.info(
                "Diagnostico de calidad: %s registros analizados, "
                "%s con problemas y %s sin problemas detectados.",
                total_registros,
                total_con_problemas,
                total_registros - total_con_problemas,
            )

            conteo_estados = df_clasificado["estado_calidad"].value_counts()
            logger.info(
                "Clasificación de calidad: %s aptos, %s rechazados y %s en revision. ",
                int(conteo_estados.get("APTO", 0)),
                int(conteo_estados.get("RECHAZADO", 0)),
                int(conteo_estados.get("REVISION", 0)),
            )

            logger.info(
                "Salidas preparadas: %s aptos transformados, "
                "%s rechazados y %s en revisión con valores originales.",
                len(df_aptos_final),
                len(df_rechazados_final),
                len(df_revision_final),
            )

        else:
            logger.warning(
                "El archivo fue extraído correctamente, pero no contiene registros"
            )

    except FileNotFoundError as error:
        logger.error("Error de archivo: %s", error)
        raise

    except ValueError as error:
        logger.error("Error de estructura: %s", error)
        raise
    finally:
        logger.info("Fin de la ejecución")


if __name__ == "__main__":
    main()