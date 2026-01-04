import re 

text = "Este es un ejemplo de una página web: https://www.example.com y también podemos visitarla"

# El "?" dice si encontrás el "HTTPS" en minúscula o mayúscula con o sin la "s", no importa
# Tiene que estar la secuencia de caracteres "://" AL MENOS UNA VEZ "+"
# Después tiene que haber un "." 
# Por último tiene que haber por lo menos dos veces letras mayúsculas o minúsculas con "{2,}"
pattern = "https?://[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

# Encotrame todo
result = re.findall(pattern, text)

print(result) 