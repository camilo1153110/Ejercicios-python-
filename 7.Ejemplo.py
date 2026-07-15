# =========================================================
# CASO 2 - SISTEMA DE VENTAS PARA UNA TIENDA
# =========================================================

productos = []   # cada producto: [codigo, nombre, precio, cantidad]
ventas_del_dia = []  # cada venta: [nombre_producto, cantidad, total]

total_vendido_dia = 0


def registrar_producto():
    print("\n--- REGISTRAR PRODUCTO ---")
    codigo = input("Codigo del producto: ")
    nombre = input("Nombre del producto: ")
    precio = float(input("Precio unitario: "))
    cantidad = int(input("Cantidad en stock: "))

    producto = [codigo, nombre, precio, cantidad]
    productos.append(producto)
    print("Producto registrado correctamente.\n")


def buscar_producto_por_codigo(codigo):
    for producto in productos:
        if producto[0] == codigo:
            return producto
    return None


def realizar_venta():
    global total_vendido_dia

    print("\n--- REALIZAR VENTA ---")
    codigo = input("Codigo del producto: ")
    producto = buscar_producto_por_codigo(codigo)

    if producto is None:
        print("Producto no encontrado.\n")
        return

    cantidad_pedida = int(input(f"Stock disponible: {producto[3]}. Cantidad a vender: "))

    if cantidad_pedida > producto[3]:
        print("No hay suficiente stock.\n")
        return

    total = producto[2] * cantidad_pedida
    producto[3] -= cantidad_pedida  # actualiza existencias

    ventas_del_dia.append([producto[1], cantidad_pedida, total])
    total_vendido_dia += total

    print("\n======= VENTA REALIZADA =======")
    print("Producto:", producto[1])
    print("Cantidad:", cantidad_pedida)
    print("Total: $", round(total, 2))
    print("================================\n")


def actualizar_existencias():
    print("\n--- ACTUALIZAR EXISTENCIAS ---")
    codigo = input("Codigo del producto: ")
    producto = buscar_producto_por_codigo(codigo)

    if producto is None:
        print("Producto no encontrado.\n")
        return

    nueva_cantidad = int(input("Nueva cantidad en stock: "))
    producto[3] = nueva_cantidad
    print("Stock actualizado correctamente.\n")


def mostrar_productos():
    print("\n--- LISTA DE PRODUCTOS ---")
    if len(productos) == 0:
        print("No hay productos registrados.")
    else:
        for producto in productos:
            print("----------------------------")
            print("Codigo:", producto[0])
            print("Nombre:", producto[1])
            print("Precio: $", producto[2])
            print("Stock:", producto[3])
    print()


def resumen_del_dia():
    print("\n--- RESUMEN DE VENTAS DEL DIA ---")
    if len(ventas_del_dia) == 0:
        print("No se han registrado ventas hoy.")
    else:
        for venta in ventas_del_dia:
            print(f"{venta[0]} x{venta[1]} -> $ {round(venta[2], 2)}")
        print("----------------------------")
        print("TOTAL VENDIDO: $", round(total_vendido_dia, 2))
    print()


# =========================================================
# MENU PRINCIPAL
# =========================================================
opcion = 0

while opcion != 6:
    print("===================================")
    print("   SISTEMA DE VENTAS - TIENDA")
    print("===================================")
    print("1. Registrar producto")
    print("2. Realizar venta")
    print("3. Actualizar existencias")
    print("4. Mostrar productos")
    print("5. Resumen del dia")
    print("6. Salir")
    print("===================================")

    opcion = int(input("Seleccione una opcion: "))

    if opcion == 1:
        registrar_producto()
    elif opcion == 2:
        realizar_venta()
    elif opcion == 3:
        actualizar_existencias()
    elif opcion == 4:
        mostrar_productos()
    elif opcion == 5:
        resumen_del_dia()
    elif opcion == 6:
        print("Saliendo del sistema...")
    else:
        print("Opcion invalida.")
