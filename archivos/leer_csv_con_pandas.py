import pandas as pd

# usando la función read_csv para leer el archivo CSV
df = pd.read_csv("archivos\\datos.csv") #, names = [] (para llamarlos de otra forma)
df2 = pd.read_csv("archivos\\datos.csv") 

#obteniendo los datos de la columna NOMBRE
nombres = df["NOMBRE"]


# cadena = "0123456789"
# print(cadena[:])

# ordenando el dataframe por edad
df_orden_ascendente = df.sort_values("EDAD")

# ordenandolo de forma descendente
df_orden_descendente = df.sort_values("EDAD", ascending=False) #ascending=False es para que lo lea al revés

#concatenando los 2 dataframes
df_concatenando = pd.concat([df, df2])

#accediendo a las primeras 3 filas con head()
primer_fila = df.head(3)

#accediendo a las últimas 3 filas con tail()
ultimas_filas = df.tail(3)

#accediendo a la cantidad de filas y columnas con shape
filas_totales, columnas_totales = df.shape

#obteniendo data estadística del dataframe:
df_info = df.describe()

#accediendo a un elemento específico del df con loc
elemento_especifico_loc = df.loc[2,"EDAD"]

#accediendo a un elemento específico del df con iloc
elemento_especifico_loc = df.iloc[2,2]

#accediendo a todas las filas de una sola columna (CON LOC)
apellidos_loc = df.loc[:,"APELLIDO"]

#accediendo a todas las filas de una sola columna (CON ILOC)
apellidos_iloc = df.iloc[:,1]

#accediendo a la fila 3 (CON LOC)
fila_3_loc = df.loc[2,]

#accediendo a la fila 3 (CON ILOC)
fila_3_iloc = df.iloc[2,]

#accediendo a filas con edad mayor a 30
mayor_que_30 = df.loc[df["EDAD"]<30,:]


print(mayor_que_30)