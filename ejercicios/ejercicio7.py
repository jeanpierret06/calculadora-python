print("======Tienda de don Pepe======")
print()

container = 1
total = 0  # Esta variable será nuestro total bruto

# 1. Solicitar precios (Ciclo corregido)
while container <= 5:
    nombre_producto = input(f"producto {container}: ")
    precio_unitario = int(input(f"precio{container}: "))
    total += precio_unitario  # Sumamos solo una vez
    container += 1

# 2. Calcular el 8% de descuento
descuento = int(total * 0.08)

# 3. Calcular el valor final
valor_final = total - descuento

print(f"\nSubtotal: ${total}")
print(f"Descuento (8%): ${descuento}")
print(f"Total a pagar: ${valor_final}")
print()

# 4. Solicitar el monto de dinero pagado
pago = int(input("¿Con cuánto paga el cliente?: "))

# 5. Calcular las vueltas
vueltas = pago - valor_final

print(f"Vueltas del cliente: ${vueltas}")
print("==============================")