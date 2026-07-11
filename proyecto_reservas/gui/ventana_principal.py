"""
Interfaz grafica preliminar (avance inicial - Taller 12).

Permite registrar huespedes y los guarda directamente en la base de
datos reservas.db (tabla Huespedes) usando sqlite3.
"""

import tkinter as tk
from tkinter import messagebox
import sqlite3
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from modelos.huesped import Huesped


class VentanaPrincipal:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Sistema de Reservas - Avance 25% (Taller 12)")
        self.root.geometry("420x380")
        self._huespedes_registrados = []

        self._db_path = os.path.join(
            os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
            "database",
            "reservas.db",
        )
        self._conexion = sqlite3.connect(self._db_path)

        self.root.protocol("WM_DELETE_WINDOW", self._al_cerrar)

        self._construir_formulario()
        self._cargar_huespedes_existentes()

    def _construir_formulario(self) -> None:
        tk.Label(
            self.root, text="Registro de Huesped", font=("Arial", 14, "bold")
        ).pack(pady=10)

        tk.Label(self.root, text="Cedula:").pack()
        self.entry_cedula = tk.Entry(self.root, width=35)
        self.entry_cedula.pack()

        tk.Label(self.root, text="Nombre:").pack()
        self.entry_nombre = tk.Entry(self.root, width=35)
        self.entry_nombre.pack()

        tk.Label(self.root, text="Telefono:").pack()
        self.entry_telefono = tk.Entry(self.root, width=35)
        self.entry_telefono.pack()

        tk.Button(
            self.root, text="Registrar Huesped", command=self._registrar_huesped
        ).pack(pady=15)

        tk.Label(self.root, text="Huespedes registrados:").pack()
        self.lista_huespedes = tk.Listbox(self.root, width=50, height=8)
        self.lista_huespedes.pack(pady=5)

    def _registrar_huesped(self) -> None:
        cedula = self.entry_cedula.get().strip()
        nombre = self.entry_nombre.get().strip()
        telefono = self.entry_telefono.get().strip()

        if not cedula or not nombre:
            messagebox.showwarning(
                "Datos incompletos", "Cedula y nombre son obligatorios"
            )
            return

        try:
            cursor = self._conexion.cursor()
            cursor.execute(
                "INSERT INTO Huespedes (Nombre, Telefono, Cedula) VALUES (?, ?, ?)",
                (nombre, telefono, cedula),
            )
            self._conexion.commit()
            nuevo_id = cursor.lastrowid
        except sqlite3.IntegrityError:
            messagebox.showerror(
                "Cedula duplicada",
                f"Ya existe un huesped registrado con la cedula {cedula}.",
            )
            return
        except sqlite3.Error as error:
            messagebox.showerror("Error de base de datos", str(error))
            return

        huesped = Huesped(nuevo_id, cedula, nombre, telefono)
        self._huespedes_registrados.append(huesped)

        self.lista_huespedes.insert(
            tk.END, f"#{huesped.id_huesped} - {huesped.nombre} ({huesped.cedula})"
        )

        self.entry_cedula.delete(0, tk.END)
        self.entry_nombre.delete(0, tk.END)
        self.entry_telefono.delete(0, tk.END)

    def _cargar_huespedes_existentes(self) -> None:
        """Al abrir la ventana, muestra los huespedes que ya estaban
        guardados en reservas.db de sesiones anteriores."""
        cursor = self._conexion.cursor()
        cursor.execute(
            "SELECT Id_huespedes, Nombre, Telefono, Cedula FROM Huespedes"
        )
        for id_huesped, nombre, telefono, cedula in cursor.fetchall():
            huesped = Huesped(id_huesped, cedula, nombre, telefono or "")
            self._huespedes_registrados.append(huesped)
            self.lista_huespedes.insert(
                tk.END, f"#{huesped.id_huesped} - {huesped.nombre} ({huesped.cedula})"
            )

    def _al_cerrar(self) -> None:
        """Cierra la conexion a la base de datos antes de salir, para
        evitar el error 'database is locked' en la siguiente ejecucion."""
        self._conexion.close()
        self.root.destroy()


def main() -> None:
    root = tk.Tk()
    VentanaPrincipal(root)
    root.mainloop()


if __name__ == "__main__":
    main()
