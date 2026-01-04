# EJERCICIO 1------------------------------
ingreso_mensual = 1000

if ingreso_mensual > 1000:
    print("Estas bien economicamente en Latinoamerica")

if ingreso_mensual > 10000:
    print("Estas bien en cualquie parte del mundo")

else: 
    print("SOS POBRE")

#EJERCICIO 2------------------------------------
ingreso_mensual = 10000

if ingreso_mensual >= 10000:
     print("Estas bien en cualquier parte del mundo")

elif ingreso_mensual > 1000:
     print("Estas bien en Latinoamérica")

elif ingreso_mensual > 500:
     print("Estas bien en Argentina")
    
else: 
    print("SOS POBRE Y FEO")

# EJERCICIO 3--------------------------------------------------
# if y anidados y elif 

ingreso_mensual = 10000
gasto_mensual = 6000

if ingreso_mensual >= 10000:
    if ingreso_mensual - gasto_mensual < 5000:
        print("Estás gastanto mucho mensualmente")
    else:
        print("Estás bien, no estás gastando mucho")