archivo = open("archivos\\texto_de_dalto.txt", encoding = "UTF-8")

# leer archivo completo
# archivo = archivo.read()

# leer línea por línea
# lineas = archivo.readlines()

# leer una sola línea
linea = archivo.readline()

# cerrar el archivo
archivo.close()
print(linea) 