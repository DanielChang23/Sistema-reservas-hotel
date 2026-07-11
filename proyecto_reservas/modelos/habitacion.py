class Habitacion:
    """
    Representa una habitacion del hotel.
    Todos los atributos son privados y se accede a ellos mediante
    propiedades, siguiendo el diagrama de clases UML.
    """

    def __init__(self, id_habitacion: int, numero: int, tipo: str,
                 precio_noche: float, disponibilidad: bool = True):
        self._id_habitacion = id_habitacion
        self._numero = numero
        self._tipo = tipo
        self._precio_noche = precio_noche
        self._disponibilidad = disponibilidad

    @property
    def id_habitacion(self) -> int:
        return self._id_habitacion

    @property
    def numero(self) -> int:
        return self._numero

    @property
    def tipo(self) -> str:
        return self._tipo

    @property
    def precio_noche(self) -> float:
        return self._precio_noche

    @precio_noche.setter
    def precio_noche(self, nuevo_precio: float) -> None:
        if nuevo_precio < 0:
            raise ValueError("El precio no puede ser negativo")
        self._precio_noche = nuevo_precio

    @property
    def disponibilidad(self) -> bool:
        return self._disponibilidad

    @disponibilidad.setter
    def disponibilidad(self, nueva_disponibilidad: bool) -> None:
        self._disponibilidad = nueva_disponibilidad

    def calcular_precio_total(self, dias: int, descuento: float = 0.0) -> float:
        """
        Calcula el precio total de la estadia.
        El parametro 'descuento' es opcional (0.0 por defecto), lo que en
        Python resuelve la sobrecarga de metodo definida en el diagrama UML
        (calcular_precio_total(dias) y calcular_precio_total(dias, descuento)).
        """
        subtotal = self._precio_noche * dias
        return subtotal - (subtotal * descuento)
