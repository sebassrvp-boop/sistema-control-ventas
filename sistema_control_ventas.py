productos = []
precios = []
cantidades = []
subtotales = []

print("SISTEMA DE CONTROL DE VENTAS")

while True:
    producto = input("Ingrese el nombre del producto: ")
    precio = float(input("Ingrese el precio unitario: "))
    cantidad = int(input("Ingrese la cantidad vendida: "))

    subtotal = precio * cantidad

    productos.append(producto)
    precios.append(precio)
    cantidades.append(cantidad)
    subtotales.append(subtotal)

    continuar = input("¿Desea registrar otra venta? (si/no): ")

    if continuar.lower() == "no":
        break

total_ventas = 0

for subtotal in subtotales:
    total_ventas = total_ventas + subtotal

cantidad_ventas = len(productos)
ticket_promedio = total_ventas / cantidad_ventas

mayor_cantidad = cantidades[0]
producto_mas_vendido = productos[0]

for i in range(len(productos)):
    if cantidades[i] > mayor_cantidad:
        mayor_cantidad = cantidades[i]
        producto_mas_vendido = productos[i]

print("\nRESUMEN DE VENTAS")
print("----------------------")

for i in range(len(productos)):
    print("Producto:", productos[i])
    print("Precio unitario:", precios[i])
    print("Cantidad:", cantidades[i])
    print("Subtotal:", subtotales[i])
    print("----------------------")

print("Total vendido:", total_ventas)
print("Cantidad de ventas registradas:", cantidad_ventas)
print("Ticket promedio:", ticket_promedio)
print("Producto más vendido:", producto_mas_vendido)