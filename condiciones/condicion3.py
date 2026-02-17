# Sistema de Control de Acceso - Evento Nocturno

from datetime import datetime

# Edad mínima requerida
EDAD_MINIMA = 18

# Obtener el año actual
ano_actual = datetime.now().year

# Solicitar el año de nacimiento
ano_nacimiento = int(input("Ingrese su año de nacimiento: "))

# Calcular la edad
edad = ano_actual - ano_nacimiento

# Validar acceso según la edad
if edad >= EDAD_MINIMA:
    print(f"✓ ¡ACCESO PERMITIDO!")
    print(f"¡Bienvenido al evento nocturno!")
else:
    print(f"✗ ACCESO DENEGADO")
    print(f"Debes ser mayor de 18 años")
