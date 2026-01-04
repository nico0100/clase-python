cadena1 = "Hola soy Sando"
cadena2 = "Bienvenido Maquinola"
cadena3 = "69"
cadena4 = "Perro culazo"

# convierte a mayúsculas (UPPER)
mayuscula = cadena1.upper()

# convierte a minúscula (LOWER)
minuscula = cadena1.lower()

#primera letra en mayúscula (CAPITALIZE)
primera_letra_en_mayuscula = cadena1.capitalize() 

#buscamos una cadena en otra cadena, sino encuantra, devuelve -1 (FIND)
busqueda_find = cadena1.find("Sando")

#buscamos una cadena en otra cadena (INDEX)
busqueda_index = cadena1.index("H")

#si en numérico, devuelve true, sino flase (ISNUMERIC)
busqueda_numerica = cadena3.isnumeric()

#si en numérico, devuelve true, sino flase, a-z sin espacios (ISALPHA)
busqueda_alfanumercia = cadena3.isalpha()

#buscamos una cadena en otra cadena, buscamos la cantidad de veces que coincida (COUNT)
busqueda_coincidencia = cadena1.count("a")

#cantidad d caracteres que tiene una cadena (FUNCIÓN) (LEN)
busqueda_len = len(cadena1)

#verificamos si una cadena empiza con otra cadena dada, si es así, devuelve True (STARSWITH)
empiza_con = cadena1.startswith("H")

#verificamos si una cadena empiterminaza con otra cadena dada, si es así, devuelve True (ENDSWITH)
termina_con = cadena1.endswith("o")

#reemplaza un pedazo de la cadena dada, por otra cadena dada (REPLACE)
cadena_nueva = cadena4.replace("Perro", "Gato")
cadena_nueva_2 = cadena_nueva.capitalize() #probar como quedaría fucionando funciones o datos

#separar cadenas con la cadena que le pasemos 
cadena_separada = cadena1.split("a") #lo separa en matrices
#print(type(cadena_separada))    te muestra de que tipo es
#print(cadena_separada[1])   en que posición de la matriz está

print(cadena_separada)