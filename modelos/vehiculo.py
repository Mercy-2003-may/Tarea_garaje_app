# modelos/vehiculo.py

# ---------------------------------------------------------
# Clase Vehiculo
# Representa un vehículo que ingresa al garaje
# ---------------------------------------------------------

class Vehiculo:

    # Constructor de la clase
    def __init__(self, placa, marca, propietario):
        self.placa = placa
        self.marca = marca
        self.propietario = propietario

    # Método que devuelve la información del vehículo
    def obtener_info(self):
        return f"{self.placa} - {self.marca} - {self.propietario}"