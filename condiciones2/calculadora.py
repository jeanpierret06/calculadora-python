print('=' * 50)
print('calculadora')
print('=' * 50)

print("que operacion desea realizar:")

def sumar(a, b):
    return a + b


def restar(a, b):
    return a - b


def multiplicar(a, b):
    return a * b


def potenciar(a, b):
    return a ** b


def dividir(a, b):
    if b == 0:
        raise ZeroDivisionError("No se puede dividir por cero")
    return a / b


def division_entera(a, b):
    if b == 0:
        raise ZeroDivisionError("No se puede dividir por cero")
    return int(a) // int(b)


def modulo(a, b):
    if b == 0:
        raise ZeroDivisionError("No se puede dividir por cero")
    return a % b


def _leer_numero(texto):
    while True:
        valor = input(texto).strip()
        try:
            if "." in valor:
                return float(valor)
            return int(valor)
        except ValueError:
            print("Entrada inválida. Introduzca un número (o 'q' para salir).")
            if valor.lower() in ("q", "salir", "exit"):
                raise KeyboardInterrupt


def main():
    menu = (
        "\nCalculadora - elija una operación:\n"
        "1) Suma\n"
        "2) Resta\n"
        "3) Multiplicación\n"
        "4) Potenciación\n"
        "5) División\n"
        "6) División entera\n"
        "7) Módulo\n"
        "8) Salir\n"
    )

    ops = {
        "1": (sumar, "Suma"),
        "2": (restar, "Resta"),
        "3": (multiplicar, "Multiplicación"),
        "4": (potenciar, "Potenciación"),
        "5": (dividir, "División"),
        "6": (division_entera, "División entera"),
        "7": (modulo, "Módulo"),
    }

    try:
        while True:
            print(menu)
            elec = input("Seleccione (1-8): ").strip()
            if elec in ("8", "q", "salir", "exit"):
                print("Saliendo.")
                break
            if elec not in ops:
                print("Opción inválida.")
                continue

            func, nombre = ops[elec]
            try:
                a = _leer_numero("Introduzca el primer número: ")
                b = _leer_numero("Introduzca el segundo número: ")
            except KeyboardInterrupt:
                print("Operación cancelada por el usuario.")
                continue

            try:
                resultado = func(a, b)
            except ZeroDivisionError as e:
                print(f"Error: {e}")
                continue

            print(f"{nombre}: {resultado}")

    except (KeyboardInterrupt, EOFError):
        print("\nInterrupción, terminando.")


if __name__ == "__main__":
    main()
