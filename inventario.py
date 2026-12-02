inventario = [
    {"nombre": "Arroz", "precio": 3500, "cantidad": 20},
    {"nombre": "Frijoles", "precio": 4000, "cantidad": 15},
    {"nombre": "Aceite", "precio": 8000, "cantidad": 10},
    {"nombre": "Azucar", "precio": 3000, "cantidad": 25},
    {"nombre": "Leche", "precio": 4500, "cantidad": 12},
]

def mostrar_inventario():
    print("\n--- Inventario ---")
    for producto in inventario:
        print(f"Nombre: {producto['nombre']} - Precio: {producto['precio']} - Cantidad: {producto['cantidad']}")

def agregar_producto(nombre, precio, cantidad):
    inventario.append({"nombre": nombre, "precio": precio, "cantidad": cantidad})
    print("Producto agregado con exito.")

def buscar_producto(nombre):
    for producto in inventario:
        if producto["nombre"].lower() == nombre.lower():
            print(f"Encontrado: {producto['nombre']} - Precio: {producto['precio']} - Cantidad: {producto['cantidad']}")
            return
    print("Producto no encontrado.")

def actualizar_producto(nombre):
    for producto in inventario:
        if producto["nombre"].lower() == nombre.lower():
            producto["precio"] = float(input("Nuevo precio: "))
            producto["cantidad"] = int(input("Nueva cantidad: "))
            print("Producto actualizado con exito.")
            return
    print("Producto no encontrado.")

def eliminar_producto(nombre):
    for producto in inventario:
        if producto["nombre"].lower() == nombre.lower():
            inventario.remove(producto)
            print("Producto eliminado con exito.")
            return
    print("Producto no encontrado.")

while True:
    print("\n--- Menu Inventario ---")
    print("1. Agregar producto")
    print("2. Mostrar inventario")
    print("3. Buscar producto")
    print("4. Actualizar producto")
    print("5. Eliminar producto")
    print("6. Salir")
    opcion = input("Elige una opcion: ")

    if opcion == "1":
        nombre = input("Nombre del producto: ")
        precio = float(input("Precio: "))
        cantidad = int(input("Cantidad: "))
        agregar_producto(nombre, precio, cantidad)
    elif opcion == "2":
        mostrar_inventario()
    elif opcion == "3":
        nombre = input("Nombre a buscar: ")
        buscar_producto(nombre)
    elif opcion == "4":
        nombre = input("Nombre a actualizar: ")
        actualizar_producto(nombre)
    elif opcion == "5":
        nombre = input("Nombre a eliminar: ")
        eliminar_producto(nombre)
    elif opcion == "6":
        print("Saliendo del inventario. Hasta luego!")
        break
    else:
        print("Opcion no valida, intenta de nuevo.")
