"""
Realizar un programa que por medio del numero del mes
indique el nombre del mes que le corresponde al numero
"""
# Zona de construcion de funciones
def Leer_numero ():
    print("Digite un numero del 1 al 12")
    num = int(input())
    return num

def hacer_switch (num):

    match num:
        case 1:
            print("Enero")
        case 2:
            print("Febrero")
        case 3:
            print("Marzo")
        case 4: 
            print("Abril")
        case 5:
            print("Mayo")
        case 6:
            print("Junio")
        case 7:
            print("Julio")
        case 8:
            print("Agosto")
        case 9:
            print("Septiembre")
        case 10:
            print("Octubre")
        case 11:
            print("Noviembre")
        case 12:
            print("Diciembre")                                 
        case _:
            error_match()
      
         
def error_match():
    print("El numero ingresado no correponde a ningun mes o no es valido ")

# Zona de codigo principal (Main)
num = Leer_numero()
hacer_switch(num)