class CuentaBancaria:
    def __init__(self, titular, saldo_inicial):
        self.titular = titular
        self.__saldo = saldo_inicial  # Atributo privado

    def depositar(self, cantidad):
        if cantidad > 0:
            self.__saldo += cantidad
            print(f"Depósito exitoso. Nuevo saldo: {self.__saldo}")
        else:
            print("Cantidad inválida.")

    def retirar(self, cantidad):
        if 0 < cantidad <= self.__saldo:
            self.__saldo -= cantidad
            print(f"Retiro exitoso. Nuevo saldo: {self.__saldo}")
        else:
            print("Fondos insuficientes o cantidad inválida.")

    def obtener_saldo(self):
        return self.__saldo  # Método getter para acceder al saldo privado


# Uso
cuenta = CuentaBancaria("Ana López", 1000)
cuenta.depositar(500)  # Salida: Depósito exitoso. Nuevo saldo: 1500
cuenta.retirar(200)  # Salida: Retiro exitoso. Nuevo saldo: 1300
print(cuenta.obtener_saldo())  # Salida: 1300
# cuenta.__saldo = 0  # Esto no afecta el saldo privado directamente