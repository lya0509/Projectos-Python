print("*Lista de nombre*")
lista = ["Juan", "Luis", "Waza"]
#print(f"lista de nombres: {lista}")

#lista heterogenea
#lista_heterogenea = [True, 5454, "sadasdsa"]
#print(f"lista: {lista_heterogenea}")

#Recorrer los elementos de una lista
#for lista in lista:
    #print(lista, end= " ")

#Lista de numeros
n =[100, 200, 300, 400, 500]
#elegir el n de su preferencia
#print(n[0])
#print(f"para el valor 0 es: {n[0]}")
#print(f"para el valor 3 es: {n[3]}")

#modificar numeros de la lista:
n[0] = 1000
n[4] = 2
#print(n)

#por ahora esta [1000, 200, 400, 2]
#preguntamos si el numero existe en la lista
n_buscando = 2
#if n_buscando in n:
    #print(f"si se encuentra {n_buscando} en la lista")
#else:
 #  print(f"no hat{n_buscando}")

#saber en que posicion de la lista esta:[1000, 200, 400, 2]
indice = n.index(n_buscando)
#print(f"el indice del {n_buscando} es: {indice}")

#redefinir la lista
n =[1, 2, 3, 4, 5]
#recuperar sub lista
#n_recuperados = n[0:3]
#print(n_recuperados)

#buscar con solo e indice final
#n_recuperados = n[ :3]
#print(n_recuperados)

#buscar con solo e indice inicial
#n_recuperados = n[4:]
#print(n_recuperados)

#realizar una copia
n_copia = n [:]
#n[0]=8
#print(f"los numeros de la copia son: {n_copia}")
#print(n)

#metodo de lista :c
#largo_n = len(n)
#print(f"lo largo de la lista es: {largo_n}")

#agregar un nuevo elemento a la lista
n.append(10)
#print(n)

#insertar nuevos elementos, en el indice deseado
n.insert(2, 90)
#print(f"nuevo valor agregado es: {n}")

#eliminar el valor de una lsiata
n.remove(10)
#print(n)

#concatenar lista
n_lista = n + n_copia
#print(f"la lista es {n_lista}")

#Elminiar un elemento por indice
del n[2]
#print(f"numero eliminado de 2 es: {n}")

#Eliminar lsita completa
n[ : ] = [ ]
print(n)

#eliminar por completo
del n
print(n)