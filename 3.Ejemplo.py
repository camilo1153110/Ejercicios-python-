
productos = []
 


def registrar_producto():

    print("\n--- REGISTRO DE PRODUCTOS ---")

    nombre = input("Ingrese el nombre del producto: ")
    precio = float(input("Ingrese el precio del producto: "))
    cantidad = int(input("Ingrese la cantidad disponible: "))

    producto = ( nombre, precio, cantidad)

    productos.append(producto)

    print("Producto registrado correctamente.\n")



def mostrar_productos():

    print("\n--- LISTA DE PRODUCTOS ---")

    if len(productos) == 0:
        print("No hay productos registrados.")
    else:

        for producto in productos:

            print("----------------------------")
            print("Nombre:", producto[0])
            print("Precio: $", producto[1])
            print("Stock:", producto[2])

    print()


def buscar_producto():

    print("\n--- BUSCAR PRODUCTO ---")

    nombre_buscar = input("Ingrese nombre : ")

    encontrado = False

    for producto in productos:

        if (nombre_buscar.lower() == producto[0].lower()):

            print("\nProducto encontrado")
            print("Nombre:", producto[0])
            print("Precio: $", producto[1])
            print("Stock:", producto[2])

            encontrado = True

    if encontrado == False:
        print("Producto no encontrado.")

    print()
    
    
    

def valor_total_inventario():
    print ("\n --- VALOR TOTAL ---")
    if len(productos) == 0:
           print(" no hay productos registrado .")
    else:
        total = sum (p[1] * p[2]  for p in productos)
        promedio = total / len(productos)
        print ("valor total del inventario : $" , round (total , 2))
        print ("valor promedio por producto : $" , round(promedio , 2))
    print()
            

            
            
            

opcion = 0

while opcion != 5:

    print("===================================")
    print(" CONTROL DE INVENTARIO ")
    print("===================================")
    print("1. Registrar producto")
    print("2. Mostrar productos")
    print("3. Buscar producto")
    print ("4. Valor total de productos")
    print("5. Salir")
    print("===================================")

    opcion = int(input("Seleccione una opcion: "))

    if opcion == 1:
        registrar_producto()

    elif opcion == 2:
        mostrar_productos()

    elif opcion == 3:
        buscar_producto()
    elif opcion ==4:
        valor_total_inventario()
    
        
    elif opcion == 5:
        print("Saliendo del sistema...")

    else:
        print("Opcion invalida.") 