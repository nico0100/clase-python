with open("archivos\\texto_de_dalto.txt", "a" ,encoding = "UTF-8") as archivo:
    
    for i in range(5):
        archivo.write(f"Línea {i+1} agregada\n")
        