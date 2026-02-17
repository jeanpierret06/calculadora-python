print("=" * 60)
print("SISTEMA DE VALIDACIÓN DE EQUIPAJE DE MANO - AEROPUERTO")
print("=" * 60)

# Límites establecidos
PESO_MAX = 10  # kg
ALTURA_MAX = 55  # cm
ANCHO_MAX = 40  # cm
PROFUNDIDAD_MAX = 20  # cm

# Solicitar información del equipaje
print("\nIngrese las dimensiones del equipaje:\n")
peso = float(input("Peso del equipaje (kg): "))
altura = float(input("Altura del equipaje (cm): "))
ancho = float(input("Ancho del equipaje (cm): "))
profundidad = float(input("Profundidad del equipaje (cm): "))

# Validar condiciones
print("\n" + "=" * 60)
print("RESULTADO DE LA VALIDACIÓN")
print("=" * 60)

print(f"\nDatos ingresados:")
print(f"  Peso: {peso} kg (Máximo: {PESO_MAX} kg)")
print(f"  Altura: {altura} cm (Máximo: {ALTURA_MAX} cm)")
print(f"  Ancho: {ancho} cm (Máximo: {ANCHO_MAX} cm)")
print(f"  Profundidad: {profundidad} cm (Máximo: {PROFUNDIDAD_MAX} cm)")

# Verificar todas las condiciones
peso_valido = peso <= PESO_MAX
altura_valida = altura <= ALTURA_MAX
ancho_valido = ancho <= ANCHO_MAX
profundidad_valida = profundidad <= PROFUNDIDAD_MAX

# Determinar si el equipaje es autorizado
autorizado = peso_valido and altura_valida and ancho_valido and profundidad_valida #Si todas las condiciones son verdaderas, entonces autorizado será True; si alguna es falsa, autorizado será False.

print("\n" + "-" * 60)

if autorizado:
    print("✓ EQUIPAJE AUTORIZADO")
    print("El equipaje cumple con todas las dimensiones permitidas.")
else:
    print("✗ EQUIPAJE RECHAZADO")
    print("\nDimensiones que NO cumplen:")
    
    if not peso_valido: #if not peso_valido es lo mismo que if peso_valido == False
        print(f"  - Peso: {peso} kg (Excede {PESO_MAX} kg)")
    if not altura_valida:
        print(f"  - Altura: {altura} cm (Excede {ALTURA_MAX} cm)")
    if not ancho_valido:
        print(f"  - Ancho: {ancho} cm (Excede {ANCHO_MAX} cm)")
    if not profundidad_valida:
        print(f"  - Profundidad: {profundidad} cm (Excede {PROFUNDIDAD_MAX} cm)")

print("=" * 60)
