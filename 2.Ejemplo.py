saldo_banco = 1000000




def consultar_saldo ():
    global saldo_banco
    print ("el saldo es de:  " , saldo_banco)
    
    

def depositar ():
    global  saldo_banco 
    depositar = float(input("cuanto dinero desea depositar: "))
    saldo_banco = depositar + saldo_banco
    
    
    
    


def retirar_dinero ():
    global saldo_banco 
    retirar = float(input("Cuanto dinero desea retirar : "))
    if retirar > saldo_banco:
        print ("saldo insuficiente" )
    else:
            saldo_banco = saldo_banco - retirar
            print ("retiro exitoso")
            
   

opciones = 0

while opciones !=4: 
    print("?======================================")
    print ("SISTEMA BANCARIO")
    print("=======================================")
    print ("1. consultar saldo")
    print ("2. Depositar dinero")
    print ("3. Retirar dinero ")
    print ("4. salir")
    print ("======================================")
    opciones = int(input("Que deseas hacer: "))
    print("=======================================")
    if opciones == 1:
        consultar_saldo()
    elif opciones == 2:
        depositar()
    elif opciones ==3:
        retirar_dinero()
    elif opciones ==4:
        print ("Saliendo del sistema ")
    else:
        print ("valor no valido")
