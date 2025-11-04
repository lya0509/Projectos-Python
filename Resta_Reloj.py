# Matriz A siempre representa el número 8
Matriz_A = {
    '8': [' _ ', '|_|', '|_|']
}

# Matrices que representan los números del 0 al 9
Matriz_B = {
    '0': ['   ', ' _ ', '   '],
    '1': [' _ ', '|_ ', '|_ '],
    '2': ['   ', '|  ', '  |'],
    '3': ['   ', '|  ', '|  '],
    '4': [' _ ', '   ', '|_ '],
    '5': ['   ', '  |', '|  '],
    '6': ['   ', '  |', '   '],
    '7': ['   ', ' _ ', '|_ '],
    '8': ['   ', '   ', '   '],
    '9': ['   ', '   ', '|_ ']
}

# Función para realizar la "resta" de segmentos
def restar_matriz(matriz_a, matriz_b):
    resultado = []
    for fila_a, fila_b in zip(matriz_a, matriz_b):
        fila_resultado = ""
        for char_a, char_b in zip(fila_a, fila_b):
            # Si el segmento en A está presente pero no en B, lo mantenemos
            if char_a != " " and char_b == " ":
                fila_resultado += char_a
            else:
                fila_resultado += " "  # De lo contrario, lo eliminamos
        resultado.append(fila_resultado)
    return resultado

# Función para imprimir matrices de varios dígitos uno al lado del otro
def imprimir_matrices(matrices):
    # Combinar las filas correspondientes de todas las matrices
    for i in range(3):  # Cada matriz tiene 3 filas
        linea = ""
        for matriz in matrices:
            linea += matriz[i] + " "  # Agregar un espacio entre matrices
        print(linea)

# Código principal
while True:
    numero = input("Introduce un número (entre 1 y 99) o escribe 'salir' para terminar: ")
    
    # Opción para salir del programa
    if numero.lower() == "salir":
        print("Saliendo del programa. ¡Hasta luego!")
        break
    
    # Validar entrada
    if not numero.isdigit():
        print("Error: Por favor, introduce solo números.")
        continue
    if int(numero) < 1 or int(numero) > 99:
        print("Error: El número ingresado no está en el rango permitido (1-99).")
        continue
    
    # Lista para almacenar las matrices resultantes de cada dígito
    matrices_resultantes = []
    
    # Procesar cada dígito del número
    for digito in numero:
        matriz_resultado = restar_matriz(Matriz_A['8'], Matriz_B[digito])
        matrices_resultantes.append(matriz_resultado)
    
    # Mostrar el resultado de la resta en formato digital
    print(f"\nResultado de la resta para el número {numero}:")
    imprimir_matrices(matrices_resultantes)