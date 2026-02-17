
print("=======supermercado variedades=======")

# Configuración de porcentajes
PREFERENCIAL = 12
VIP = 20

# Captura de datos
monto_compra = int(input("Ingrese el monto total de la compra: $"))
print("Tipo de cliente: (1) Preferencial  (2) VIP con membresía  ")
tipo = input("Seleccione una opción: ")

# Lógica de decisión
if tipo == "1":
    porcentaje = PREFERENCIAL
elif tipo == "2":
    porcentaje = VIP


# Cálculos
valor_descuento = monto_compra * (porcentaje / 100)
monto_final = monto_compra - valor_descuento

print(f"\n{'='*40}")
print(f"{'SUPERMERCADO PYTHON'}")
print(f"{'='*40}")
print(f"Monto original:       ${monto_compra}")
print(f"Descuento ({porcentaje}%):     -${valor_descuento}")
print(f"{'-'*40}")
print(f"TOTAL A PAGAR:        ${monto_final}")
print(f"{'='*40}")
print(f"{'¡Gracias por su preferencia!'}")