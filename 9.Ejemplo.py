# =========================================================
# CASO 4 - SISTEMA DE CONTROL ACADEMICO
# =========================================================

estudiantes = []  # cada estudiante: [nombre, [notas], promedio]



def pedir_nota(numero):
    nota = float(input(f"Nota {numero}: "))
    while nota < 0.0 or nota > 5.0:
        print("La nota debe estar entre 0.0 y 5.0.")
        nota = float(input(f"Nota {numero}: "))
    return nota

MAX_NOTAS = 10 
# la f sirve para meter variables a texto strings 
def registrar_estudiante():
    print("\n--- REGISTRAR ESTUDIANTE ---")
    nombre = input("Nombre del estudiante: ")
    cantidad_notas = int(input(f"Cuantas notas desea registrar: maximo {MAX_NOTAS}:"))
    while cantidad_notas > MAX_NOTAS or cantidad_notas <=0:
        print(f"debe ingresar una cantidad  entre 1 y {MAX_NOTAS} notas.")
        
    notas = []
    for i in range(cantidad_notas):
        nota = pedir_nota(i + 1)
        notas.append(nota)

    promedio = sum(notas) / len(notas)

    estudiante = [nombre, notas, promedio]
    estudiantes.append(estudiante)

    print(f"Estudiante registrado. Promedio: {round(promedio, 2)}\n")


def mostrar_estudiantes():
    print("\n--- LISTA DE ESTUDIANTES ---")
    if len(estudiantes) == 0:
        print("No hay estudiantes registrados.")
    else:
        for estudiante in estudiantes:
            estado = "Aprobado" if estudiante[2] >= 3.0 else "Reprobado"
            print("----------------------------")
            print("Nombre:", estudiante[0])
            print("Notas:", estudiante[1])
            print("Promedio:", round(estudiante[2], 2))
            print("Estado:", estado)
    print()


def generar_reporte():
    print("\n--- REPORTE ACADEMICO ---")
    if len(estudiantes) == 0:
        print("No hay estudiantes registrados.\n")
        return

    aprobados = []
    reprobados = []

    for estudiante in estudiantes:
        if estudiante[2] >= 3.0:
            aprobados.append(estudiante[0])
        else:
            reprobados.append(estudiante[0])

    print("Aprobados:", len(aprobados))
    for nombre in aprobados:
        print(" -", nombre)

    print("\nReprobados:", len(reprobados))
    for nombre in reprobados:
        print(" -", nombre)

    print()


def buscar_estudiante():
    print("\n--- BUSCAR ESTUDIANTE ---")
    nombre_buscar = input("Nombre del estudiante: ")

    for estudiante in estudiantes:
        if estudiante[0].lower() == nombre_buscar.lower():
            estado = "Aprobado" if estudiante[2] >= 3.0 else "Reprobado"
            print("Notas:", estudiante[1])
            print("Promedio:", round(estudiante[2], 2))
            print("Estado:", estado)
            return

    print("Estudiante no encontrado.\n")


# =========================================================
# MENU PRINCIPAL
# =========================================================
opcion = 0

while opcion != 5:
    print("===================================")
    print("   CONTROL ACADEMICO")
    print("===================================")
    print("1. Registrar estudiante")
    print("2. Mostrar estudiantes")
    print("3. Buscar estudiante")
    print("4. Generar reporte (aprobados/reprobados)")
    print("5. Salir")
    print("===================================")

    opcion = int(input("Seleccione una opcion: "))

    if opcion == 1:
        registrar_estudiante()
    elif opcion == 2:
        mostrar_estudiantes()
    elif opcion == 3:
        buscar_estudiante()
    elif opcion == 4:
        generar_reporte()
    elif opcion == 5:
        print("Saliendo del sistema...")
    else:
        print("Opcion invalida.")