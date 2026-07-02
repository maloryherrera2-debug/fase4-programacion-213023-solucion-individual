"""
Archivo: app_tkinter.py
Descripción: Interfaz gráfica sencilla con Tkinter para el sistema Software FJ.
"""

import tkinter as tk
from tkinter import messagebox

from exceptions.excepciones import SistemaGestionError
from models.cliente import Cliente
from models.reserva import Reserva
from services.asesoria_especializada import AsesoriaEspecializada


class SoftwareFJApp:
    """Interfaz gráfica básica para crear cliente y procesar una reserva de asesoría."""

    def __init__(self, root):
        self.root = root
        self.root.title("Software FJ - Gestión de Reservas")
        self.root.geometry("520x420")

        self.cliente = None
        self.servicio = AsesoriaEspecializada("A001", "Python", "avanzada", 80000)

        tk.Label(root, text="Sistema Software FJ", font=("Arial", 16, "bold")).pack(pady=10)

        formulario = tk.Frame(root)
        formulario.pack(pady=10)

        self.entradas = {}
        campos = ["Documento", "Nombre", "Correo", "Teléfono", "Horas asesoría"]

        for i, campo in enumerate(campos):
            tk.Label(formulario, text=campo).grid(row=i, column=0, sticky="w", padx=5, pady=5)
            entrada = tk.Entry(formulario, width=35)
            entrada.grid(row=i, column=1, padx=5, pady=5)
            self.entradas[campo] = entrada

        tk.Button(root, text="Crear cliente", command=self.crear_cliente).pack(pady=5)
        tk.Button(root, text="Procesar reserva", command=self.procesar_reserva).pack(pady=5)

        self.salida = tk.Text(root, height=9, width=60)
        self.salida.pack(pady=10)

    def crear_cliente(self):
        try:
            self.cliente = Cliente(
                documento=self.entradas["Documento"].get(),
                nombre=self.entradas["Nombre"].get(),
                correo=self.entradas["Correo"].get(),
                telefono=self.entradas["Teléfono"].get()
            )
        except SistemaGestionError as error:
            messagebox.showerror("Error controlado", str(error))
        else:
            self.salida.insert(tk.END, f"Cliente creado: {self.cliente.mostrar_informacion()}\n")

    def procesar_reserva(self):
        try:
            if self.cliente is None:
                raise SistemaGestionError("Primero debe crear un cliente válido.")

            horas = float(self.entradas["Horas asesoría"].get())
            reserva = Reserva("R-TK-001", self.cliente, self.servicio, horas)
            total = reserva.procesar(impuesto=0.19, descuento=0.05)

        except ValueError as error:
            messagebox.showerror("Error de dato", f"Las horas deben ser numéricas. Detalle: {error}")
        except SistemaGestionError as error:
            messagebox.showerror("Error controlado", str(error))
        else:
            self.salida.insert(tk.END, f"Reserva procesada. Total: ${total:,.0f}\n")


if __name__ == "__main__":
    ventana = tk.Tk()
    app = SoftwareFJApp(ventana)
    ventana.mainloop()
