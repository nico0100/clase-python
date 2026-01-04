# creando una función de 3 parámetros
def frase(nombre, apellido, adjetivo):
    return f"Hola {nombre} {apellido}, sos muy {adjetivo}"

resultado_frase = frase("Nicolás", "Sandoval", "lindo")
print(resultado_frase)

# utilizando keywords arguments
def frase1(nombre, apellido, adjetivo):
    return f"Hola {nombre} {apellido}, sos muy {adjetivo}"

resultado_frase1 = frase1(adjetivo = "capo", nombre = "Brian", apellido = "Sandoval")
print(resultado_frase1)

# creando la misma función con un parámetro opcional y un valor por defecto
def frase2(nombre, apellido, adjetivo = "Re dondo"):
    return f"Hola {nombre} {apellido}, sos {adjetivo}"

resultado_frase2 = frase2("Dylan", "Portugal", adjetivo = "re tierno") # el adjetivo = puede ir como no ir, no hace falta
print(resultado_frase2) 