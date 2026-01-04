# creando una función simple
# def saludar():
#     print("Holas Nicolás, cómo estás?")

# # ejecutando la función simple
# saludar()

# crear una función que tenga parámetros
def saludar(nombre, sexo):
    sexo = sexo.lower()
    if (sexo == "mujer"):
        adjetivo = "reina"
    elif(sexo == "hombre"):
        adjetivo = "maestro"
    else:
        adjetivo = "amor"
    print(f"Hola {nombre}, mi {adjetivo} cómo estás?")
    
saludar("Mica", "no binario") 
saludar("Cami", "MUJer")
saludar("Fede", "hombre")

# crear una función que nos retorne valores
def crear_contraseña_random(num):
    chars = "abcdefghij"
    num_entero = str(num) # convertir a string el primer número
    num = int(num_entero[0])
    c1 = num - 2
    c2 = num
    c3 = num - 5
    contraseña = f"{chars[c1]}{chars[c2]}{chars[c3]}{num * 2}"
    return (contraseña,num) # se puede retornar una tupla

# desempaquetanfo la función
password, primer_numero = crear_contraseña_random(398)

# mostrando los resultados obyenidos y los datos utilizados para obtenerlos
print(f"Tu contraseña nueva es: {password}")
print(f"Tu número utilizado para crearla fué: {primer_numero}")