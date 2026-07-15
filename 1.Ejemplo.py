
notas = []


def registrar_notas ():
    print("==================================")
    print  (" REGISTRO DE NOTAS ")
    print("==================================")
    nombre = str (input("ingrese su nombre completo: "))
    print("Ingrese sus notas:")
    nota_1 = float(input (""))
    nota_2 = float(input ())
    nota_3 = float(input ())
    nota_4 = float(input ())
    nota_5 = float(input ())
    suma =  nota_1 + nota_2 + nota_3 + nota_4 + nota_5 
    total = suma / 5 
    if total < 3:
        print ("no aprobo" , total )
    else:
        print("Aprobo" , total)
    
    nota =  [nombre , total]
    notas.append (nota) 
    
    print("Se registro correctamente al estudiante ")
    
    
    
def mostrar_registrados ():
    print("lista de estudiantes registrados  ")
    if len(notas) == 0:
        print("No hay estudiantes registrados.")
    else:
         for nota in notas:
            print("===================")
            print("nombre:", nota[0])
            print("Total:", nota[1])
            print("=====================")
           

    print()
        
    



opciones = 0

while opciones !=3: 
    print("?======================================")
    print ("SISTEMA REGISTRO DE ESTUDIANTES")
    print("=======================================")
    print ("1. registrar estudiantes")
    print ("2. mostrar estudiantes registrados")
    print ("3. salir")
    print ("======================================")
    opciones = int(input("Que deseas hacer: "))
    print("=======================================")
    if opciones == 1:
        registrar_notas()
    elif opciones == 2:
        mostrar_registrados()
    elif opciones ==3:
        print ("Saliendo del sistema ")
    else:
        print ("valor no valido")
        