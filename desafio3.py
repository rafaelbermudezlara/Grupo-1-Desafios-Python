# Desafío CCNA DevNet 
# Grupo 1: Sofia Ganga, Rodrigo Aviles, David Albarran, Rafael Bermudez
# Desafio 3: 
# Ingrese por teclado un número positivo y muestre su tabla de multiplicar 
# (considere que la tabla sea de 1 a 10).



# Pedir al usuario un número positivo
numero = int(input("Ingrese un número positivo: "))


if numero > 0:
    print("\n" + "=" * 40)
    print(f"Tabla de multiplicar del {numero}")
    print("=" * 40)


    for i in range(1, 11):
        resultado = numero * i
        print(f"{numero:2} x {i:2} = {resultado:3}")


    print("Fin.\n")
else:
    print("Debe ingresar un número positivo.")