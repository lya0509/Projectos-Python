print("***BIENVENIDO AL CAJERO B)***")
n=1000
salir = False
while not salir:
    print("""Menu
    1. consultar saldo
    2. Retirar
    3. Depositar
    4. Salir""")
    op = int(input("Escoja una opcion: "))
    if op == 1:
        print(f"Su saldo es de: {n}$")
    elif op == 2:
         r=float(input("Cuanto desa retirar? "))
         if r > n:
             print("no puedes retirar esa cantidad, andas pelando bola")
         else:
             n -= r
             print(f"su retiro es de {r}$ \nsu saldo actual es de {n}$" )
    elif op == 3:
        d=float(input("Cuanto desea depositar? "))
        n +=d
        print(f"su deposito de {d}$ ha sido realizado \nsu saldo actual es de {n}$")
    elif op == 4:
        print("Saliendo....")
        salir = True
    else:
        print("Opcion invalida, vuelva a escojer :)")