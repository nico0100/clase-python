import re

email = "gokuestarebueno|ddll,laf.com"

# El "-", sirve para hacer separaciones
# El "*", busca 0 o más coincidencias
# El "+", busca 1 o más coincidencias
# El primer "[]" busca todas las letras minúsculas, mayúsculas y números antes del "@"
# El segundo "[]" busca todas las letras minúsculas, mayúsculas y números después del "@"
# El "\." dice que si o si tiene que haber un punto, sino no funciona
# El tercer "[]" busca todas las letras minúsculas y mayúsculas, al menos dos veces con el "{2,}"
# El "{2,}" dice: buscame si o si 2 letras sin límite, pero si o si tiene que haber 2
pattern = "[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

# Con "match", buscamos que coincida
result = re.match(pattern, email)

# Si coincide, es válido, sino NO
if result:
    print("Direción de correo válida")
    
else:
    print("Direción de correo inválida")
    