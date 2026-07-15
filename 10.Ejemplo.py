# =========================================================
# CASO 5 - SISTEMA DE GESTION DE CITAS MEDICAS
# =========================================================

pacientes = []  # cada paciente: [nombre, documento]
citas = []      # cada cita: [documento_paciente, hora, motivo]

horarios_disponibles = ["08:00", "09:00", "10:00", "11:00", "14:00", "15:00", "16:00"]


def registrar_paciente():
    print("\n--- REGISTRAR PACIENTE ---")
    nombre = input("Nombre del paciente: ")
    documento = input("Documento: ")

    paciente = [nombre, documento]
    pacientes.append(paciente)
    print("Paciente registrado correctamente.\n")


def buscar_paciente(documento):
    for paciente in pacientes:
        if paciente[1] == documento:
            return paciente
    return None


def hora_ocupada(hora):
    for cita in citas:
        if cita[1] == hora:
            return True
    return False


def consultar_horarios_disponibles():
    print("\n--- HORARIOS DISPONIBLES HOY ---")
    hay_disponibles = False

    for hora in horarios_disponibles:
        if not hora_ocupada(hora):
            hay_disponibles = True
            print(hora)

    if not hay_disponibles:
        print("No quedan horarios disponibles.")
    print()


def programar_cita():
    print("\n--- PROGRAMAR CITA ---")
    documento = input("Documento del paciente: ")
    paciente = buscar_paciente(documento)

    if paciente is None:
        print("Paciente no encontrado.\n")
        return

    consultar_horarios_disponibles()
    hora = input("Elija un horario de la lista: ")

    if hora not in horarios_disponibles:
        print("Ese horario no existe.\n")
        return

    if hora_ocupada(hora):
        print("Ese horario ya esta ocupado.\n")
        return

    motivo = input("Motivo de la consulta: ")

    citas.append([documento, hora, motivo])
    print(f"\nCita programada para {paciente[0]} a las {hora}.\n")


def cancelar_cita():
    print("\n--- CANCELAR CITA ---")
    documento = input("Documento del paciente: ")
    hora = input("Hora de la cita: ")

    for cita in citas:
        if cita[0] == documento and cita[1] == hora:
            citas.remove(cita)
            print("Cita cancelada correctamente.\n")
            return

    print("No se encontro esa cita.\n")


def ver_agenda_diaria():
    print("\n--- AGENDA DEL DIA ---")
    if len(citas) == 0:
        print("No hay citas programadas.")
    else:
        citas_ordenadas = sorted(citas, key=lambda c: c[1])  # ordena por hora
        for cita in citas_ordenadas:
            paciente = buscar_paciente(cita[0])
            nombre = paciente[0] if paciente else "Desconocido"
            print(f"{cita[1]} - {nombre} - Motivo: {cita[2]}")
    print()


# =========================================================
# MENU PRINCIPAL
# =========================================================
opcion = 0

while opcion != 6:
    print("===================================")
    print("   CITAS MEDICAS - CONSULTORIO")
    print("===================================")
    print("1. Registrar paciente")
    print("2. Programar cita")
    print("3. Consultar horarios disponibles")
    print("4. Cancelar cita")
    print("5. Ver agenda del dia")
    print("6. Salir")
    print("===================================")

    opcion = int(input("Seleccione una opcion: "))

    if opcion == 1:
        registrar_paciente()
    elif opcion == 2:
        programar_cita()
    elif opcion == 3:
        consultar_horarios_disponibles()
    elif opcion == 4:
        cancelar_cita()
    elif opcion == 5:
        ver_agenda_diaria()
    elif opcion == 6:
        print("Saliendo del sistema...")
    else:
        print("Opcion invalida.")