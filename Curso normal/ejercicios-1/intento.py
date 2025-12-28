
maximo=7
medio=4
minimo=2.5
this_course=1.5

dif_por_max=100-((this_course*100)/maximo)
dif_por_med=100-((this_course*100)/medio)
dif_por_min=100-((this_course*100)/minimo)

dif_por_max=round(dif_por_max,2)
dif_por_med=round(dif_por_med,2)
dif_por_min=round(dif_por_min,2)

print(f"El curso de dalto es {dif_por_max}% menos que el mas lento")
print(f"El curso de dalto es {dif_por_med}% menos que el promedio")
print(f"El curso de dalto es {dif_por_min}% menos que el mas rapido")
print("-----------------------------------------------------------")

crudo_medio=5
crudo_this_course=3.5

crudo_por_med=100-((medio*100)/crudo_medio)
crudo_por_course=100-((this_course*100)/crudo_this_course)

crudo_por_med=round(crudo_por_med,2)
crudo_por_course=round(crudo_por_course,2)

print(f"El porcentaje del material inservible es {crudo_por_med}% del promedio")
print(f"El porcentaje del material inservible es {crudo_por_course}% del this course")

curso_10=10