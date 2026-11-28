
# ==================================================
# SOFTWARE FJ
# Archivo: entidades.py
# Descripcion: Clase abstracta de entidades
# ==================================================

from abc import ABC, abstractmethod


class Entidad(ABC):
    """
    Clase abstracta que representa una entidad
    general del sistema Software FJ.
    """

    def __init__(self, identificacion, nombre):
        if not identificacion:
            raise ValueError("Identification cannot be empty.")

        if not nombre or not nombre.strip():
            raise ValueError("Name cannot be empty.")

        self.__identificacion = identificacion
        self.__nombre = nombre.strip()

    @property
    def identificacion(self):
        return self.__identificacion

    @property
    def nombre(self):
        return self.__nombre

    @abstractmethod
    def describir(self):
        """Metodo abstracto para describir la entidad."""
        pass

    def __str__(self):
        return f"{self.__identificacion} - {self.__nombre}"
