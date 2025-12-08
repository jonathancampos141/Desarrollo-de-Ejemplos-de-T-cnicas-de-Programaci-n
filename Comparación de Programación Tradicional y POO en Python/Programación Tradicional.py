# Función para ingresar las temperaturas diarias (7 días)
def ingresar_temperaturas():
    """
    Esta función solicita al usuario ingresar las temperaturas diarias para una semana.
    Retorna una lista con las 7 temperaturas.
    """
    temperaturas = []
    for dia in range(1, 8):
        while True:
            try:
                temp = float(input(f"Ingrese la temperatura del día {dia} (en grados Celsius): "))
                temperaturas.append(temp)
                break
            except ValueError:
                print("Por favor, ingrese un número válido.")
    return temperaturas

# Función para calcular el promedio semanal
def calcular_promedio(temperaturas):
    """
    Esta función recibe una lista de temperaturas y calcula el promedio semanal.
    Retorna el promedio como un float.
    """
    if len(temperaturas) != 7:
        raise ValueError("Debe haber exactamente 7 temperaturas.")
    promedio = sum(temperaturas) / len(temperaturas)
    return promedio

# Función principal que coordina el programa
def main():
    """
    Función principal que ejecuta el flujo del programa: ingresa datos y calcula el promedio.
    """
    print("Programa para calcular el promedio semanal del clima (Programación Tradicional)")
    temperaturas = ingresar_temperaturas()
    promedio = calcular_promedio(temperaturas)
    print(f"El promedio semanal de temperaturas es: {promedio:.2f} grados Celsius")

# Ejecutar el programa si se corre este archivo
if __name__ == "__main__":
    main()