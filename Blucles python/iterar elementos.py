animales = ["gato", "perro", "loro", "cocodrilo"]
numeros = [52, 16, 14, 72]

# recorriendo la lista animales
for animal in animales: 
    print(f"ahora la variables animal es igual a: {animal}")

# recorriendo la lista numeros y multiplicando cada valor por 10
for numero in numeros:
    resultado = numero * 10
    print(f"el número es: {resultado}") 
    
# recorriendo 2 loop for
for numero, animal in zip(animales, numeros):
    print(f"recrriendo las lista 1: {animal}")
    print(f"recrriendo las lista 2: {numero}")
    
# recorriendo números 2
for num in range(5, 10): # el primer parámetro está incluido, pero el segundo no
    print(num)

# otra forma de recorrer la lista numeros, pero NO ES ÓPTIMA ### NO FUNCIONA PARA CONJUNTOS ###
for num2 in range(len(numeros)):
    print(numeros[num2])

print("------------------------------------------------------------")

# forma correcta de una lista con su índice
for num3 in enumerate(numeros): # tipo tupla
    print(num3)

print("------------------------------------------------------------")

# forma 2 correctamente
for num4 in enumerate(numeros):
    indice = num4[0]
    valor = num4[1]
    print(f"el índice es igual a: {indice}, y el valor es igual a: {valor}")

print("------------------------------------------------------------")
# ELSE dentro de un FOR
for num5 in numeros:
    print(f"ejecutando el último bucle, valor actual: {num5}")

else:
    print("el loop termino")
    
# todo lo anterior funciona tanto para tuplas, como para conjuntos