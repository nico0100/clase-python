# promedio de duración en horas
otros_cursos_min = 2.5
otros_cursos_max = 7
otros_cursos_promedio = 4
dalto_curso = 1.5

# duración de crudo
crudo_promedio = 5
crudo_dalto = 3.5


# diferencias de duración de las horas
diferencia_con_min = 100 - dalto_curso / otros_cursos_min * 100
diferencia_con_max = 100 - dalto_curso * 1000 // otros_cursos_max / 10
diferencia_con_promedio = 100 - dalto_curso / otros_cursos_promedio * 100

# diferencias de duración de los crudos
diferencia_otros_cursos_promedio = 100 - otros_cursos_promedio * 1000 // crudo_promedio / 10
diferencia_otros_cursos_dalto = 100 - dalto_curso * 1000 // crudo_dalto / 10



print(f'El curso de Dalto dura {diferencia_con_min}% menos que el más rápido')
print(f'El curso de Dalto dura {diferencia_con_max}% menos que el más lento')
print(f'El curso de Dalto dura {diferencia_con_promedio}% menos que el promedio')
print("------------------------------------")

print(f'Un curso promedio dura {diferencia_otros_cursos_promedio}% de tiempo vacío')
print(f'Este curso eliminó {diferencia_otros_cursos_dalto}% de tiempo vacío')
print('------------------------------------')

# mostrando diferencias si los otos cursos duran 10 horas
print(f"Ver 10 horas de este curso equivaldría a {otros_cursos_promedio * 100 // dalto_curso / 10}% de los otros cursos")
print(f"Ver 10 horas de los demás cursos equivaldría a {dalto_curso * 100 // otros_cursos_promedio / 10}% de este curso")