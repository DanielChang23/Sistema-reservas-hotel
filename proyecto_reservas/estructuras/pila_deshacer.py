class PilaDeshacer:
    """
    Estructura de datos tipo Pila (LIFO - Last In, First Out).
    Permite deshacer siempre la ultima reserva creada.

    AVANCE INICIAL (Taller 12): la estructura ya funciona de forma
    independiente y probada (ver bloque de prueba al final del archivo),
    pero todavia no esta conectada al flujo completo de la interfaz
    grafica ni a la base de datos.
    """

    def __init__(self):
        self._elementos = []

    def apilar(self, reserva) -> None:
        self._elementos.append(reserva)

    def desapilar(self):
        if self.esta_vacia():
            return None
        return self._elementos.pop()

    def esta_vacia(self) -> bool:
        return len(self._elementos) == 0

    def tamano(self) -> int:
        return len(self._elementos)


if __name__ == "__main__":
    # Prueba simple de la estructura, sin depender de la GUI ni la BD.
    pila = PilaDeshacer()
    pila.apilar("Reserva #1")
    pila.apilar("Reserva #2")
    pila.apilar("Reserva #3")

    print("Tamano de la pila:", pila.tamano())
    print("Se deshace:", pila.desapilar())
    print("Se deshace:", pila.desapilar())
    print("Tamano final:", pila.tamano())
