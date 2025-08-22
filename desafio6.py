# Desafío CCNA DevNet 
# Grupo 1: Sofia Ganga, Rodrigo Aviles, David Albarran, Rafael Bermudez
# Desafio 6:
# En el contexto del coronavirus, una persona ha decidido fabricar mascarillas lavables para la venta online. 
# Las mascarillas tienen un valor de $500 pero podría variar según la demanda. 
# Si la compra es superior a $15.000 el envío es gratis, en caso contrario: 
# Si es de la misma comuna el envío es de $1.000 
# Si es de una comuna aledaña $2.000 
# En otro caso es de $3.000 
# Determine el total a pagar por una persona que requiere X cantidad de mascarillas. 
# Además, debe llevar un nombre la empresa y el listado de precios por articulo. 
# Considerar el 19% del IVA en el total de la compra.

# === Mascarillas Grupo 1 ===
# Sistema de cálculo de pedidos online

# Precio unitario (puede variar según demanda)
PRECIO_MASCARILLA = 500
ENVIO_GRATIS_DESDE = 15000
IVA = 0.19

# Costos de envío
ENVIO_MISMA_COMUNA = 1000
ENVIO_COMUNA_ALEDANA = 2000
ENVIO_OTRA_COMUNA = 3000

def mostrar_catalogo():
    print("=== Mascarillas Grupo 1 ===")
    print("Mascarillas lavables para venta online")
    print(f"Precio unitario: ${PRECIO_MASCARILLA}")
    print("=" * 35)

def pedir_cantidad():
    try:
        cantidad = int(input("Ingrese la cantidad de mascarillas que desea comprar: "))
        if cantidad <= 0:
            print("Debe ingresar al menos una mascarilla.")
            return pedir_cantidad()
        return cantidad
    except ValueError:
        print("Ingrese un número válido.")
        return pedir_cantidad()

def calcular_envio(subtotal):
    if subtotal > ENVIO_GRATIS_DESDE:
        print("Envío gratis aplicado.")
        return 0
    print("Seleccione tipo de comuna para calcular envío:")
    print("1. Las Condes ($1000)")
    print("2. Comuna aledaña: Vitacura, Lo Barnechea, La Reina, Providencia o Peñalolén ($2000)")
    print("3. Otra comuna ($3000)")
    opcion = input("Ingrese opción (1/2/3): ")
    if opcion == "1":
        return ENVIO_MISMA_COMUNA
    elif opcion == "2":
        return ENVIO_COMUNA_ALEDANA
    elif opcion == "3":
        return ENVIO_OTRA_COMUNA
    else:
        print("Opción inválida.")
        return calcular_envio(subtotal)

def calcular_total():
    mostrar_catalogo()
    cantidad = pedir_cantidad()
    subtotal = cantidad * PRECIO_MASCARILLA
    costo_envio = calcular_envio(subtotal)
    total_con_iva = round((subtotal + costo_envio) * (1 + IVA))

    print("\n=== RESUMEN DE COMPRA ===")
    print(f"Cantidad de mascarillas:     {cantidad}")
    print(f"Subtotal:                    ${subtotal}")
    print(f"Costo de envío:              ${costo_envio}")
    print(f"IVA (19%):                   ${int((subtotal + costo_envio) * IVA)}")
    print(f"Total a pagar:               ${total_con_iva}")
    print("=" * 35)

calcular_total()
