import random

print("=" * 50)
print("JUEGO DE ADIVINANZA DE NÚMEROS")
print("=" * 50)

# Generar un número aleatorio entre 1 y 10
numero_secreto = random.randint(1, 10)

print("\nPiensa en un número entre 1 y 10...")
print("Tienes una oportunidad para adivinarlo.\n")

# Solicitar al usuario que adivine
numero_usuario = int(input("¿Cuál es tu número? "))

# Verificar si adivinó
print("\n" + "=" * 50)
if numero_usuario == numero_secreto:
    print("¡FELICIDADES! ¡ADIVINASTE EL NÚMERO! 🎉")
    print(f"El número era: {numero_secreto}")
else:
    print("¡Lo siento! ¡No adivinaste el número! ❌")
    print(f"El número correcto era: {numero_secreto}")
    print(f"Ingresaste: {numero_usuario}")
    

print("=" * 50)
