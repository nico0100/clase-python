#arrays
lista = ["Lucas Dalto", "Soy Dalto", True, 1.85]
lista [3] = "maquinola"

#tupla (NO SE PUEDEN MODIFICAR)
tupla = ("Lucas Dalto", "Soy Dalto", True, 1.85)

#esto es valido
#lista[3] = "maquinola" 

#creando un conjunto (set), (NO se accede a elementos por su indice, NO almacena datos duplicados)
conjunto = {"Lucas Dalto", "Soy Dalto", True, 1.85, "Lucas Dalto"}

#print(conjutno[3]) -> no se puede acceder al elemento

#creando un diccionario (dict) (la estructura es key : value)
diccionario = {
    'nombre' : "Lucas Dalto",
    'canal': "Soy Dalto",
    'esta_emocionado' : True,
    'altura' : 1.84
}
print(diccionario["altura"])