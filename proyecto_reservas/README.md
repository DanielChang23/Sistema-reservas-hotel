# Sistema de Reservas - Avance de Implementacion (Taller 12)

**Materia:** Lenguaje de Programacion 2
**Grupo 4:** Jairo Rosero, Yeison Rivera, Luis Zuñiga, Luis Marquez, Nestor Chang

## Estructura del proyecto

```
proyecto_reservas/
├── main.py                      # Punto de entrada
├── modelos/
│   ├── persona.py                # Clase abstracta, encapsulamiento con @property
│   ├── huesped.py                # Hereda de Persona
│   ├── habitacion.py             # Encapsulamiento + calcular_precio_total()
│   └── reserva.py                # Relaciona Huesped y Habitacion
├── estructuras/
│   └── pila_deshacer.py          # Estructura LIFO (avance inicial)
├── database/
│   ├── crear_bd.py               # Genera reservas.db (SQLite)
│   └── reservas.db               # Base de datos con las tablas principales
└── gui/
    └── ventana_principal.py      # Interfaz grafica preliminar (tkinter)
```

## Que cubre este avance (25%)

1. **Estructura inicial del proyecto**: organizada en modulos (`modelos`, `estructuras`, `database`, `gui`).
2. **Clases del dominio con encapsulamiento**: `Persona` (abstracta), `Huesped`, `Habitacion` y `Reserva`, todas con atributos privados (`_atributo`) expuestos mediante `@property`, coherentes con el diagrama de clases UML de la Tarea 12.
3. **Estructura de datos (Pila)**: `PilaDeshacer` implementada y probada de forma independiente (ver `estructuras/pila_deshacer.py`). Aun no esta integrada al 100% con la GUI ni con la base de datos; esa integracion se completa en las semanas 13 y 14.
4. **Base de datos SQLite**: `database/crear_bd.py` genera `reservas.db` con las tablas `Huespedes`, `Habitacion` y `Reservas`, con sus llaves primarias y foraneas, coherentes con el modelo entidad-relacion presentado en la Tarea 12. El archivo puede abrirse directamente en DB Browser for SQLite.
5. **Interfaz grafica preliminar**: ventana en `tkinter` con un formulario para registrar huespedes (`gui/ventana_principal.py`). Version inicial, aun sin todas las funcionalidades del sistema.

## Como ejecutar

```bash
python main.py
```

Esto crea la base de datos (si no existe) y abre la interfaz grafica preliminar.

Para probar la pila de forma aislada:

```bash
python estructuras/pila_deshacer.py
```

## Pendiente para las siguientes entregas (semanas 13 y 14)

- Integrar la Pila de deshacer y la Cola de lista de espera con el flujo completo de reservas.
- Conectar la GUI directamente a la base de datos SQLite.
- Implementar algoritmos de ordenamiento y busqueda sobre habitaciones/reservas.
- Completar todas las funcionalidades de la interfaz grafica.
