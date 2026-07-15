
huespedes = []      
habitaciones = []   
reservas = []        


def registrar_huesped():
    print("\n--- REGISTRAR HUESPED ---")
    nombre = input("Nombre del huesped: ")
    documento = input("Documento: ")

    huesped = [nombre, documento]
    huespedes.append(huesped)
    print("Huesped registrado correctamente.\n")


def registrar_habitacion():
    print("\n--- REGISTRAR HABITACION ---")
    numero = input("Numero de habitacion: ")
    tipo = input("Tipo (sencilla/doble/suite): ")
    precio = float(input("Precio por noche: "))

    habitacion = [numero, tipo, precio, False]  # False = disponible
    habitaciones.append(habitacion)
    print("Habitacion registrada correctamente.\n")


def buscar_huesped(documento):
    for huesped in huespedes:
        if huesped[1] == documento:
            return huesped
    return None


def buscar_habitacion(numero):
    for habitacion in habitaciones:
        if habitacion[0] == numero:
            return habitacion
    return None


def consultar_disponibilidad():
    print("\n--- HABITACIONES DISPONIBLES ---")
    hay_disponibles = False

    for habitacion in habitaciones:
        if habitacion[3] == False:
            hay_disponibles = True
            print(f"Habitacion {habitacion[0]} ({habitacion[1]}) - $ {habitacion[2]} por noche")

    if not hay_disponibles:
        print("No hay habitaciones disponibles.")
    print()


def reservar_habitacion():
    print("\n--- RESERVAR HABITACION ---")
    documento = input("Documento del huesped: ")
    huesped = buscar_huesped(documento)

    if huesped is None:
        print("Huesped no encontrado.\n")
        return

    numero = input("Numero de habitacion: ")
    habitacion = buscar_habitacion(numero)

    if habitacion is None:
        print("Habitacion no encontrada.\n")
        return

    if habitacion[3] == True:
        print("Esa habitacion ya esta ocupada.\n")
        return

    noches = int(input("Cantidad de noches: "))
    costo_total = habitacion[2] * noches

    habitacion[3] = True  # marca la habitacion como ocupada
    reservas.append([documento, numero, noches, costo_total])

    print("\n======= RESERVA CONFIRMADA =======")
    print("Huesped:", huesped[0])
    print("Habitacion:", numero)
    print("Noches:", noches)
    print("Costo total: $", round(costo_total, 2))
    print("===================================\n")


def cancelar_reserva():
    print("\n--- CANCELAR RESERVA ---")
    documento = input("Documento del huesped: ")
    numero = input("Numero de habitacion: ")

    for reserva in reservas:
        if reserva[0] == documento and reserva[1] == numero:
            reservas.remove(reserva)
            habitacion = buscar_habitacion(numero)
            if habitacion is not None:
                habitacion[3] = False  # libera la habitacion
            print("Reserva cancelada correctamente.\n")
            return

    print("No se encontro esa reserva.\n")


def mostrar_reservas():
    print("\n--- RESERVAS ACTIVAS ---")
    if len(reservas) == 0:
        print("No hay reservas activas.")
    else:
        for reserva in reservas:
            huesped = buscar_huesped(reserva[0])
            nombre = huesped[0] if huesped else "Desconocido"
            print(f"{nombre} - Habitacion {reserva[1]} - {reserva[2]} noches - $ {round(reserva[3], 2)}")
    print()


# =========================================================
# MENU PRINCIPAL
# =========================================================
opcion = 0

while opcion != 7:
    print("===================================")
    print("   SISTEMA DE RESERVAS - HOTEL")
    print("===================================")
    print("1. Registrar huesped")
    print("2. Registrar habitacion")
    print("3. Consultar disponibilidad")
    print("4. Reservar habitacion")
    print("5. Cancelar reserva")
    print("6. Mostrar reservas activas")
    print("7. Salir")
    print("===================================")

    opcion = int(input("Seleccione una opcion: "))

    if opcion == 1:
        registrar_huesped()
    elif opcion == 2:
        registrar_habitacion()
    elif opcion == 3:
        consultar_disponibilidad()
    elif opcion == 4:
        reservar_habitacion()
    elif opcion == 5:
        cancelar_reserva()
    elif opcion == 6:
        mostrar_reservas()
    elif opcion == 7:
        print("Saliendo del sistema...")
    else:
        print("Opcion invalida.")