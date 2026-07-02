# Sistema Integral de Gestión de Clientes, Servicios y Reservas - Software FJ

## Curso

Programación - Código 213023  
Fase 4 - Componente práctico - Prácticas simuladas

## Descripción general

Este proyecto desarrolla una solución orientada a objetos para la empresa **Software FJ**, encargada de gestionar clientes, servicios y reservas. La aplicación se construye en Python, sin usar bases de datos. La información se maneja mediante objetos y listas internas, mientras que los eventos y errores se registran en un archivo de logs.

El sistema aplica principios de programación orientada a objetos: abstracción, herencia, polimorfismo, encapsulamiento y manejo avanzado de excepciones.

## Componentes implementados

- Clase abstracta `EntidadSistema`.
- Clase `Cliente` con validaciones robustas y encapsulamiento.
- Clase abstracta `Servicio`.
- Servicios especializados:
  - `ReservaSala`.
  - `AlquilerEquipo`.
  - `AsesoriaEspecializada`.
- Clase `Reserva` para confirmar, cancelar y procesar reservas.
- Excepciones personalizadas.
- Registro de eventos y errores en `sistema_softwarefj.log`.
- Mínimo 10 simulaciones válidas e inválidas.
- Interfaz gráfica básica con Tkinter.

## Estructura del proyecto

```text
fase4-programacion-213023-solucion-individual/
├── app_tkinter.py
├── main.py
├── README.md
├── solucion_fase4_softwarefj.ipynb
├── exceptions/
├── models/
├── services/
├── tests/
└── utils/
```

## Ejecución

Para ejecutar las simulaciones:

```bash
python main.py
```

También se puede ejecutar directamente:

```bash
python tests/simulaciones.py
```

Para abrir la interfaz gráfica:

```bash
python app_tkinter.py
```

## Simulaciones incluidas

El sistema ejecuta 14 simulaciones, incluyendo:

1. Registro válido de cliente.
2. Registro inválido de cliente sin nombre.
3. Documento inválido.
4. Correo inválido.
5. Creación correcta de servicio.
6. Servicio con tarifa inválida.
7. Creación de alquiler de equipo.
8. Reserva exitosa de asesoría.
9. Reserva exitosa de sala.
10. Reserva con duración cero.
11. Servicio no disponible.
12. Cantidad de equipos no disponible.
13. Procesamiento de reserva cancelada.
14. Actualización válida de contacto.

## Estado

Proyecto completo para entrega individual.
