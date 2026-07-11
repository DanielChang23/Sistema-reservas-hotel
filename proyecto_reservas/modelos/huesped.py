from modelos.persona import Persona


class Huesped(Persona):
    """
    Representa a un huesped del sistema de reservas.
    Hereda de Persona y sobreescribe mostrar_informacion(),
    aplicando polimorfismo tal como se definio en el diagrama UML.
    """

    def __init__(self, id_huesped: int, cedula: str, nombre: str,
                 telefono: str, gmail: str = ""):
        super().__init__(id_huesped, cedula, nombre, telefono)
        self._id_huesped = id_huesped
        self._gmail = gmail

    @property
    def id_huesped(self) -> int:
        return self._id_huesped

    @property
    def gmail(self) -> str:
        return self._gmail

    @gmail.setter
    def gmail(self, nuevo_gmail: str) -> None:
        self._gmail = nuevo_gmail

    def mostrar_informacion(self) -> None:
        print(
            f"Huesped #{self._id_huesped}: {self.nombre} "
            f"- Cedula: {self.cedula} - Tel: {self.telefono}"
        )
