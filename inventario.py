# Problema 3 - Inventario
# Autora: Daniela Herazo

# Inventario inicial con 5 productos
inventario = [
    {"nombre": "Arroz", "precio": 3500, "cantidad": 20},
    {"nombre": "Azucar", "precio": 2800, "cantidad": 15},
    {"nombre": "Aceite", "precio": 12000, "cantidad": 10},
    {"nombre": "Leche", "precio": 4500, "cantidad": 25},
    {"nombre": "Huevos", "precio": 15000, "cantidad": 12},
]

def mostrar_inventario():
    print("\n--- INVENTARIO ---")
    for producto in inventario:
        total = producto["precio"] * producto["cantidad"]
        print(f"{producto['nombre']} - Precio: ${producto['precio']} - Cantidad: {producto['cantidad']} - Total: ${total}")

def agregar_producto():
    nombre = input("Nombre del producto: ")
    precio = float(input("Precio: "))
    cantidad = int(input("Cantidad: "))
    inventario.append({"nombre": nombre, "precio": precio, "cantidad": cantidad})
    print(f"Producto {nombre} agregado con exito.")

def buscar_producto():
    nombre = input("Nombre a buscar: ")
    for producto in inventario:
        if producto["nombre"].lower() == nombre.lower():
            print(f"Encontrado: {producto}")
            return
    print("Producto no encontrado.")

# Programa principal
while True:
    print("\n1. Mostrar inventario")
    print("2. Agregar producto")
    print("3. Buscar producto")
    print("4. Salir")
    opcion = input("Elige una opcion: ")

    if opcion == "1":
        mostrar_inventario()
    elif opcion == "2":
        agregar_producto()
    elif opcion == "3":
        buscar_producto()
    elif opcion == "4":
        print("Gracias por usar el inventario. ¡Hasta luego!")
        break
    else:
        print("Opcion no valida, intenta de nuevo.")