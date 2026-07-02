"""
Archivo: servicio.py
Descripción: Clase abstracta Servicio para los servicios ofrecidos por Software FJ.
"""

from abc import abstractmethod

from exceptions.excepciones import (
    CalculoCostoError,
    ParametroServicioInvalidoError,
    ServicioInvalidoError,
    ServicioNoDisponibleError,
)
from models.entidad import EntidadSistema
from utils.logger_config import configurar_logger


logger = configurar_logger()


class Servicio(EntidadSistema):
    """
    Clase abstracta que representa un servicio general.

    Las clases hijas deben sobrescribir los métodos calcular_costo,
    describir_servicio y validar_parametros.
    """

    def __init__(self, codigo: str, nombre: str, tarifa_base: float, disponible: bool = True):
        try:
            if not codigo or str(codigo).strip() == "":
                raise ServicioInvalidoError("El código del servicio es obligatorio.")
            if not nombre or str(nombre).strip() == "":
                raise ServicioInvalidoError("El nombre del servicio es obligatorio.")
            if tarifa_base <= 0:
                raise ParametroServicioInvalidoError("La tarifa base debe ser mayor que cero.")

        except Exception as error:
            logger.error("Error creando servicio: %s", error)
            raise ServicioInvalidoError(
                f"No fue posible crear el servicio. Detalle: {error}"
            ) from error

        else:
            super().__init__(str(codigo).strip(), str(nombre).strip().title())
            self._tarifa_base = float(tarifa_base)
            self._disponible = bool(disponible)
            logger.info("Servicio creado: %s - %s", self.identificador, self.nombre)

    @property
    def tarifa_base(self):
        return self._tarifa_base

    @property
    def disponible(self):
        return self._disponible

    def activar_servicio(self):
        self._disponible = True
        logger.info("Servicio activado: %s", self.identificador)

    def desactivar_servicio(self):
        self._disponible = False
        logger.info("Servicio desactivado: %s", self.identificador)

    def validar_disponibilidad(self):
        if not self._disponible:
            raise ServicioNoDisponibleError(f"El servicio {self.nombre} no está disponible.")
        return True

    def aplicar_ajustes(self, subtotal: float, impuesto: float = 0.0, descuento: float = 0.0):
        """
        Aplica impuesto y descuento al subtotal.

        Los parámetros opcionales permiten simular sobrecarga:
        - Solo subtotal.
        - Subtotal con impuesto.
        - Subtotal con impuesto y descuento.
        """
        try:
            if subtotal < 0:
                raise CalculoCostoError("El subtotal no puede ser negativo.")
            if impuesto < 0 or impuesto > 1:
                raise CalculoCostoError("El impuesto debe estar entre 0 y 1.")
            if descuento < 0 or descuento > 1:
                raise CalculoCostoError("El descuento debe estar entre 0 y 1.")

            total = subtotal + (subtotal * impuesto)
            total = total - (total * descuento)

        except Exception as error:
            logger.error("Error aplicando ajustes al costo: %s", error)
            raise CalculoCostoError(
                f"No fue posible aplicar ajustes al costo. Detalle: {error}"
            ) from error
        else:
            return round(total, 2)
        finally:
            logger.info("Finalizó cálculo de ajustes para servicio")

    @abstractmethod
    def validar_parametros(self, *args, **kwargs):
        pass

    @abstractmethod
    def calcular_costo(self, duracion: float, impuesto: float = 0.0, descuento: float = 0.0):
        pass

    @abstractmethod
    def describir_servicio(self):
        pass

    def mostrar_informacion(self):
        return {
            "codigo": self.identificador,
            "nombre": self.nombre,
            "tarifa_base": self.tarifa_base,
            "disponible": self.disponible,
            "descripcion": self.describir_servicio(),
        }
