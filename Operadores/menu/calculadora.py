print("****CALCULADORA EN PHYTON****")
a = b = 0
salida = False
while not salida:
    print("""Menú
    1. Suma
    2. Resta
    3. Multiplicación
    4. División
    5. Salir""")
    op = int(input("Elija una opción: "))
    if 1 <= op <= 4:
        a = float(input("valor a:"))
        b = float(input("valor b:"))
    if op == 1:
        a +=b
        print(f"El resultado de la suma es: {a}\n")
    elif op == 2:
        a -= b
        print(f"El resultado de la resta es: {a}\n")
    elif op ==3:
        a *= b
        print(f"El resultado de la multiplicacion es: {a}\n")
    elif op ==4:
        a /= b
        print(f"El resultado de la resta es: {a}\n")
    elif op == 5:
        print("Saliendo...")
        salida = True
    else:
        print("Opcion no encontrada, elija nuevamente\n")