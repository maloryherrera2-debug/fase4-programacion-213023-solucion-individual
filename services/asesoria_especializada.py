"""
Archivo: asesoria_especializada.py
Descripción: Servicio especializado para asesorías profesionales.
"""

from exceptions.excepciones import CalculoCostoError, ParametroServicioInvalidoError
from models.servicio import Servicio
from utils.logger_config import configurar_logger


logger = configurar_logger()


class AsesoriaEspecializada(Servicio):
    """Servicio de asesoría especializada por horas."""

    RECARGOS = {
        "basica": 1.0,
        "intermedia": 1.25,
        "avanzada": 1.5,
    }

    def __init__(self, codigo: str, area: str, nivel: str, tarifa_base: float, disponible: bool = True):
        self.area = area
        self.nivel = nivel.lower()
        super().__init__(codigo, f"Asesoría {area}", tarifa_base, disponible)

    def validar_parametros(self, duracion: float):
        try:
            if duracion <= 0:
                raise ParametroServicioInvalidoError("La duración debe ser mayor que cero.")
            if self.nivel not in self.RECARGOS:
                raise ParametroServicioInvalidoError(
                    "El nivel debe ser: basica, intermedia o avanzada."
                )
        except Exception as error:
            logger.error("Parámetros inválidos en AsesoriaEspecializada: %s", error)
            raise ParametroServicioInvalidoError(
                f"Parámetros inválidos para asesoría. Detalle: {error}"
            ) from error
        else:
            return True

    def calcular_costo(self, duracion: float, impuesto: float = 0.0, descuento: float = 0.0):
        try:
            self.validar_disponibilidad()
            self.validar_parametros(duracion)

            subtotal = self.tarifa_base * duracion * self.RECARGOS[self.nivel]
            total = self.aplicar_ajustes(subtotal, impuesto, descuento)

        except Exception as error:
            logger.error("Error calculando costo de AsesoriaEspecializada: %s", error)
            raise CalculoCostoError(
                f"No fue posible calcular el costo de la asesoría. Detalle: {error}"
            ) from error
        else:
            logger.info("Costo calculado para AsesoriaEspecializada: %s", total)
            return total

    def describir_servicio(self):
        return f"Asesoría en {self.area}, nivel {self.nivel}."
