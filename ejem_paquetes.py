import math
import statistics
import time
import random
from datetime import date
import os

# calcula la raiz cuadrada del número
def ejemplo_math():
    num = float(input("Ingresar un numero para calcular la raiz cuadrada: "))
    print(f"La raiz cuadrada de {num} es: {math.sqrt(num)}")

# Calcula la media de una lista de números
def ejemplo_statistics():
    numeros = input("Ingresa varios números separados por espacio: ")
    lista = [float(x) for x in numeros.split()]
    media = statistics.mean(lista)
    print(f"La media de {lista} es: {media}")

# Mide el tiempo de espera en segundos
def ejemplo_time():
    segundos = int(input("Cuantos segundos quieres que el programa espere? "))
    print(f"esperandin {segundos}...")
    time.sleep(segundos)
    print(f"ESPERA FINALIZADA ya han pasado {segundos} segundos.")

# Genera un número aleatorio entre el 1 y el numero limete proporcionado por el user
def ejemplo_randow():
    limite = int(input("Ingresar el numero maximo para generar un numeros aleatorios desde 1 hasta ese numero: "))
    num = random.randint(1, limite)
    print(f"Números aleatorios entre el 1 y {limite}: {num}")

# obtiene la fecha actual 
def ejemplo_date():
    year = int(input("Ingresa tu año de nacimiento: "))
    month = int(input("Ingresa el numero de tu mes de nacimiento: "))
    day = int(input("Ingresa tu dia de nacimiento"))
    nacimiento = date(year,month,day)
    hoy = date.today()
    print(f"Naciste el {nacimiento}")
    print(f"La fecha de hoy es {hoy}")

# obtiene la ruta del trabajo actual y puede crear una carpeta dentro de esta ruta
def ejemplo_os():
    ruta = os.getcwd()
    print(f"Ruta actual: {ruta}")
    new = input("Ingresar un nombre de carpeta para crear en esta ruta: ")
    os.mkdir(new)
    print(f"Carpeta creada con el nombre de {new}")


# Menu principal
while True:
    print("     MENÚ DE EJEMPLOS     ")
    print(" 1- Math")
    print(" 2- Randow")
    print(" 3- Statistics ")
    print(" 4- Time ")
    print(" 5- Date ")
    print(" 6- OS ")
    print( "7- Cerrar")

    opcion = input("Elige una opción: ")

    if opcion == "1":
        ejemplo_math()
    elif opcion == "2":
        ejemplo_randow()
    elif opcion == "3":
        ejemplo_statistics()
    elif opcion == "4":
        ejemplo_time()
    elif opcion == "5":
        ejemplo_date()
    elif opcion == "6":
        ejemplo_os()
    elif opcion == "7":
        print("Procede a destruirse el programa")
        break
    else:
        print("Opción invalida, intentado otra vez..")
    