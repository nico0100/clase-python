#utilizando el parámetro * como argumento (*args)
def suma(nombre, *numeros):
    return f"{nombre}, la suma de tus números es: {sum(numeros)}"

resultado = suma("Nicolás ",1,2,3,4,5)
print(resultado)

# forma no optima de sumar valores
def suma_total(numeros):
    return sum(*numeros)

resultado1 = suma_total([1,2,3,4,5,5])
print(resultado1)

# la primera forma es la mejor