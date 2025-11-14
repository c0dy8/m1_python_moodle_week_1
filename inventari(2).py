inventory = []

print("==== BIENVENIDO A TU INVENTARIO ====\n")
print(" 1. Para Agregar Producto")
print(" 2. Para Mostrar Inventario")
print(" 3. Para Mostrar estadisticas")
print(" 4. Para salir del menú\n")
print("====================================\n")

while True:
    opc = int(input("Ingrese la opción que desea consultar: "))

    if opc == 1:
        products = input("Ingrese el nombre del producto: ")
        price = float(input("Ingrese precio del producto: "))
        amount = int(input("Ingrese cantidad del producto: "))

        dictionary = {
            "Nombre": products,
            "Precio": price,
            "Cantidad": amount,
        }

        inventory.append(dictionary)

    elif opc == 2:
        print("\n=== INVENTARIO ACTUAL ===")
        for item in inventory:
            print(f"Nombre: {item['Nombre']}, Precio: {item['Precio']}, Cantidad: {item['Cantidad']}")
        print("==========================\n")
    elif opc == 3:
            total = 0
            for item in inventory:
                total += item["Precio"] * item["Cantidad"]
            print(f"\nEl valor total del inventario es ")

    elif opc == 4:
        print("Saliendo del menú...")   
        break