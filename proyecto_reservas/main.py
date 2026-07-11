"""
Punto de entrada del sistema.
Crea (si no existe) la base de datos y lanza la interfaz grafica preliminar.
"""

from database.crear_bd import crear_base_datos
from gui.ventana_principal import main as iniciar_gui


if __name__ == "__main__":
    crear_base_datos()
    iniciar_gui()
