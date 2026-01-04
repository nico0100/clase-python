#2 listas, uno con nombres, otra con apellidos

nombres =["Lucas","Matias","Camila","Pedro","Roberto"]
apellidos = ["Dalto","Zing","Dalto","Robetix","tarado"]

#Registrar esta información en un TXT de forma óptima
with open("resolviendo_problemas_resueltos\\nombres_y_apellidos.txt", "w") as arch:
    arch.writelines("Los datos son:\n\n")
    [arch.writelines(f"Nombres: {n}\nApellidos: {a}\n----------\n") for n,a in zip(nombres, apellidos)]
    
#LO MISMO, PERO LO DE ARRIBA ES MEJOR PORQUE ESTÁ EN UNA SOLA LÍNEA Y QUEDA MÁS PRO
# for n,a in zip(nombres, apellidos):
#     [arch.writelines(f"Nombres: {n}\nApellidos: {a}\n----------\n")]