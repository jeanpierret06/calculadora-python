# Sistema de Descuentos - Aniversario del Supermercado

# Solicitar datos del cliente
edad = int(input("Ingrese su edad: "))
monto_compra = int(input("Ingrese el monto de la compra ($): "))

# Determinar descuento según la edad
if edad > 40:
    descuento_porcentaje = 20
    print(f"\n✓ ¡Cliente especial! Cumple con 40+ años")
else:
    descuento_porcentaje = 10
    print(f"\n✓ Cliente con descuento por aniversario")

# Calcular el descuento
valor_descuento = monto_compra * (descuento_porcentaje / 100)

# Calcular el monto final
monto_final = monto_compra - valor_descuento

# Mostrar resultados
print(f"\n{'='*40}")
print(f"Monto de compra: ${monto_compra}")
print(f"Descuento ({descuento_porcentaje}%): ${valor_descuento}")
print(f"{'='*40}")
print(f"MONTO FINAL A PAGAR: ${monto_final}")
print(f"{'='*40}")
