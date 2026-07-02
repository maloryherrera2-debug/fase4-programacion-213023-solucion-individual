"""
Archivo: alquiler_equipo.py
Descripción: Servicio especializado para alquiler de equipos.
"""

from exceptions.excepciones import CalculoCostoError, ParametroServicioInvalidoError
from models.servicio import Servicio
from utils.logger_config import configurar_logger


logger = configurar_logger()


class AlquilerEquipo(Servicio):
    """Servicio para alquilar equipos por tiempo determinado."""

    def __init__(self, codigo: str, tipo_equipo: str, cantidad_disponible: int, tarifa_base: float, disponible: bool = True):
        self.tipo_equipo = tipo_equipo
        self.cantidad_disponible = cantidad_disponible
        super().__init__(codigo, f"Alquiler de {tipo_equipo}", tarifa_base, disponible)

    def validar_parametros(self, duracion: float, cantidad: int = 1):
        try:
            if duracion <= 0:
                raise ParametroServicioInvalidoError("La duración debe ser mayor que cero.")
            if cantidad <= 0:
                raise ParametroServicioInvalidoError("La cantidad debe ser mayor que cero.")
            if cantidad > self.cantidad_disponible:
                raise ParametroServicioInvalidoError(
                    f"Solo hay {self.cantidad_disponible} equipos disponibles."
                )
        except Exception as error:
            logger.error("Parámetros inválidos en AlquilerEquipo: %s", error)
            raise ParametroServicioInvalidoError(
                f"Parámetros inválidos para alquiler de equipo. Detalle: {error}"
            ) from error
        else:
            return True

    def calcular_costo(self, duracion: float, impuesto: float = 0.0, descuento: float = 0.0, cantidad: int = 1):
        try:
            self.validar_disponibilidad()
            self.validar_parametros(duracion, cantidad)

            subtotal = self.tarifa_base * duracion * cantidad
            total = self.aplicar_ajustes(subtotal, impuesto, descuento)

        except Exception as error:
            logger.error("Error calculando costo de AlquilerEquipo: %s", error)
            raise CalculoCostoError(
                f"No fue posible calcular el costo del alquiler. Detalle: {error}"
            ) from error
        else:
            logger.info("Costo calculado para AlquilerEquipo: %s", total)
            return total

    def describir_servicio(self):
        return f"Alquiler de equipo tipo {self.tipo_equipo}. Disponibles: {self.cantidad_disponible}."
