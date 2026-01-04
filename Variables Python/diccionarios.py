# creando dicconarios con dict()
diccionario = dict(nombre = "Nicolás", apellido = "Sandoval") # acepta datos vacíos

# las listas no pueden ser claves
diccionario2 = {("Sando", "papucho"): "JAJAJAJAJA"}

# creando diccionarios con fromkeys()
diccionario3 = dict.fromkeys(["nombre", "apellido"])
diccionario4 = dict.fromkeys(["ABCDE"])
diccionario5 = dict.fromkeys(["nombre", "apellido"], "ni puta idea")

print(diccionario5)