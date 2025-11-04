while True:
    # Solicitar datos
    entrada_a = input("Introduce el número para la tabla de multiplicar (o escribe 'salir' para terminar): ")
    if entrada_a.lower() == "salir":
        print("Saliendo del programa. ¡Hasta luego!")
        break

    entrada_b = input("Introduce hasta qué múltiplo deseas calcular (o escribe 'salir' para terminar): ")
    if entrada_b.lower() == "salir":
        print("Saliendo del programa. ¡Hasta luego!")
        break

    # Validar
    if not entrada_a.isdigit() or not entrada_b.isdigit():
        print("Error: Por favor, introduce solo números.")
        continue

    # Convertir las entradas
    a = int(entrada_a)
    b = int(entrada_b)

    # Imprimir 
    print(f"\nTabla de multiplicar del {a} (hasta {b} múltiplos):")
    for i in range(1, b + 1):
        resultado = a * i
        print(f"{a} x {i} = {resultado}")