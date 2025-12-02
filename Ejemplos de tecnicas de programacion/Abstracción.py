from abc import ABC, abstractmethod


class Vehiculo(ABC):
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo

    @abstractmethod
    def acelerar(self):
        pass

    @abstractmethod
    def frenar(self):
        pass


class Coche(Vehiculo):
    def acelerar(self):
        return f"El coche {self.marca} {self.modelo} acelera a 100 km/h."

    def frenar(self):
        return f"El coche {self.marca} {self.modelo} frena suavemente."


# Sección de Uso (esto genera la salida)
mi_coche = Coche("Toyota", "Corolla")
print(mi_coche.acelerar())  # Imprime: El coche Toyota Corolla acelera a 100 km/h.
print(mi_coche.frenar())  # Imprime: El coche Toyota Corolla frena suavemente.