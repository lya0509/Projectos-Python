#Generar id unico a cada persona
from random import randint
print("***GENERADOR DE ID***")
nombre = input("¿Cúal es tu Nombre?: ")
nombre2 = nombre[0:2].upper()
apellido = input("Cúal es tu Apellido?: ")
apellido2 = apellido[0:2].upper()
ano = input("¿Cúal es tu año de Nacimiento? (YYYY): ")
ano2 = ano[2:4].upper()
#Generamos el n° aleatorio
aleatorio = randint(0,9999)
numero=f"{nombre2}{apellido2}{ano2}{aleatorio}"
print(f"{nombre2}{apellido2}{ano2}{aleatorio}")
print(f"""Hola {nombre} {apellido}
tu ID asignado es:
{numero}""")