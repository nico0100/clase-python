# creando una función que muestre la serie fibonacci entre 0 al número dado

def fibonacci(num):
    a,b = 0,1
    serie_fibonacci = []
    
    for i in range(num):
        if b > num: 
            return serie_fibonacci
        else:
            serie_fibonacci.append(b)
            a,b = b,b+a

resultado = fibonacci(20)
print(resultado)

# serie fibonacci por mi
def fibonacci(num):
    a,b = 0,1
    lista_fibonacci = []
    for i in range(num):
        if b > num:
            return lista_fibonacci
        else:
            lista_fibonacci.append(b)
            a, b = b, b+a
    return num
    
resultado1 = fibonacci(34)
print(resultado1)
   