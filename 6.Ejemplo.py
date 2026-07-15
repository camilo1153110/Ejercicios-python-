

libros = []       
estudiantes = []  
prestamos = []     

def registrar_libro():
    print("\n--- REGISTRAR LIBRO ---")
    titulo = input("Titulo del libro: ")
    autor = input("Autor: ")
    cantidad = int(input("Cantidad de ejemplares: "))

    libro = [titulo, autor, cantidad, cantidad] 
    libros.append(libro)
    print("Libro registrado correctamente.\n")


def registrar_estudiante():
    print("\n--- REGISTRAR ESTUDIANTE ---")
    nombre = input("Nombre del estudiante: ")
    codigo = input("Codigo del estudiante: ")

    estudiante = [nombre, codigo]
    estudiantes.append(estudiante)
    print("Estudiante registrado correctamente.\n")


def buscar_libro_por_titulo(titulo):
    for libro in libros:
        if libro[0].lower() == titulo.lower():
            return libro
    return None


def buscar_estudiante_por_codigo(codigo):
    for estudiante in estudiantes:
        if estudiante[1] == codigo:
            return estudiante
    return None


def prestar_libro():
    print("\n--- PRESTAR LIBRO ---")
    codigo = input("Codigo del estudiante: ")
    estudiante = buscar_estudiante_por_codigo(codigo)

    if estudiante is None:
        print("Estudiante no encontrado.\n")
        return

    titulo = input("Titulo del libro: ")
    libro = buscar_libro_por_titulo(titulo)

    if libro is None:
        print("Libro no encontrado.\n")
        return

    if libro[3] <= 0:
        print("No hay ejemplares disponibles.\n")
        return

    libro[3] -= 1  # baja la disponibilidad
    prestamos.append([codigo, libro[0]])
    print(f"Prestamo realizado: {estudiante[0]} se llevo '{libro[0]}'.\n")


def devolver_libro():
    print("\n--- DEVOLVER LIBRO ---")
    codigo = input("Codigo del estudiante: ")
    titulo = input("Titulo del libro: ")

    for prestamo in prestamos:
        if prestamo[0] == codigo and prestamo[1].lower() == titulo.lower():
            prestamos.remove(prestamo)
            libro = buscar_libro_por_titulo(titulo)
            if libro is not None:
                libro[3] += 1
            print("Devolucion registrada correctamente.\n")
            return

    print("No se encontro ese prestamo activo.\n")


def consultar_inventario():
    print("\n--- INVENTARIO DE LIBROS ---")
    if len(libros) == 0:
        print("No hay libros registrados.")
    else:
        for libro in libros:
            print("----------------------------")
            print("Titulo:", libro[0])
            print("Autor:", libro[1])
            print("Total:", libro[2])
            print("Disponibles:", libro[3])
    print()


def consultar_prestamos_activos():
    print("\n--- PRESTAMOS ACTIVOS ---")
    if len(prestamos) == 0:
        print("No hay prestamos activos.")
    else:
        for prestamo in prestamos:
            estudiante = buscar_estudiante_por_codigo(prestamo[0])
            nombre = estudiante[0] if estudiante else "Desconocido"
            print(f"{nombre} tiene prestado: {prestamo[1]}")
    print()


# =========================================================
# MENU PRINCIPAL
# =========================================================
opcion = 0

while opcion != 7:
    print("===================================")
    print("   BIBLIOTECA - MENU PRINCIPAL")
    print("===================================")
    print("1. Registrar libro")
    print("2. Registrar estudiante")
    print("3. Prestar libro")
    print("4. Devolver libro")
    print("5. Consultar inventario")
    print("6. Consultar prestamos activos")
    print("7. Salir")
    print("===================================")

    opcion = int(input("Seleccione una opcion: "))

    if opcion == 1:
        registrar_libro()
    elif opcion == 2:
        registrar_estudiante()
    elif opcion == 3:
        prestar_libro()
    elif opcion == 4:
        devolver_libro()
    elif opcion == 5:
        consultar_inventario()
    elif opcion == 6:
        consultar_prestamos_activos()
    elif opcion == 7:
        print("Saliendo del sistema...")
    else:
        print("Opcion invalida.")