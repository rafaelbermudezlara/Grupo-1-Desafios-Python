# Desafío CCNA DevNet 
# Grupo 1: Sofia Ganga, Rodrigo Aviles, David Albarran, Rafael Bermudez
# Desafio 1: 
# Ingrese por teclado tres números enteros e indique cuál de ellos es el mayor.

def leer_entero(mensaje):
    while True:
        dato = input(mensaje)
        try:
            return int(dato)
        except ValueError:
            print("Error: debe ingresar un número entero. Intente nuevamente.")

# Ingresos validados
num1 = leer_entero("Ingrese el primer número: ")
num2 = leer_entero("Ingrese el segundo número: ")
num3 = leer_entero("Ingrese el tercer número: ")

# Determinar el mayor (puedes usar max para simplificar)
mayor = max(num1, num2, num3)

print(f"El número mayor es: {mayor}")
