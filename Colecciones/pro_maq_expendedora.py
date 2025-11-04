print("***maquina***")
snack=[
    {"ID" :0,"nombre": "PAPAS", "PRECIO":300},
    {"ID" :1,"nombre": "REFRESCO", "PRECIO":50},
    {"ID" :2,"nombre": "SANDWICH", "PRECIO":120}
    ]
#productos
producto=[]
print('*** Maquina de Snacks ***')
print("Snacks Disponibles")
for snack in snack:
    print(f" \tID: {snack["ID"]}"
          f" --> {snack["nombre"]}"
          f" PRECIO: {snack["PRECIO"]}$")
def maq(snack,producto):
    salir = False
    while not salir:
        print("""Menú
        1. COMPRAR:
        2. TICKET:
        3. Salir:""")
        op = int(input("Escoja una opcion: "))
        if op == 1:
            comprar(snack,producto)
        elif op == 2:
            ticket(producto)
        elif op == 3:
                print("Saliendo....")
                salir = True
        else:
            print("Opcion invalida, vuelva a escojer :)")

def comprar(snack,producto):
    id_s = int(input("Qué snack quieres (ID)? "))
    producto.apped(snack[id_s])
    print(f'Ok. snack agregado: {snack[id_s]}')
def ticket(producto):
    t = f"\n\t*** TICKET DE VENTA ***"
    ticket = f'\t*** Ticket de Venta ***'
    total = 0
    for producto in producto:
        ticket += f"\n\t- {producto['nombre']} - ${producto['precio']}"
        total += producto['precio']
    ticket += f'\n\tTOTAL -> ${total}'
    print(ticket)


# Llamamos o invocamos la funcion maquina snacks
maq(snack, producto)