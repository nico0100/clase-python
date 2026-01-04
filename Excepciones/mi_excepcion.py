class MiExcepcion(Exception):
    def __init__(self, err):
        print(f"Impresionante, cometiste el siguientes error: {err}")
        
#Lanzando mi propia excepción y manejándola
try:
    raise MiExcepcion("jajajajajaja, persona poco culta")

except:
    print("Comó vas a cometer ese error?") 