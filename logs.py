
# ============================================
# SOFTWARE FJ
# Archivo: logs.py
# Descripcion: Registro de eventos y errores
# ============================================

import logging
import os

# Crear la carpeta logs automaticamente si no existe
CARPETA_LOGS = "logs"

if not os.path.exists(CARPETA_LOGS):
    os.makedirs(CARPETA_LOGS)

# Ruta del archivo donde se guardaran los registros
ARCHIVO_LOG = os.path.join(CARPETA_LOGS, "sistema.log")


# Configuracion del sistema de registro
logger = logging.getLogger("SoftwareFJ")
logger.setLevel(logging.DEBUG)

# Evitar duplicar los registros si se importa varias veces
if not logger.handlers:

    # Guardar los registros en un archivo
    manejador_archivo = logging.FileHandler(
        ARCHIVO_LOG,
        encoding="utf-8"
    )

    # Definir el formato de los registros
    formato = logging.Formatter(
        "%(asctime)s - %(levelname)s - %(message)s"
    )

    manejador_archivo.setFormatter(formato)
    logger.addHandler(manejador_archivo)


# Registrar eventos importantes del sistema
def registrar_evento(mensaje):
    logger.info(mensaje)


# Registrar advertencias
def registrar_advertencia(mensaje):
    logger.warning(mensaje)


# Registrar errores
def registrar_error(mensaje, error=None):

    if error is not None:
        logger.error(
            f"{mensaje}: {error}",
            exc_info=True
        )
    else:
        logger.error(mensaje)


# Registrar errores criticos
def registrar_critico(mensaje):
    logger.critical(mensaje)


# Mensaje de inicio del sistema
def iniciar_registro():
    registrar_evento("Software FJ system started successfully.")


# Mensaje de cierre del sistema
def cerrar_registro():
    registrar_evento("Software FJ system closed.")
