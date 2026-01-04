import re

texto = '''Hola maestro, esta es la cadena 1, cómo estás mi capitán?
Esta es la segunda línea de texto
Y este es la final (línea 3) definitiva mi capitán'''

#buscame el texto "Hola" en el texto, ignorá mayúsculas y minúsculas
resultado1 = re.search("Hola", texto)

#\d --> busca digítos numéricos del 0 - 9
resultado2 = re.findall(r"\d", texto) 

#D --> busca todo, menos dígitos numéricos del 0 - 9
resultado3 = re.findall(r"\D", texto) 

#w --> busca caracteres alfanuméricos [a-z, A-Z, 0-9, _]
resultado4 = re.findall(r"\w", texto) 

#W --> busca TODO, MENOS caracteres alfanuméricos [a-z, A-Z, 0-9, _]
resultado5 = re.findall(r"\W", texto) 

#s --> busca espacios en blancos --> espacios, tabs, saltos de línea
resultado6 = re.findall(r"\s", texto) 

#S --> busca TODO MENOSS espacios en blancos --> espacios, tabs, saltos de línea
resultado7 = re.findall(r"\S", texto) 

#. --> busca TODO, MENOS saltos en línea
resultado8 = re.findall(r".", texto) 

#\n --> busca saltos en línea 
resultado9 = re.findall(r"\n", texto)

#\ --> cancelar caracteres especiales, cancelando la función del punto y buscando puntos
resultado10 = re.findall(r"\.", texto)

#armando una cadena que busque un número, seguido de un punto y un espacio 
resultado11 = re.findall(f'\d\.\s', texto) 

#^ --> busca el comienzo de una línea
#flags.M activ la  multilínea, nuevo inicio de línea que esté (ESTA)
resultado12 = re.findall(f'^Esta', texto, flags = re.M) 

#$ --> busca el final de una línea
resultado13 = re.findall(f'Esta$', texto, flags = re.M) 

#{n} --> busca n cantidad de veces el valor de la izquierda
#buscame 3 números juntos y un espacio
resultado14 = re.findall(r'\d{3}\s', texto) 

#{n,m} -->al menos n, como máximo m
#buscame un número que por lo menos tenga 1 unaincidencia y como máximo 4 coincidencias
resultado15 = re.findall(r'\d{1,4}', texto)

#buscando grupos
resultado16 = re.findall(r"(ab){2,4}", texto)

#con "[ab]" que encuentre "aa", "ab", "ba", "bb"

# | --> busca una cosa o la otra, izquierda o derecha
resultado17 = re.findall(r'\d{2,4}|Hola', texto)

print(resultado12)