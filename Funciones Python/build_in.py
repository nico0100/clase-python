numeros = [4, 7, 1, 42, 15] # funciona con tuplas también

# encontrando el número mayor de una lista
numero_mas_alto = max(numeros)

print(numero_mas_alto)

print("------------------------------------------------")
# encontrando el número menor de una lista
numero_mas_chico = min(numeros)

print(numero_mas_chico)

print("------------------------------------------------")
# redondeando a 6 decimales
numero = round(12.345678,3)

print(numero)

print("------------------------------------------------")
# retorna False -> 0, vacío, false, none

resultado_bool = bool()

print(resultado_bool)

print("------------------------------------------------")
# retorna True, si todos los valores son verdaderos
resultado_all = all([0, "True", [344,23]])

print(resultado_all)

print("------------------------------------------------")
# suma todos los valores de un iterable
suma_total = sum(numeros)

print(suma_total)