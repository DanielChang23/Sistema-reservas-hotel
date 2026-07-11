from modelos.huesped import Huesped
from modelos.habitacion import Habitacion


class Reserva:
    """
    Representa una reserva realizada por un huesped sobre una habitacion.
    Guarda el costo_total de forma independiente al precio_noche de la
    habitacion, para conservar el valor pactado aunque el precio cambie
    despues (decision de diseno documentada en la Tarea 12).
    """

    def __init__(self, id_reserva: int, huesped: Huesped, habitacion: Habitacion,
                 fecha_inicio: str, fecha_fin: str):
        self._id_reserva = id_reserva
        self._huesped = huesped
        self._habitacion = habitacion
        self._fecha_inicio = fecha_inicio
        self._fecha_fin = fecha_fin
        self._costo_total = 0.0
        self._estado = "Pendiente"

    @property
    def id_reserva(self) -> int:
        return self._id_reserva

    @property
    def huesped(self) -> Huesped:
        return self._huesped

    @property
    def habitacion(self) -> Habitacion:
        return self._habitacion

    @property
    def fecha_inicio(self) -> str:
        return self._fecha_inicio

    @property
    def fecha_fin(self) -> str:
        return self._fecha_fin

    @property
    def costo_total(self) -> float:
        return self._costo_total

    @property
    def estado(self) -> str:
        return self._estado

    def confirmar_reserva(self) -> None:
        self._habitacion.disponibilidad = False
        self._estado = "Confirmada"
        print(f"Reserva #{self._id_reserva} confirmada para {self._huesped.nombre}")

    def cancelar_reserva(self) -> None:
        self._habitacion.disponibilidad = True
        self._estado = "Cancelada"
        print(f"Reserva #{self._id_reserva} cancelada")
