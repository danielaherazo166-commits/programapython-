import unicodedata

def sin_tilde(texto):
    texto = unicodedata.normalize('NFD', texto)
    texto = ''.join(c for c in texto if unicodedata.category(c) != 'Mn')
    return texto.lower()

inventario = [
    {"nombre": "Aceite", "precio": 5000, "cantidad": 10},
    {"nombre": "Azucar", "precio": 3000, "cantidad": 25},
    {"nombre": "Leche", "precio": 4000, "cantidad": 15}
]

while True:
    print("\n--- INVENTARIO ---")
    print("1. Mostrar inventario")
    print("2. Agregar producto")
    print("3. Buscar producto")
    print("4. Actualizar producto")
    print("5. Eliminar producto")
    print("6. Salir")
    opcion = input("Elige una opcion: ")

    if opcion == "1":
        print("\n--- PRODUCTOS ---")
        for p in inventario:
            print(f"{p['nombre']} - Precio: {p['precio']} - Cantidad: {p['cantidad']}")

    elif opcion == "2":
        nombre = input("Nombre: ")
        encontrado = None
        for p in inventario:
            if sin_tilde(p["nombre"]) == sin_tilde(nombre):
                encontrado = p

        precio = float(input("Precio: "))
        cantidad = int(input("Cantidad: "))

        if encontrado:
            encontrado["precio"] = precio
            encontrado["cantidad"] = cantidad
            print(f"Actualizado: {encontrado['nombre']} - Precio: {precio} - Cantidad: {cantidad}")
        else:
            inventario.append({"nombre": nombre, "precio": precio, "cantidad": cantidad})
            print(f"Agregado: {nombre} - Precio: {precio} - Cantidad: {cantidad}")

    elif opcion == "3":
        nombre = input("Nombre a buscar: ")
        encontrado = False
        for p in inventario:
            if sin_tilde(p["nombre"]) == sin_tilde(nombre):
                print(f"Encontrado: {p['nombre']} - Precio: {p['precio']} - Cantidad: {p['cantidad']}")
                encontrado = True
        if not encontrado:
            print("Producto no encontrado")

    elif opcion == "4":
        nombre = input("Nombre a actualizar: ")
        for p in inventario:
            if sin_tilde(p["nombre"]) == sin_tilde(nombre):
                p["precio"] = float(input("Nuevo precio: "))
                p["cantidad"] = int(input("Nueva cantidad: "))
                print(f"Actualizado: {p['nombre']} - Precio: {p['precio']} - Cantidad: {p['cantidad']}")

    elif opcion == "5":
        nombre = input("Nombre a eliminar: ")
        inventario = [p for p in inventario if sin_tilde(p["nombre"]) != sin_tilde(nombre)]
        print("Producto eliminado")

    elif opcion == "6":
        print("Gracias, hasta luego")
        break

    else:
        print("Opcion no valida")
