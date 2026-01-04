# creando una lista con list()
lista = list ([5, 16, 34])

# devuelve la cantidad de elementos de la lista
contar_lista = len(lista)

# agregando un elemento a la lista con APPEND
lista.append(19)

# agregando un elemento a la lista con INSERT
lista.insert(2, 111) # a "gato" lo pone en el caracter número 2

# agregando varios elementos a la lista con EXTEND
lista.extend(["elefante", 4, 2])

# eliminando un elemento a la lista (por su índice) con POP
lista.pop(1) # -1 para elimiar el último, -2 para eliminar el penúltimo y así sucesivamente

# eliminando un elemento a la lista (por su valor) con REMOVE
lista.remove("elefante") 

# ordena una lista de forma ascendente a descendente, solo sirve con una lista con números
lista.sort() # también agarra True y False, False va antes
lista.sort(reverse = True) # invierte valores en la lista

# invirtiendo los elemento de una lista
lista.reverse()

# verificando si un elemento está en la lista
elemento_encontrado = lista.index(19)

# eliminando todos los elementos de la lista
lista.clear()

print(lista)

# print(dir(set(["perro", "gato", "paloma"])))