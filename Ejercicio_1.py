# Ejercicio 1 — “Caja del Kiosco”

con_descuento = 0
sin_descuento = 0
detalle_productos = ""  # acumulamos el detalle en un string

nombre = input("Ingrese nombre del cliente: ")
while not nombre.isalpha() or nombre.strip() == "":
    print("El nombre ingresado no es válido")
    nombre = input("Ingrese un nombre válido: ")

productos = input("Ingrese la cantidad de productos: ")
while not productos.isdigit() or int(productos) <= 0:
    print("Ingrese cantidad válida")
    productos = input("Ingrese la cantidad de productos: ")
productos = int(productos)

for i in range(productos):
    precio = input(f"Ingrese precio producto {i+1}: ")
    while not precio.isdigit():
        print("Ingrese un precio válido")
        precio = input(f"Ingrese precio producto {i+1}: ")
    precio = int(precio)

    descuento = input("¿Producto con descuento? (s/n): ").lower()
    while descuento not in ["s", "n"]:
        print("Ingrese 's' para sí o 'n' para no.")
        descuento = input("¿Producto con descuento (s/n)? ").lower()

    sin_descuento += precio
    if descuento == "s":
        precio_desc = precio - (precio * 10) / 100
    else:
        precio_desc = precio
    con_descuento += precio_desc

    # Guardamos el detalle en el string (no imprimimos aún)
    detalle_productos += f"Producto {i+1} - Precio: {precio}  Descuento (S/N): {descuento}\n"

# Cálculos finales
ahorro = sin_descuento - con_descuento
promedio = con_descuento / productos

# Ticket final
print("\n--- Resumen de compra ---")
print(f"Cliente: {nombre}")
print(f"Cantidad de productos: {productos}")
print(detalle_productos, end="")  # mostramos todos los productos juntos
print(f"Total sin descuentos: {sin_descuento}")
print(f"Total con descuentos: {con_descuento:.2f}")
print(f"Ahorro total: {ahorro:.2f}")
print(f"Promedio por producto: {promedio:.2f}")