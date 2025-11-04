#menu con while
print("incio del menu :D")
salir = False
while not salir:
    print("""Menu
    1- Crear cuenta
    2- Eliminar cuenta
    3- Salir""")
    op = int(input("Escoja una opcion: "))
    if op == 1:
        print("Creando cuenta")
    elif op == 2:
        print("Eliminando cuenta")
    elif op == 3:
        print("eliminar cuenta")
        salir = True
    else:
        print("Opcion invalida, vuelva a escojer :)")