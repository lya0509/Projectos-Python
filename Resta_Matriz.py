import numpy as np

# Definir las dos matrices
matriz_a = np.array([[5, 8, 2],
                     [1, 9, 4]])

matriz_b = np.array([[3, 2, 1],
                     [6, 5, 7]])

# Verificar si las dimensiones de las matrices son compatibles para la resta
if matriz_a.shape == matriz_b.shape:
    # Realizar la resta de matrices
    matriz_resta = matriz_a - matriz_b

    # Imprimir el resultado
    print("Matriz A:")
    print(matriz_a)
    print("\nMatriz B:")
    print(matriz_b)
    print("\nResultado de la resta (Matriz A - Matriz B):")
    print(matriz_resta)
else:
    print("Las dimensiones de las matrices no son compatibles para la resta.")
    print(f"Dimensión de Matriz A: {matriz_a.shape}")
    print(f"Dimensión de Matriz B: {matriz_b.shape}")