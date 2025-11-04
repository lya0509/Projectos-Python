cadena = "Hola Mundo"
vocales = "aeiou"
c = 0
for i in cadena:
    if i in vocales:
        c = c+1
print(f"la cantidad de vocales es: {c}")