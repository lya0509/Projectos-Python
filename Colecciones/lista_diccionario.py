print("Lista")
nombres = [{"nombre": "Juan", "Apellido" : "Laya", "Edad" : 18},
           {"nombre": "waza", "Apellido" : "denya", "Edad" : 20}
           ]
print(nombres)

#acceder a personas
print(nombres[0])
print(nombres[1])

#acceder a valor llave
print(nombres[1].get("Edad"))

#Recorrer los elementos de la lista
for contador, nombres in enumerate(nombres):
    print(f"n de personas {contador}:{nombres}")