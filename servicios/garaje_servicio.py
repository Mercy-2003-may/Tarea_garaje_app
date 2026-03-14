# servicios/garaje_servicio.py

# ---------------------------------------------------------
# Clase GarajeServicio
# Maneja la lógica del sistema:
# agregar y listar vehículos
# ---------------------------------------------------------

class GarajeServicio:

    def __init__(self):
        # Lista donde se guardarán los vehículos
        self.vehiculos = []

    # Método para agregar un vehículo al garaje
    def agregar_vehiculo(self, vehiculo):
        self.vehiculos.append(vehiculo)

    # Método para obtener todos los vehículos
    def obtener_vehiculos(self):
        return self.vehiculos