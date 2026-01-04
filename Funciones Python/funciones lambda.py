numeros = [1,2,3,4,5,6,7,8,9,11,13,15,20]

# creando una función lambda para multiplicar por 2
multiplicar_por_dos = lambda x : x*2

# creando una función común que diga si es par o no
def es_par(num):
    if (num%2 == 1):
        return True
    
# usando filter en una función común
numeros_pares = filter(es_par, numeros)

print(list(numeros_pares)) 

# creando lo mismo, pero con la función lambda
numeros_pares1 = filter(lambda numero: numero%2 == 0, numeros)
print(list(numeros_pares1))