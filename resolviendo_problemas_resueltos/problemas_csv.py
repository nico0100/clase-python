#cambiar el tipo  de dato de una columna
import pandas as pd
df = pd.read_csv("resolviendo_problemas_resueltos\\datos.csv")

#convertir a str los datos de una columna
df["EDAD"] = df["EDAD"].astype(str)

#reemplazando los datos "dalto" por "maetro"
df["APELLIDO"] = df["APELLIDO"].str.replace("dalto","maestro")

# print(df["APELLIDO"])

#eliminando filas con datos vacíos
df = df.dropna()

#eliminando las filas repetidas
df = df.drop_duplicates()

#creando un CSV con el dataframe resultante (LIMPIO)
df.to_csv("resolviendo_problemas_resueltos\\datos_limpio.csv")