"""
Archivo: simulaciones.py
Descripción: Ejecuta mínimo 10 operaciones completas, válidas e inválidas,
para demostrar estabilidad, excepciones y logs del sistema.
"""

from exceptions.excepciones import SistemaGestionError
from models.cliente import Cliente
from models.reserva import Reserva
from services.alquiler_equipo import AlquilerEquipo
from services.asesoria_especializada import AsesoriaEspecializada
from services.reserva_sala import ReservaSala
from utils.logger_config import configurar_logger


logger = configurar_logger()


def ejecutar_caso(numero, descripcion, funcion):
    print(f"\nSIMULACIÓN {numero}: {descripcion}")
    print("-" * 70)

    try:
        resultado = funcion()

    except SistemaGestionError as error:
        logger.error("Simulación %s con error controlado: %s", numero, error)
        print(f"Error controlado: {error}")

    except Exception as error:
        logger.exception("Simulación %s con error no esperado: %s", numero, error)
        print(f"Error no esperado, pero controlado por el sistema: {error}")

    else:
        logger.info("Simulación %s ejecutada correctamente", numero)
        print("Operación exitosa:")
        print(resultado)

    finally:
        print("La aplicación continúa funcionando.")


def simulaciones():
    cliente_base = None
    sala_base = None
    equipo_base = None
    asesoria_base = None

    def caso_1():
        nonlocal cliente_base
        cliente_base = Cliente("123456789", "Malory Herrera", "malory@example.com", "3101234567")
        return cliente_base.mostrar_informacion()

    def caso_2():
        return Cliente("123456789", "", "malory@example.com", "3101234567")

    def caso_3():
        return Cliente("ABC123", "Carlos Perez", "carlos@example.com", "3101234567")

    def caso_4():
        return Cliente("987654321", "Ana Torres", "correo_invalido", "3101234567")

    def caso_5():
        nonlocal sala_base
        sala_base = ReservaSala("S001", "premium", 12, 50000)
        return sala_base.mostrar_informacion()

    def caso_6():
        return ReservaSala("S002", "estandar", 8, -10000)

    def caso_7():
        nonlocal equipo_base
        equipo_base = AlquilerEquipo("E001", "computador portátil", 5, 30000)
        return equipo_base.mostrar_informacion()

    def caso_8():
        nonlocal asesoria_base
        asesoria_base = AsesoriaEspecializada("A001", "Python", "avanzada", 80000)
        reserva = Reserva("R001", cliente_base, asesoria_base, 2)
        total = reserva.procesar(impuesto=0.19, descuento=0.10)
        return {"reserva": reserva.mostrar_informacion(), "total": total}

    def caso_9():
        reserva = Reserva("R002", cliente_base, sala_base, 3, personas=6)
        total = reserva.procesar(impuesto=0.19)
        return {"reserva": reserva.mostrar_informacion(), "total": total}

    def caso_10():
        return Reserva("R003", cliente_base, sala_base, 0, personas=4)

    def caso_11():
        sala_no_disponible = ReservaSala("S003", "estandar", 10, 40000, disponible=False)
        return Reserva("R004", cliente_base, sala_no_disponible, 2, personas=5)

    def caso_12():
        reserva = Reserva("R005", cliente_base, equipo_base, 4, cantidad=20)
        return reserva.procesar()

    def caso_13():
        reserva = Reserva("R006", cliente_base, equipo_base, 1, cantidad=1)
        reserva.cancelar()
        return reserva.procesar()

    def caso_14():
        cliente_base.actualizar_contacto(correo="nuevo.correo@example.com")
        return cliente_base.mostrar_informacion()

    casos = [
        (1, "Registro válido de cliente", caso_1),
        (2, "Registro inválido de cliente sin nombre", caso_2),
        (3, "Registro inválido con documento alfanumérico", caso_3),
        (4, "Registro inválido con correo incorrecto", caso_4),
        (5, "Creación correcta de servicio ReservaSala", caso_5),
        (6, "Creación incorrecta de servicio con tarifa negativa", caso_6),
        (7, "Creación correcta de servicio AlquilerEquipo", caso_7),
        (8, "Reserva exitosa de asesoría especializada", caso_8),
        (9, "Reserva exitosa de sala premium", caso_9),
        (10, "Reserva fallida con duración cero", caso_10),
        (11, "Reserva fallida con servicio no disponible", caso_11),
        (12, "Reserva fallida por cantidad de equipos no disponible", caso_12),
        (13, "Operación no permitida: procesar reserva cancelada", caso_13),
        (14, "Actualización válida de datos de contacto", caso_14),
    ]

    for numero, descripcion, funcion in casos:
        ejecutar_caso(numero, descripcion, funcion)


if __name__ == "__main__":
    simulaciones()
