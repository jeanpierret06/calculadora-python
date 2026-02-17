
print("=" * 50)
print("SISTEMA DE EVALUACIÓN ACADÉMICA")
print("=" * 50)

# Captura de las 3 notas
estudiante = input("Ingrese el nombre del estudiante: ")
print("\nIngrese las 3 notas de la asignatura:")
nota1 = int(input("Nota 1: "))
nota2 = int(input("Nota 2: "))
nota3 = int(input("Nota 3: "))

# Cálculo de la nota final (promedio)
nota_final = (nota1 + nota2 + nota3) / 3

# Evaluación del estudiante
print("\n" + "=" * 50)
print("RESULTADO")
print("=" * 50)
print(f"Estudiante:          {estudiante}")
print(f"Nota 1:              {nota1}")
print(f"Nota 2:              {nota2}")
print(f"Nota 3:              {nota3}")
print(f"Nota Final (Promedio): {nota_final}")
print("-" * 50)

# Decisión
if nota_final >= 70:
    print("✓ APROBADO")
else:
    print("✗ NO APRUEBA")
    
print("=" * 50)