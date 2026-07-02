"""
Archivo: cliente.py
Descripción: Clase Cliente con encapsulamiento, validaciones y excepciones.
"""

import re

from exceptions.excepciones import (
    CampoObligatorioError,
    ClienteInvalidoError,
    CorreoInvalidoError,
    DocumentoInvalidoError,
    TelefonoInvalidoError,
)
from models.entidad import EntidadSistema
from utils.logger_config import configurar_logger


logger = configurar_logger()


class Cliente(EntidadSistema):
    """
    Representa a un cliente de Software FJ.

    Hereda de EntidadSistema y encapsula datos personales como correo,
    teléfono y estado.
    """

    def __init__(self, documento: str, nombre: str, correo: str, telefono: str):
        try:
            self._validar_campo_obligatorio(documento, "documento")
            self._validar_campo_obligatorio(nombre, "nombre")
            self._validar_campo_obligatorio(correo, "correo")
            self._validar_campo_obligatorio(telefono, "teléfono")

            self._validar_documento(documento)
            self._validar_nombre(nombre)
            self._validar_correo(correo)
            self._validar_telefono(telefono)

        except Exception as error:
            logger.error("Error creando cliente: %s", error)
            raise ClienteInvalidoError(
                f"No fue posible crear el cliente. Detalle: {error}"
            ) from error

        else:
            super().__init__(documento.strip(), nombre.strip().title())
            self.__correo = correo.strip().lower()
            self.__telefono = telefono.strip()
            self.__activo = True
            logger.info("Cliente creado correctamente: %s - %s", self.identificador, self.nombre)

    @property
    def correo(self):
        return self.__correo

    @correo.setter
    def correo(self, nuevo_correo: str):
        try:
            self._validar_campo_obligatorio(nuevo_correo, "correo")
            self._validar_correo(nuevo_correo)
        except Exception as error:
            logger.error("Error actualizando correo: %s", error)
            raise CorreoInvalidoError(
                f"No fue posible actualizar el correo. Detalle: {error}"
            ) from error
        else:
            self.__correo = nuevo_correo.strip().lower()
            logger.info("Correo actualizado para cliente %s", self.identificador)

    @property
    def telefono(self):
        return self.__telefono

    @telefono.setter
    def telefono(self, nuevo_telefono: str):
        try:
            self._validar_campo_obligatorio(nuevo_telefono, "teléfono")
            self._validar_telefono(nuevo_telefono)
        except Exception as error:
            logger.error("Error actualizando teléfono: %s", error)
            raise TelefonoInvalidoError(
                f"No fue posible actualizar el teléfono. Detalle: {error}"
            ) from error
        else:
            self.__telefono = nuevo_telefono.strip()
            logger.info("Teléfono actualizado para cliente %s", self.identificador)

    @property
    def activo(self):
        return self.__activo

    def activar(self):
        self.__activo = True
        logger.info("Cliente activado: %s", self.identificador)

    def desactivar(self):
        self.__activo = False
        logger.info("Cliente desactivado: %s", self.identificador)

    def actualizar_contacto(self, correo: str = None, telefono: str = None):
        """
        Actualiza datos de contacto usando parámetros opcionales.

        Esto simula sobrecarga en Python, permitiendo actualizar solo correo,
        solo teléfono o ambos.
        """
        try:
            if correo is None and telefono is None:
                raise CampoObligatorioError("Debe ingresar al menos un dato para actualizar.")

            if correo is not None:
                self.correo = correo

            if telefono is not None:
                self.telefono = telefono

        except Exception as error:
            logger.error("Error actualizando contacto: %s", error)
            raise ClienteInvalidoError(
                f"No fue posible actualizar los datos de contacto. Detalle: {error}"
            ) from error
        else:
            logger.info("Contacto actualizado para cliente %s", self.identificador)
            return True
        finally:
            logger.info("Finalizó operación actualizar_contacto para cliente")

    def mostrar_informacion(self):
        return {
            "documento": self.identificador,
            "nombre": self.nombre,
            "correo": self.__correo,
            "telefono": self.__telefono,
            "activo": self.__activo,
        }

    @staticmethod
    def _validar_campo_obligatorio(valor: str, nombre_campo: str):
        if valor is None or str(valor).strip() == "":
            raise CampoObligatorioError(f"El campo {nombre_campo} es obligatorio.")

    @staticmethod
    def _validar_documento(documento: str):
        documento = str(documento).strip()
        if not documento.isdigit():
            raise DocumentoInvalidoError("El documento solo debe contener números.")
        if len(documento) < 5 or len(documento) > 15:
            raise DocumentoInvalidoError("El documento debe tener entre 5 y 15 dígitos.")

    @staticmethod
    def _validar_nombre(nombre: str):
        nombre = str(nombre).strip()
        if len(nombre) < 3:
            raise ClienteInvalidoError("El nombre debe tener mínimo 3 caracteres.")
        patron_nombre = r"^[A-Za-zÁÉÍÓÚáéíóúÑñ\s]+$"
        if not re.match(patron_nombre, nombre):
            raise ClienteInvalidoError("El nombre solo debe contener letras y espacios.")

    @staticmethod
    def _validar_correo(correo: str):
        correo = str(correo).strip().lower()
        patron_correo = r"^[\w\.-]+@[\w\.-]+\.\w{2,}$"
        if not re.match(patron_correo, correo):
            raise CorreoInvalidoError("El correo electrónico no tiene un formato válido.")

    @staticmethod
    def _validar_telefono(telefono: str):
        telefono = str(telefono).strip()
        patron_telefono = r"^\+?[0-9\s\-]{7,20}$"
        if not re.match(patron_telefono, telefono):
            raise TelefonoInvalidoError(
                "El teléfono debe contener solo números, espacios, guiones o el signo +."
            )
