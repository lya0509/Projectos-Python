print("sets")
#es un conjunto de datos NO ordenados
#no se pueden repetir los elementos
conjunto ={"carla", 100, True,"jhon", "carla"}

numero_a_buscar = 100
if numero_a_buscar in conjunto:
    print(f'Si existe {numero_a_buscar} en mi set')
else:
    print(f'No existe {numero_a_buscar} en mi set')

largo = len(conjunto)  # length - largo
print(f'La cantidad de elementos en mi set es: {largo}')

# Eliminar un elemento
conjunto.remove(100)
# print(conjunto)

# Agregar nuevos elementos
conjunto.add(600)
print(conjunto)