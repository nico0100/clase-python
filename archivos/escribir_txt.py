with open("archivos\\texto_de_dalto.txt", "w" ,encoding = "UTF-8") as archivo:
    
    # sobreescribiendo el archivo
    # archivo.write("JAJAJAJA te la re contra teclee")
    
    # agregando 4 lineas en total
    archivo.writelines(["Hola maestro gambito\n", "chupa al perro"])
    archivo.writelines(["\nHola maestro gambito\n", "chupa al perro"])