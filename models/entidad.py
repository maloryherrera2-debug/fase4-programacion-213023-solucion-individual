"""
Archivo: entidad.py
Descripción: Clase abstracta base para las entidades del sistema.
"""

from abc import ABC, abstractmethod


class EntidadSistema(ABC):
    """
    Clase abstracta que representa una entidad general del sistema.

    Aplica el principio de abstracción porque define una estructura común
    y obliga a las clases hijas a implementar el método mostrar_informacion.
    """

    def __init__(self, identificador: str, nombre: str):
        self._identificador = identificador
        self._nombre = nombre

    @property
    def identificador(self):
        """Retorna el identificador de la entidad."""
        return self._identificador

    @property
    def nombre(self):
        """Retorna el nombre de la entidad."""
        return self._nombre

    @abstractmethod
    def mostrar_informacion(self):
        """Debe retornar la información principal de la entidad."""
        pass
