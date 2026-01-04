def sumar_dos():
    
    while True: #Mientras los inputs NO sean enteros...
        
        a = input("Numero 1: ")
        b = input("Numero 2: ")
         
        try: #por más que tire error, vos intentalo
            resultado = int(a) + int(b)

        except ValueError as e: #también hay que ponerlo junto con tl (TRY)
         print("Te pedí un número salame, no te hagas el gracioso")
         print(f"ERROR: {e}")
         
        else:
            break #le dice, che, si el bucle funcionó, entonces terminamos acá 
        
        finally: #Esto se ejecuta siempre
            print("Manejo de excepción finalizado")
         
    return resultado

print(f"El resultado es: {sumar_dos()}") 