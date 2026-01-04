import re 

text = "reemplazando todas las vocales por el asterisco"

new_text = re.sub("[aeiou]", "*", text) #los "[], sirve para esas sola letras que aparecen dentro de él"

print(new_text) 