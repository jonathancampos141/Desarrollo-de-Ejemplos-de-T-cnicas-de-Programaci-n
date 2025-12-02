class Figura:
    def area(self):
        pass  # Método base, a ser sobrescrito


class Circulo(Figura):
    def __init__(self, radio):
        self.radio = radio

    def area(self):
        return 3.1416 * self.radio ** 2


class Rectangulo(Figura):
    def __init__(self, ancho, alto):
        self.ancho = ancho
        self.alto = alto

    def area(self):
        return self.ancho * self.alto


# Función que usa polimorfismo
def calcular_area(figura):
    return figura.area()


# Uso
circulo = Circulo(5)
rectangulo = Rectangulo(4, 6)
print(calcular_area(circulo))  # Salida: 78.54
print(calcular_area(rectangulo))  # Salida: 24