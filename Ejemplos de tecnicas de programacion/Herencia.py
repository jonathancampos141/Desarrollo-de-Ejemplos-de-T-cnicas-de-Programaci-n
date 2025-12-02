class Animal:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def comer(self):
        return f"{self.nombre} está comiendo."

    def dormir(self):
        return f"{self.nombre} está durmiendo."


class Perro(Animal):
    def __init__(self, nombre, edad, raza):
        super().__init__(nombre, edad)  # Llama al constructor de la superclase
        self.raza = raza

    def ladrar(self):
        return f"{self.nombre} (un {self.raza}) está ladrando."


class Gato(Animal):
    def maullar(self):
        return f"{self.nombre} está maullando."


# Uso
perro = Perro("Rex", 3, "Labrador")
gato = Gato("Miau", 2)
print(perro.comer())  # Salida: Rex está comiendo. (heredado)
print(perro.ladrar())  # Salida: Rex (un Labrador) está ladrando.
print(gato.dormir())  # Salida: Miau está durmiendo. (heredado)
print(gato.maullar())  # Salida: Miau está maullando.