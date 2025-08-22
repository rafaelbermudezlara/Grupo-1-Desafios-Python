# Desafío CCNA DevNet 
# Grupo 1: Sofia Ganga, Rodrigo Aviles, David Albarran, Rafael Bermudez
# Desafio 5:
# En un delivery se venden 4 tipos de sándwich: 
# Churrasco $1.500 
# Completo $1.000 
# Vegetariano $2.000 
# Barros Luco $3.000 
# Determine el total a pagar por un cliente, al indicar la cantidad de sándwiches que llevaría de cada tipo. 
# Considere que si tiene un código de descuento se le realizará sólo un 10% al total de la venta. 
# Además, debe llevar un nombre la empresa y el listado de precios por artículo. 
# Considerar el 19% del IVA en el total de la compra.

# === Comida Rapida Grupo 1 ===
# Sistema de cálculo de pedidos

# Precios por tipo de sándwich
CHURRASCO = 1500
COMPLETO = 1000
VEGETARIANO = 2000
BARROS_LUCO = 3000
IVA = 0.19
DESCUENTO = 0.10

def mostrar_menu():
    print("=== Comida Rapida Grupo 1 ===")
    print("Listado de precios:")
    print(f"1. Churrasco      ${CHURRASCO}")
    print(f"2. Completo       ${COMPLETO}")
    print(f"3. Vegetariano    ${VEGETARIANO}")
    print(f"4. Barros Luco    ${BARROS_LUCO}")
    print("="*35)

def pedir_cantidad(nombre):
    try:
        cantidad = int(input(f"Ingrese cantidad de {nombre}: "))
        if cantidad < 0:
            print("No puede ingresar valores negativos.")
            return pedir_cantidad(nombre)
        return cantidad
    except ValueError:
        print("Ingrese un número válido.")
        return pedir_cantidad(nombre)

def aplicar_descuento(total, tiene_descuento):
    if tiene_descuento:
        return total * (1 - DESCUENTO)
    return total

def calcular_total():
    mostrar_menu()

    cant_churrasco = pedir_cantidad("Churrasco")
    cant_completo = pedir_cantidad("Completo")
    cant_vegetariano = pedir_cantidad("Vegetariano")
    cant_barros_luco = pedir_cantidad("Barros Luco")

    subtotal = (
        cant_churrasco * CHURRASCO +
        cant_completo * COMPLETO +
        cant_vegetariano * VEGETARIANO +
        cant_barros_luco * BARROS_LUCO
    )

    descuento_input = input("¿Tiene código de descuento? (s/n): ").lower()
    tiene_descuento = descuento_input.lower() in ["s", "si", "sí"]

    total_con_descuento = aplicar_descuento(subtotal, tiene_descuento)
    total_final = round(total_con_descuento * (1 + IVA))

    print("\n=== RESUMEN DEL PEDIDO ===")
    print(f"Subtotal:               ${subtotal}")
    if tiene_descuento:
        print(f"Descuento 10% aplicado:  -{int(subtotal * DESCUENTO)}")
    print(f"IVA (19%):              +{int(total_con_descuento * IVA)}")
    print(f"Total a pagar:          ${total_final}")
    print("==============================")

calcular_total()
