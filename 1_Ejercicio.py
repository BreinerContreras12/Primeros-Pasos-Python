""" Realizar un programa en donde le solicite al usuario un numero
y el programa identifique lo siguiente: 
Si el numero es positivo
Si el numero es negativo
Si el numero es neutro """
 
def num_positivo(num):
 if num > 0:
  print("El numero es positivo")

def num_negativo(num):
 if num < 0:
  print("El numero es negativo")

def num_neutro(num):
 if num == 0:
  print("El numero es neutro")

print("Bienvenido usuario")
num = int(input("Digite un numero por favor:"))
validar_positivo = num_positivo(num)
validar_negativo = num_negativo(num)
validar_neutro = num_neutro(num)
