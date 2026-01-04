# creando una función que nos devuelva los números primos, entre 0 y el argumento que le pasamos

def es_primo(num):
    for i in range(2, num-1): # el numero pasado no pueda dividirse por ningún número entre 2 y ese mismo número -1
        
        # si es divisible por alguno retornamos false y termina el bucle
        if num%i == 0: return False
    
    # si termina el bucle, significa que no fué divisible, entonces es primo
    return True

# función para que retorne una lista con todos los primos
def primos_hasta(num):
    
    # creamos la lista
    primos = []
    for i in range(2, num+1): # arranca desde el 2 y termina en 13 por el +1, sino termina en 11
        
        # verificamos si el valor es primo 
        resultado = es_primo(i)
        
        # en caso de que sea primo, lo agregamos a la lista 
        if resultado == True:
            primos.append(i)
    return primos    

# creamos el resultado llamando a la función y lo agregamos 
resultado = primos_hasta(13)
print(resultado)