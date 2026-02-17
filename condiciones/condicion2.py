# Sistema de Control de Acceso - Parque Temático

# Estatura mínima requerida
ESTATURA_MINIMA =140

# Solicitar la estatura del visitante
estatura = int(input("Ingrese su estatura (cm): "))

# Validar acceso según la estatura
if estatura >= ESTATURA_MINIMA:
    print(f"✓ ¡ACCESO PERMITIDO!")
    print(f"Su estatura: {estatura} cm")
    print(f"Requisito mínimo: {ESTATURA_MINIMA} cm")
    print("¡Bienvenido a las atracciones del parque!")
else:
    diferencia = ESTATURA_MINIMA - estatura
    print(f"✗ ACCESO DENEGADO")
    print(f"Su estatura: {estatura} cm")
    print(f"Requisito mínimo: {ESTATURA_MINIMA} cm")
    print(f"Le faltan {diferencia} cm para ingresar")
