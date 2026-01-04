# creando un conjunto con set()
conjunto = set(["dato 1", "dato 2"])

# metiendo un conjunto dentro de otro conjunto
conjunto1 = frozenset(["dato 1", "dato 2"])
conjunto2 = {conjunto1, "dato 3"}

print(conjunto2)

# teoría de conjuntos
conjunto3 = {1,3,5,7}
conjunto4 = {1,3,5}

# distintos métodos de verificación de conjuntos
resultado = conjunto4.issubset(conjunto3) # ISSUBSET
resultado1 = conjunto4 <= conjunto3

resultado2 = conjunto3.issuperset(conjunto4) # ISSUPERSET
resultado3 = conjunto3 >= conjunto4

# verificando si hay algún número en común
resultado4 = conjunto4.isdisjoint(conjunto3)

print(resultado3)