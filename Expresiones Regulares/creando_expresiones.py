import re 

# detectando un número CABA y ocultándolo
text = "Hola Pedro, mi número es: +54 11 4321-4321 +54 11 4321-4321"

# El "\s" dice encontrame otro espacio
pattern = r'\+\d{2}\s\d{2}\s\d{4}-\d{4}'

replace = re.sub(pattern, "(Número Oculto)", text)

print(replace)