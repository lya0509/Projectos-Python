print("Regresar una tupla de valores")
def p_mayus(nombre, apellido, edad):
    print("Esta funcion regresa varios valores (tupla)")
    return nombre.upper(), apellido.upper(), edad
nombre,apellido,edad = p_mayus("juan","laya",18)
print(f"persona: {nombre}, apellido: {apellido}, edad: {edad}")