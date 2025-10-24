""" Crear un programa que solicite la cantidad de numeros
que el usuario va a ingresar y calcular el acumulado de la lista de 
numeros digitados por consola """

def leer_cantidad():
    print("Digite la cantidad de numeros a sumar ")
    cantidad=int(input())
    return cantidad

def hacer_bucle(dato_cantidad):
    suma=0
    for i in range(dato_cantidad):
        print("Digite el numero " + str(i+1)+": ")
        numero = int(input())
        suma=suma+numero
    return suma

def hacer_suma(correr_for):
    print("La sumatoria total es "+ str(correr_for))


tomar_cantidad = leer_cantidad()
correr_for = hacer_bucle(tomar_cantidad)
dar_resultado = hacer_suma(correr_for)

