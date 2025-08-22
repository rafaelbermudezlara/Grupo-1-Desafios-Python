# Desafío CCNA DevNet 
# Grupo 1: Sofia Ganga, Rodrigo Aviles, David Albarran, Rafael Bermudez
# Desafio 4: 
# En una tienda de artículos de limpieza sanitaria se venden 4 tipos de artículos: 
# - Mascarillas clínicas $1.000 
# - Guantes clínicos $1.000 
# - Delantal clínico $2.000 
# - Amonio Cuaternario $3.000
# Determine el total a pagar por un cliente que puede llevar varios artículos de cada tipo. 
# Considere que si tiene un código de descuento se le realizará un X% al total de la venta. 
# Debe agregar el 19% de IVA al total de la compra. Además, debe llevar un nombre la empresa y el listado de precios por articulo.
 
#Datos
EMPRESA = "Insumos Grupo 1"
PRECIO_MASCARILLA = 1000
PRECIO_GUANTES = 1000
PRECIO_DELANTAL = 2000
PRECIO_AMONIO = 3000
IVA = 0.19


#Función para mostrar $ con puntos
def clp(valor):
    return "$" + f"{int(round(valor)):,}".replace(",", ".")


#Presentación e información al cliente
print("=" * 55)
print(f"{EMPRESA:^55}")
print("=" * 55)
print("Lista de precios:")
print(f" - Mascarillas clínicas : {clp(PRECIO_MASCARILLA)}")
print(f" - Guantes clínicos     : {clp(PRECIO_GUANTES)}")
print(f" - Delantal clínico     : {clp(PRECIO_DELANTAL)}")
print(f" - Amonio Cuaternario   : {clp(PRECIO_AMONIO)}")
print("-" * 55)


#Ingreso de cantidades
cant_mascarillas = int(input("Ingrese cantidad de Mascarillas clínicas: "))
cant_guantes     = int(input("Ingrese cantidad de Guantes clínicos: "))
cant_delantales  = int(input("Ingrese cantidad de Delantal clínico: "))
cant_amonio      = int(input("Ingrese cantidad de Amonio Cuaternario: "))


#Cálculo del subtotal por artículo y subtotal general
sub_mascarillas = cant_mascarillas * PRECIO_MASCARILLA
sub_guantes     = cant_guantes     * PRECIO_GUANTES
sub_delantales  = cant_delantales  * PRECIO_DELANTAL
sub_amonio      = cant_amonio      * PRECIO_AMONIO


subtotal = sub_mascarillas + sub_guantes + sub_delantales + sub_amonio


#Descuento
descuento_porcentaje = 0.0
tiene_codigo = input("¿Tiene código de descuento? (s/n): ").lower()


if tiene_codigo == "s":
    descuento_porcentaje = float(input("Ingrese porcentaje de descuento (%): "))
    # Asegur que no sea negativo ni mayor a 100
    if descuento_porcentaje < 0:
        descuento_porcentaje = 0
    if descuento_porcentaje > 100:
        descuento_porcentaje = 100


descuento = subtotal * (descuento_porcentaje / 100)
subtotal_con_descuento = subtotal - descuento


#IVA y total
monto_iva = subtotal_con_descuento * IVA
total = subtotal_con_descuento + monto_iva


#Boleta
print("\n" + "=" * 55)
print("BOLETA DE COMPRA")
print("=" * 55)
print(f" Mascarillas clínicas  x{cant_mascarillas:<3} = {clp(sub_mascarillas)}")
print(f" Guantes clínicos      x{cant_guantes:<3} = {clp(sub_guantes)}")
print(f" Delantal clínico      x{cant_delantales:<3} = {clp(sub_delantales)}")
print(f" Amonio Cuaternario    x{cant_amonio:<3} = {clp(sub_amonio)}")
print("-" * 55)
print(f" Subtotal                         : {clp(subtotal)}")
print(f" Descuento ({descuento_porcentaje:.0f}%)          : -{clp(descuento)}")
print(f" Subtotal c/ descuento            : {clp(subtotal_con_descuento)}")
print(f" IVA (19%)                        : {clp(monto_iva)}")
print("=" * 55)
print(f"TOTAL A PAGAR                 : {clp(total)}")
print("=" * 55)
print("Gracias por su compra!")
