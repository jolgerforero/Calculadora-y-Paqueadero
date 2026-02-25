from usuario import Usuario
from calculadora import Calculadora
from numero import Numero

usuario1 = Usuario("Jolger Forero", "1093744134")

numero1 = Numero(10)
numero2 = Numero(5)

calculadora1 = Calculadora(usuario1, numero1, numero2, "2025-02-24")

suma = calculadora1.calcular_sumar()
resta = calculadora1.calcular_restar()
multiplicacion = calculadora1.calcular_multiplicar()
division = calculadora1.calcular_dividir()

print(usuario1.mostrar_info())
print(calculadora1.mostrar_info())
print(f"Suma: {suma}")
print(f"Resta: {resta}")
print(f"Multiplicación: {multiplicacion}")
print(f"División: {division}")
print(f"Fecha actual: {calculadora1.get_fecha()}")

calculadora1.set_fecha("2025-02-25")
print(f"Nueva fecha: {calculadora1.get_fecha()}")