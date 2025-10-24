"""Realizar un programa que la variable sea diferente a cero
y este pidiendo por consola un valor e indicar si el numero digitado 
es par o impar"""

def leer_num():
    num=int(input("Digite un numero "))
    return num

def validar_par(tomar_num):
 if tomar_num%2==0:
    print("El numero es par")

def validar_impar(tomar_num):
   if tomar_num%2==1:
      print("El numero es impar")

print("Bienvenido usuario")
tomar_num = leer_num()
operar_par = validar_par(tomar_num)
operar_impar = validar_impar(tomar_num)
