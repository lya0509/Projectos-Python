print("dick sionario xdxdx")
dic = {"nombre": "Rodrigo",
       "apellido" : "waza",
       "edad" : 8}
print(dic)

#acceder a los elementos
print(f"nombre: {dic["nombre"]}")
print(f"apellido: {dic.get("apellido")}")
print(f"edad: {dic["edad"]}")

#largo del diccionario
print(f"lo largo del diccionario es: {len(dic)}")

#agregar elemento
dic["telefono"] = 1212
print(f"su nuevo diccionario es: {dic}")

#lista de llaves
print(f"n de llaves {dic.keys()}")

#lista de valores
print(f"valores{dic.values()}")

#obtener los elementos
print(f"elementos: {dic.items()}")

#saber si existe la llave
dic_buscar = "nombre"
if dic_buscar in dic:
       print(f"SI esta {dic_buscar} en diccionario")
else:
       print(f"{dic_buscar} no esta manco")

#modificar/modificar
dic["edad"] = 70
print(f"{dic}")

#eliminar
dic.pop("telefono")
print(f"{dic}")
print("\n")
#recorrer llaves
for llave in dic.keys():
       print(llave, end=" ")
print("\n")
#recorrer elemenros
for valor in dic.values():
       print(valor, end=" ")
print("\n")
#recorrer los elementos
for llave, valor in dic.items():
       print(f"llaves: {llave}, valor: {valor}")

#Limpiar
dic.clear()
print(dic)