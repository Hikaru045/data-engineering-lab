import logging

logger = logging.getLogger(__name__)

def extraer_datos ():

    logger.info("Estrayendo datos")

    datos = ["Juan", "Pedro", "Arcadia"]

    logger.info("Extraidos %d registros", len(datos))
    
    return datos  