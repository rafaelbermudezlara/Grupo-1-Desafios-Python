# Desafío CCNA DevNet 
# Grupo 1: Sofia Ganga, Rodrigo Aviles, David Albarran, Rafael Bermudez
# Desafio 2: 
# Ingrese por teclado el nombre, edad, género y número de celular de una persona, 
# luego muestre su nombre y edad si es varón, y su nombre y número de celular si es mujer."

def ingresar_persona():
    """Función que pide datos de una persona con validaciones."""

    # Solicitar nombre
    nombre = input("Ingrese su nombre: ")

    # Validar edad numérica
    while True:
        edad = input("Ingrese su edad: ")
        if edad.isdigit():
            edad = int(edad)
            break
        else:
            print("Error: La edad debe ser un número entero.")

    # Validar género
    while True:
        genero = input("Ingrese su género Masculino o Femenino (M/F): ").strip().upper()
        if genero in ["M", "F"]:
            break
        else:
            print("Error: Género no válido. Debe ingresar 'M' o 'F'.")

    # Validar número de celular
    while True:
        celular = input("Ingrese su número de celular: ").strip()
        if celular.isdigit():
            break
        else:
            print("Error: El celular solo debe contener números.")

    # Mostrar resultados según género
    print("\n--- RESULTADO ---")
    if genero == "M":
        print(f"Nombre: {nombre}")
        print(f"Edad: {edad} años")
    elif genero == "F":
        print(f"Nombre: {nombre}")
        print(f"Número de celular: {celular}")

def menu():
    """Función principal con opciones de control."""
    while True:
        print("\n===== MENÚ PRINCIPAL =====")
        print("1. Ingresar nueva persona")
        print("2. Volver a comenzar")
        print("3. Salir")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            ingresar_persona()
        elif opcion == "2":
            print("\n Reiniciando programa...")
            continue
        elif opcion == "3":
            print("\n Saliendo del programa. ¡Hasta luego!")
            break
        else:
            print("Opción inválida. Intente de nuevo.")

# Ejecutar programa
if __name__ == "__main__":
    menu()