# Programa para calcular empaque de productos en cajas

print("=== Cálculo de Empaque de Productos ===")
print()

# Solicitar datos
total_productos = int(input("Ingrese el número total de productos: "))
capacidad_caja = int(input("Ingrese la capacidad de cada caja: "))

# Validar datos
if total_productos <= 0 or capacidad_caja <= 0:
    print("\nError: Los valores deben ser mayores a 0")
else:
    # Calcular cajas completas y productos restantes
    cajas_completas = total_productos // capacidad_caja
    productos_restantes = total_productos % capacidad_caja
    
    # Mostrar resultados
    print()
    print("=== Resultado ===")
    print(f"Total de productos: {total_productos}")
    print(f"Capacidad por caja: {capacidad_caja}")
    print(f"Cajas completas: {cajas_completas}")
    print(f"Productos sin empacar: {productos_restantes}")
    
    # Información adicional
    if productos_restantes > 0:
        cajas_totales = cajas_completas + 1
        print(f"Cajas necesarias (incluyendo parcial): {cajas_totales}")
    else:
        print("Todos los productos quedan empacados perfectamente")
