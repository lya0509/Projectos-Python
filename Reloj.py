# Diccionario que define los segmentos de cada número en formato digital
segmentos = {
    '0': [' _ ', '| |', '|_|'],
    '1': ['   ', '  |', '  |'],
    '2': [' _ ', ' _|', '|_ '],
    '3': [' _ ', ' _|', ' _|'],
    '4': ['   ', '|_|', '  |'],
    '5': [' _ ', '|_ ', ' _|'],
    '6': [' _ ', '|_ ', '|_|'],
    '7': [' _ ', '  |', '  |'],
    '8': [' _ ', '|_|', '|_|'],
    '9': [' _ ', '|_|', ' _|']
}

# Función para imprimir un número en formato digital
def imprimir_digital(numero):
    # Imprime las 3 filas del diseño de cada dígito
    for fila in range(3):  
        linea = ""  # Cada fila comienza vacía
        for digito in numero:  # Recorre cada dígito del número
            if digito in segmentos:  # Asegúrate de que el dígito está definido en 'segmentos'
                linea += segmentos[digito][fila] + " "
        print(linea)  # Imprime la fila completa

# Solicitar número al usuario
while True:
    numero = input("Introduce un número (entre 0 y 99): ")
    
    # Verifica si el input es válido
    if not numero.isdigit():
        print("Error: Por favor, introduce solo números.")
        continue  # Vuelve a pedir el número
    if int(numero) < 0:
        print("Error: El número es menor que 0. Introduce un número válido.")
        continue  # Vuelve a pedir el número
    if int(numero) > 99:
        print("Error: El número es mayor que 99. Introduce un número válido.")
        continue  # Vuelve a pedir el número
    
    # Si el input es válido, rompe el bucle
    break

# Imprimir el número en formato digital
imprimir_digital(numero)

# Fin del programa