import sqlite3

conexion = sqlite3.connect("reservas.db")
cursor = conexion.cursor()

cursor.execute("""
        CREATE TABLE IF NOT EXISTS Huespedes (
            Id_huespedes INTEGER PRIMARY KEY AUTOINCREMENT,
            Nombre TEXT NOT NULL,
            Apellido TEXT,
            Telefono TEXT,
            Gmail TEXT,
            Cedula TEXT NOT NULL UNIQUE
        )
    """)

cursor.execute("""
        CREATE TABLE IF NOT EXISTS Habitacion (
            Id_habitacion INTEGER PRIMARY KEY AUTOINCREMENT,
            Numero INTEGER NOT NULL,
            Tipo TEXT,
            Precio_noche REAL NOT NULL,
            Disponibilidad INTEGER NOT NULL DEFAULT 1
        )
    """)

cursor.execute("""
        CREATE TABLE IF NOT EXISTS Reservas (
            Id_reserva INTEGER PRIMARY KEY AUTOINCREMENT,
            Fecha_inicio TEXT NOT NULL,
            Fecha_fin TEXT NOT NULL,
            Costo_total REAL,
            Estado TEXT DEFAULT 'Pendiente',
            Id_habitacion INTEGER NOT NULL,
            Id_huespedes INTEGER NOT NULL,
            FOREIGN KEY (Id_habitacion) REFERENCES Habitacion(Id_habitacion),
            FOREIGN KEY (Id_huespedes) REFERENCES Huespedes(Id_huespedes)
        )
    """)

conexion.commit()

cursor.execute("SELECT * FROM Reservas")
resultados = cursor.fetchall()
print("Resultados de la consulta:")
for fila in resultados:
    print(fila)

conexion.close()