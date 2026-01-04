frase = input("Decime una frase y te calculo cuanto tardarías si tuvieras que decirla: ")

palabras_separadas = frase.split(" ")
cantidad_de_palabras = len(palabras_separadas)

print(f"Digiste {cantidad_de_palabras} y tardarias {cantidad_de_palabras / 2} segundos en decirlo")
print(f"Dalto lo diría en {cantidad_de_palabras / 2 * 1.3} segundos en decirlo")

if cantidad_de_palabras > 120:
    print("Para flaco, tampoco te pedí un testamento")

print("------------------------------------------------------------")

# ahora con round

frase1 = input("Decime una frase y te calculo cuanto tardarías si tuvieras que decirlo: ")

palabras_separadas1 = frase1.split(" ")
cantidad_de_palabras1 = len(palabras_separadas1)

print(f"Digiste {cantidad_de_palabras1} y tardarias {round(cantidad_de_palabras1 / 2)} segundos en decirlo")
