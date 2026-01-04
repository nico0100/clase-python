frutas = ["banana", "manzana", "ciruela", "pera", "naranja", "granada", "durazno"]
cadena = "Hola Dalto"
numeros = [2, 5, 8, 10]

# evitando que se coma una manzana con la sentencia continue
for fruta in frutas:
    if fruta == "manzana":
        continue
    print(f"Me voy a comer una {fruta}")

print("-----------------------------------------------------------")
# evitar que el loop siga ejecutandose en PERA (el ELSE no se ejecuta tampoco)
for fruta in frutas:
    print(f"Me voy a comer una {fruta}")
    if fruta == "pera":
        break
else:
    print("Loop terminado") 

print("-----------------------------------------------------------")
# recorrer una cadena de texto
for letra in cadena:
    print(letra)
    

print("-----------------------------------------------------------")
# for en una sola  línea de código (duplicamos los números)
numeros_duplicados = [x*2 for x in numeros]
print(numeros_duplicados) 