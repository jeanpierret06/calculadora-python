# Programa para calcular el promedio académico de un estudiante

# Solicitar las tres calificaciones
print("=== Cálculo de Promedio Académico ===")
print()

estudiante = input("Ingrese el nombre del estudiante: ")
calificacion1 = float(input("Ingrese la primera calificación: "))
calificacion2 = float(input("Ingrese la segunda calificación: "))
calificacion3 = float(input("Ingrese la tercera calificación: "))
calificacion4 = float(input("Ingrese la cuarta calificación: "))
calificacion5 = float(input("Ingrese la quinta calificación: "))    

# Calcular el promedio
promedio = (calificacion1 + calificacion2 + calificacion3 + calificacion4 + calificacion5) / 5

# Mostrar el resultado
print()
print("=== Resultado ===")
print(f"Estudiante: {estudiante}")
print(f"Calificación 1: {calificacion1}")
print(f"Calificación 2: {calificacion2}")
print(f"Calificación 3: {calificacion3}")
print(f"Calificación 4: {calificacion4}")
print(f"Calificación 5: {calificacion5}")
print(f"Promedio final: {promedio:.0f} del estudiante {estudiante}")

# Mostrar estado académico
if promedio >= 70:
    print("Estado: APROBADO ✓")
else:
    print("Estado: DESAPROBADO ✗")
