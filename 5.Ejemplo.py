registros = []

def registrar_contacto():
    print("Bienvenido, registre su contacto")
    print("===================================")
    nombre = input("Digite su nombre: ")
    cc = int(input("Digite su cedula: "))
    telefono = int(input("Digite su numero telefonico: "))
    registro = [nombre, cc, telefono]
    registros.append(registro)
    print("Registro exitoso.")

def mostrar_contactos():      
    print("\n--- LISTA DE CONTACTOS ---")
    if len(registros) == 0:
        print("No hay contactos registrados.")
    else:
        for registro in registros:
            print("----------------------------")
            print("Nombre:", registro[0])
            print("Cédula:", registro[1])
            print("Teléfono:", registro[2])
    print()

def buscar_contacto():
    print("\n--- BUSCAR CONTACTO ---")
    cedula = int(input("Ingrese cedula: "))
    encontrado = False
    for registro in registros:
        if cedula == registro[1]:  
            print("\nContacto encontrado")
            print("Nombre:", registro[0])
            print("Cédula:", registro[1])
            print("Teléfono:", registro[2])
            encontrado = True
    if not encontrado:
        print("Contacto no encontrado.")
    print()

def eliminar_contacto():
    cc = int(input("Ingrese la cédula del contacto a eliminar: "))
    encontrado = False
    for registro in registros:
        if registro[1] == cc:
            registros.remove(registro)  
            print("Contacto eliminado correctamente.")
            encontrado = True
            break
    if not encontrado:
        print("Contacto no encontrado.")
    print()

opcion = 0

while opcion != 5:
    print("===================================")
    print("        SISTEMA CONTACTOS          ")
    print("===================================")
    print("1. Registrar contacto")
    print("2. Mostrar contactos")
    print("3. Buscar contacto")
    print("4. Eliminar contacto")
    print("5. Salir")
    print("===================================")

    opcion = int(input("Seleccione una opcion: "))

    if opcion == 1:
        registrar_contacto()
    elif opcion == 2:
        mostrar_contactos()
    elif opcion == 3:
        buscar_contacto()
    elif opcion == 4:
        eliminar_contacto()
    elif opcion == 5:
        print("Saliendo del sistema...")
    else:
        print("Opcion invalida.")