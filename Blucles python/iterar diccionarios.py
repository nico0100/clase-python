diccionario = {
    'nombre' : "Nicolas",
    'apellido' : "Sandoval",
    'subs' : 1000000
}

for datos in diccionario.items():
    key = datos[0]
    value = datos[1]
    print(f"El key es: {key}, y el value es: {value}")

print("--------------------------------------------------")

for datos in diccionario.items():
    key = datos[0]
    value = datos[1]
    print(f"{key}: {value}")

print("--------------------------------------------------")

# iterar solo las claves
for key in diccionario:
    key
    print(key)