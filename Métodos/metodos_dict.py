diccionario = {
    'nombre' : "Nicolás",
    'apellido' : "Sandoval",
    'edad' : 21
}

diccionario1 = {
    0 : "Brian",
    1 : "Sandoval",
    2 : 16
}
# devuelve las claves, también se puede iterar
claves = diccionario.keys()

# valor de una clave 
claves1 = diccionario1.get(0) # con get no tira una excepción
claves2 = diccionario1[1]

# eliminando un elemento de una clave
diccionario.pop("nombre")

# iterara el diccionario
diccionario_iterable = diccionario.items()

print(diccionario)
# print(claves1)
# print(claves2)