# Sistema de Control Vial - Detección de Infracciones por Velocidad

# Límite de velocidad establecido
LIMITE_VELOCIDAD = 50

# Solicitar la velocidad del vehículo
velocidad = float(input("Ingrese la velocidad del vehículo (km/h): "))

# Verificar si excede el límite de velocidad
if velocidad > LIMITE_VELOCIDAD:
    exceso = velocidad - LIMITE_VELOCIDAD
    print(f"¡INFRACCIÓN DETECTADA!")
    print(f"Velocidad registrada: {velocidad} km/h")
    print(f"Límite permitido: {LIMITE_VELOCIDAD} km/h")
    print(f"Exceso de velocidad: {exceso} km/h")