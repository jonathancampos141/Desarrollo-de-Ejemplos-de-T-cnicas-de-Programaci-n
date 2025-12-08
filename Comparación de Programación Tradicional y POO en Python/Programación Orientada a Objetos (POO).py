class WeatherWeek:
    """
    Clase que representa la información semanal del clima.
    Utiliza encapsulamiento con atributos privados para las temperaturas.
    """

    def __init__(self):
        """
        Inicializa la clase con una lista privada para almacenar temperaturas.
        """
        self._temperaturas = []  # Atributo privado (encapsulamiento)

    def ingresar_temperatura_diaria(self, dia, temperatura):
        """
        Método para ingresar una temperatura diaria.
        Valida que sea un número y la añade a la lista privada.
        """
        if not isinstance(temperatura, (int, float)):
            raise ValueError("La temperatura debe ser un número.")
        if dia < 1 or dia > 7:
            raise ValueError("El día debe estar entre 1 y 7.")
        if len(self._temperaturas) >= 7:
            raise ValueError("Ya se han ingresado 7 temperaturas.")
        self._temperaturas.append(temperatura)

    def calcular_promedio_semanal(self):
        """
        Método para calcular el promedio semanal de las temperaturas.
        Retorna el promedio como float.
        """
        if len(self._temperaturas) != 7:
            raise ValueError("Deben haber exactamente 7 temperaturas para calcular el promedio.")
        promedio = sum(self._temperaturas) / len(self._temperaturas)
        return promedio

    def obtener_temperaturas(self):
        """
        Método getter para acceder a las temperaturas (encapsulamiento).
        Retorna una copia de la lista para evitar modificaciones externas.
        """
        return self._temperaturas.copy()


# Subclase que hereda de WeatherWeek y añade funcionalidad (herencia y polimorfismo)
class ExtendedWeatherWeek(WeatherWeek):
    """
    Subclase que extiende WeatherWeek, añadiendo un método para calcular la temperatura máxima.
    """

    def calcular_temperatura_maxima(self):
        """
        Método adicional para calcular la temperatura máxima de la semana.
        """
        if len(self._temperaturas) != 7:
            raise ValueError("Deben haber exactamente 7 temperaturas.")
        return max(self._temperaturas)


# Función principal para el programa POO
def main():
    """
    Función principal que ejecuta el flujo del programa POO: ingresa datos y calcula el promedio.
    Usa la subclase para demostrar herencia.
    """
    print("Programa para calcular el promedio semanal del clima (POO)")
    semana = ExtendedWeatherWeek()  # Usamos la subclase para herencia

    # Ingresar temperaturas
    for dia in range(1, 8):
        while True:
            try:
                temp = float(input(f"Ingrese la temperatura del día {dia} (en grados Celsius): "))
                semana.ingresar_temperatura_diaria(dia, temp)
                break
            except ValueError as e:
                print(f"Error: {e}")

    # Calcular y mostrar resultados
    promedio = semana.calcular_promedio_semanal()
    maxima = semana.calcular_temperatura_maxima()
    print(f"El promedio semanal de temperaturas es: {promedio:.2f} grados Celsius")
    print(f"La temperatura máxima de la semana es: {maxima:.2f} grados Celsius")


# Ejecutar el programa si se corre este archivo
if __name__ == "__main__":
    main()