"""
Archivo: reserva.py
Descripción: Clase Reserva que integra clientes, servicios, duración y estado.
"""

from exceptions.excepciones import (
    CalculoCostoError,
    DuracionInvalidaError,
    OperacionNoPermitidaError,
    ReservaInvalidaError,
)
from models.cliente import Cliente
from models.servicio import Servicio
from utils.logger_config import configurar_logger


logger = configurar_logger()


class Reserva:
    """Representa una reserva de un servicio realizada por un cliente."""

    ESTADOS_VALIDOS = ("PENDIENTE", "CONFIRMADA", "CANCELADA", "PROCESADA")

    def __init__(self, codigo: str, cliente: Cliente, servicio: Servicio, duracion: float, **parametros):
        try:
            if not codigo or str(codigo).strip() == "":
                raise ReservaInvalidaError("El código de la reserva es obligatorio.")
            if not isinstance(cliente, Cliente):
                raise ReservaInvalidaError("El cliente asociado no es válido.")
            if not isinstance(servicio, Servicio):
                raise ReservaInvalidaError("El servicio asociado no es válido.")
            if duracion <= 0:
                raise DuracionInvalidaError("La duración debe ser mayor que cero.")

            servicio.validar_disponibilidad()

        except Exception as error:
            logger.error("Error creando reserva: %s", error)
            raise ReservaInvalidaError(
                f"No fue posible crear la reserva. Detalle: {error}"
            ) from error

        else:
            self.codigo = str(codigo).strip()
            self.cliente = cliente
            self.servicio = servicio
            self.duracion = float(duracion)
            self.parametros = parametros
            self.estado = "PENDIENTE"
            self.total = 0.0
            logger.info("Reserva creada correctamente: %s", self.codigo)

    def confirmar(self):
        try:
            if self.estado != "PENDIENTE":
                raise OperacionNoPermitidaError(
                    f"No se puede confirmar una reserva en estado {self.estado}."
                )
            self.estado = "CONFIRMADA"

        except Exception as error:
            logger.error("Error confirmando reserva %s: %s", self.codigo, error)
            raise ReservaInvalidaError(
                f"No fue posible confirmar la reserva. Detalle: {error}"
            ) from error
        else:
            logger.info("Reserva confirmada: %s", self.codigo)
            return True

    def cancelar(self):
        try:
            if self.estado == "PROCESADA":
                raise OperacionNoPermitidaError("No se puede cancelar una reserva ya procesada.")
            if self.estado == "CANCELADA":
                raise OperacionNoPermitidaError("La reserva ya se encuentra cancelada.")

            self.estado = "CANCELADA"

        except Exception as error:
            logger.error("Error cancelando reserva %s: %s", self.codigo, error)
            raise ReservaInvalidaError(
                f"No fue posible cancelar la reserva. Detalle: {error}"
            ) from error
        else:
            logger.info("Reserva cancelada: %s", self.codigo)
            return True

    def procesar(self, impuesto: float = 0.0, descuento: float = 0.0):
        """
        Procesa la reserva y calcula el total del servicio.

        Usa parámetros opcionales para simular sobrecarga en Python:
        procesar(), procesar(impuesto=...), procesar(impuesto=..., descuento=...).
        """
        try:
            if self.estado == "CANCELADA":
                raise OperacionNoPermitidaError("No se puede procesar una reserva cancelada.")
            if self.estado == "PROCESADA":
                raise OperacionNoPermitidaError("La reserva ya fue procesada.")
            if self.estado == "PENDIENTE":
                self.confirmar()

            self.total = self.servicio.calcular_costo(
                self.duracion,
                impuesto=impuesto,
                descuento=descuento,
                **self.parametros
            )
            self.estado = "PROCESADA"

        except Exception as error:
            logger.error("Error procesando reserva %s: %s", self.codigo, error)
            raise CalculoCostoError(
                f"No fue posible procesar la reserva. Detalle: {error}"
            ) from error
        else:
            logger.info("Reserva procesada: %s | Total: %s", self.codigo, self.total)
            return self.total
        finally:
            logger.info("Finalizó operación procesar para reserva %s", self.codigo)

    def mostrar_informacion(self):
        return {
            "codigo": self.codigo,
            "cliente": self.cliente.nombre,
            "servicio": self.servicio.nombre,
            "duracion": self.duracion,
            "estado": self.estado,
            "total": self.total,
            "parametros": self.parametros,
        }
