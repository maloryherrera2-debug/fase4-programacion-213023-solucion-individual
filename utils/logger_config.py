"""
Archivo: logger_config.py
Descripción: Configuración del archivo de logs del sistema Software FJ.
"""

import logging
from pathlib import Path


def configurar_logger(nombre: str = "softwarefj", archivo: str = "sistema_softwarefj.log"):
    """
    Configura y retorna un logger para registrar eventos y errores.

    Args:
        nombre (str): Nombre interno del logger.
        archivo (str): Nombre del archivo de logs.

    Returns:
        logging.Logger: Logger configurado.
    """
    ruta_log = Path(archivo)

    logger = logging.getLogger(nombre)
    logger.setLevel(logging.INFO)
    logger.propagate = False

    # Evita duplicar manejadores si el logger se llama más de una vez.
    if not logger.handlers:
        manejador_archivo = logging.FileHandler(ruta_log, encoding="utf-8")
        formato = logging.Formatter(
            "%(asctime)s | %(levelname)s | %(name)s | %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S"
        )
        manejador_archivo.setFormatter(formato)
        logger.addHandler(manejador_archivo)

    return logger
