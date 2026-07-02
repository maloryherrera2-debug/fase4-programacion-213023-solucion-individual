"""
Archivo: excepciones.py
Descripción: Excepciones personalizadas para el Sistema Integral de Gestión
de Clientes, Servicios y Reservas de Software FJ.
"""


class SistemaGestionError(Exception):
    """Excepción base para los errores propios del sistema."""
    pass


class CampoObligatorioError(SistemaGestionError):
    """Se lanza cuando un campo obligatorio está vacío."""
    pass


class ClienteInvalidoError(SistemaGestionError):
    """Se lanza cuando los datos de un cliente son inválidos."""
    pass


class DocumentoInvalidoError(ClienteInvalidoError):
    """Se lanza cuando el documento del cliente no cumple las reglas."""
    pass


class CorreoInvalidoError(ClienteInvalidoError):
    """Se lanza cuando el correo electrónico no tiene un formato válido."""
    pass


class TelefonoInvalidoError(ClienteInvalidoError):
    """Se lanza cuando el teléfono no tiene un formato válido."""
    pass


class ServicioInvalidoError(SistemaGestionError):
    """Se lanza cuando un servicio tiene datos o parámetros inválidos."""
    pass


class ServicioNoDisponibleError(ServicioInvalidoError):
    """Se lanza cuando se intenta usar un servicio no disponible."""
    pass


class ParametroServicioInvalidoError(ServicioInvalidoError):
    """Se lanza cuando un parámetro del servicio no es válido."""
    pass


class ReservaInvalidaError(SistemaGestionError):
    """Se lanza cuando una reserva no puede ser creada o procesada."""
    pass


class DuracionInvalidaError(ReservaInvalidaError):
    """Se lanza cuando la duración de una reserva no es válida."""
    pass


class OperacionNoPermitidaError(SistemaGestionError):
    """Se lanza cuando se intenta realizar una operación no permitida."""
    pass


class CalculoCostoError(SistemaGestionError):
    """Se lanza cuando ocurre un error calculando costos."""
    pass
