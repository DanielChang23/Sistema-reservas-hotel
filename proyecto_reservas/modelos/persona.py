from abc import ABC, abstractmethod


class Persona(ABC):
    """
    Clase abstracta que representa a una persona dentro del sistema.
    Los atributos son privados (prefijo '_') y solo se exponen mediante
    propiedades (@property), aplicando encapsulamiento tal como se
    definio en el diagrama de clases UML (atributos '-', metodos '+').
    """

    def __init__(self, id_persona: int, cedula: str, nombre: str, telefono: str):
        self._id_persona = id_persona
        self._cedula = cedula
        self._nombre = nombre
        self._telefono = telefono

    @property
    def id_persona(self) -> int:
        return self._id_persona

    @property
    def cedula(self) -> str:
        return self._cedula

    @property
    def nombre(self) -> str:
        return self._nombre

    @nombre.setter
    def nombre(self, nuevo_nombre: str) -> None:
        if not nuevo_nombre.strip():
            raise ValueError("El nombre no puede estar vacio")
        self._nombre = nuevo_nombre

    @property
    def telefono(self) -> str:
        return self._telefono

    @telefono.setter
    def telefono(self, nuevo_telefono: str) -> None:
        self._telefono = nuevo_telefono

    @abstractmethod
    def mostrar_informacion(self) -> None:
        """Cada subclase define como se muestra su propia informacion."""
        pass
