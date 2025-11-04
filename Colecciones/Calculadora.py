a = b = 0
def menu():
    print("""Menú
    1. Suma
    2. Resta
    3. Multiplicación
    4. División
    5. Salir""")
    op = int(input("Elija una opción: "))
    return op
def pedir_valores():
    a = float(input("valor a:"))
    b = float(input("valor b:"))
    return  a,b
def ejecutar_operacion(op,salir):
    if 1 <= op <= 4:
        a, b = pedir_valores()
    r=0
    if op == 1:
        a += b
        print(f"El resultado de la suma es: {a}\n")
    elif op == 2:
        a -= b
        print(f"El resultado de la resta es: {a}\n")
    elif op == 3:
        a *= b
        print(f"El resultado de la multiplicacion es: {a}\n")
    elif op == 4:
        a /= b
        print(f"El resultado de la resta es: {a}\n")
    elif op == 5:
        print("Saliendo...")
        salir = True
    else:
        print("Opcion no encontrada, elija nuevamente\n")
    return salir
salir = False
while not salir:
    op = menu()
    salir = ejecutar_operacion(op,salir)