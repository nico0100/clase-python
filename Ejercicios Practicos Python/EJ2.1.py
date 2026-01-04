# 1 alumno es profesor, 1 alumno es asistente

# A) Pedir la edad de los compañeros que vinieron hoy a la clase y ordenar los datos de menor a mayor

# B) El mayor es el profesos y el menor es el asistente ¿quién es quién?

def obtener_compañeros(cantidad_compañeros):
    compañeros = []  
    
    # ejecutando un for para pedir la info de cada compañero
    for i in range(cantidad_compañeros):
        nombre = input("Ingrese el nombre del compañero: ")
        edad = int(input("Ingrese la edad del compañero:"))
        compañero = (nombre, edad)
        
        # agegando info a la lista
        compañeros.append(compañero)
        
    # ordenandolos de menor a mayor según su edad
    compañeros.sort(key = lambda x:x[1])
    
    # compañeros[x] devuelve una tupla con (nombre, edad) y después accedemos al nombre para definir al asistente y al profesor
    asistente = compañeros[0][0]
    profesor = compañeros[-1][0]
    
    # retornamos una tupla
    return asistente, profesor

# desempaquetamos lo que retorna la función
asistente, profesor = obtener_compañeros(5)

print(f"El asistente es: {asistente}")
print(f"El profesor es: {profesor}")