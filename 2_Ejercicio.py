""" Desarrollar un programa que permita seleccionar
por consola una opcion y se muestre una lista de opciones (menú)
"""

def menu():
    print("Digite la letra 'A' para actualizar sistema")
    print("Digite la letra 'E' para eliminar catalogo")
    print("Digite la letra 'C' para crear catalogos")
    print("Digite la letra 'S' para salir del programa")

def leer_letra():
    letra=str(input())
    return letra

def validar_opcion(tomar_letra):
    if tomar_letra == 'S' or tomar_letra == 's':
        return False
    else: 
        return True

print("Bienvenido Usuario")

while True:
 mostrar_menu = menu()
 tomar_letra = leer_letra()
 operacion = validar_opcion(tomar_letra)
 if operacion == True:
    print("sigue en el programa")
 else:
   print("Saliendo del programa")
   break