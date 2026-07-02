"""
Archivo: reserva_sala.py
Descripción: Servicio especializado para reserva de salas.
"""

from exceptions.excepciones import CalculoCostoError, ParametroServicioInvalidoError
from models.servicio import Servicio
from utils.logger_config import configurar_logger


logger = configurar_logger()


class ReservaSala(Servicio):
    """Servicio para reservar salas por horas."""

    def __init__(self, codigo: str, tipo_sala: str, capacidad: int, tarifa_base: float, disponible: bool = True):
        self.tipo_sala = tipo_sala
        self.capacidad = capacidad
        super().__init__(codigo, f"Reserva de sala {tipo_sala}", tarifa_base, disponible)

    def validar_parametros(self, duracion: float, personas: int = 1):
        try:
            if duracion <= 0:
                raise ParametroServicioInvalidoError("La duración debe ser mayor que cero.")
            if personas <= 0:
                raise ParametroServicioInvalidoError("El número de personas debe ser mayor que cero.")
            if personas > self.capacidad:
                raise ParametroServicioInvalidoError(
                    f"La sala tiene capacidad máxima para {self.capacidad} personas."
                )
        except Exception as error:
            logger.error("Parámetros inválidos en ReservaSala: %s", error)
            raise ParametroServicioInvalidoError(
                f"Parámetros inválidos para reserva de sala. Detalle: {error}"
            ) from error
        else:
            return True

    def calcular_costo(self, duracion: float, impuesto: float = 0.0, descuento: float = 0.0, personas: int = 1):
        try:
            self.validar_disponibilidad()
            self.validar_parametros(duracion, personas)

            recargo = 1.15 if self.tipo_sala.lower() == "premium" else 1.0
            subtotal = self.tarifa_base * duracion * recargo
            total = self.aplicar_ajustes(subtotal, impuesto, descuento)

        except Exception as error:
            logger.error("Error calculando costo de ReservaSala: %s", error)
            raise CalculoCostoError(
                f"No fue posible calcular el costo de la sala. Detalle: {error}"
            ) from error
        else:
            logger.info("Costo calculado para ReservaSala: %s", total)
            return total

    def describir_servicio(self):
        return f"Sala tipo {self.tipo_sala} con capacidad para {self.capacidad} personas."
