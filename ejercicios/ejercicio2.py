def solicitar_flotante(mensaje): #Esta función solicita al usuario que ingrese un número flotante y maneja la excepción ValueError en caso de que el usuario ingrese un valor no numérico.
	
	try: #Intenta ejecutar el bloque de cód	igo dentro del try. Si el usuario ingresa un valor que no puede ser convertido a un número entero, se lanzará una excepción ValueError.
		valor = int(input(mensaje)) #Solicita al usuario que ingrese un valor utilizando la función input() y lo convierte a un número entero con int(). Si el usuario ingresa un valor no numérico, se lanzará una excepción ValueError.
		return valor
	except ValueError: #Si se lanza una excepción ValueError, se ejecuta el bloque de código dentro del except, que imprime un mensaje de error indicando que la entrada es inválida.
		print("Entrada inválida: por favor ingrese un número.")

#def se utiliza para definir funciones personalizadas. Sirve para crear bloques de código reutilizables que ejecutan tareas específicas

def calcular_saldo(disponible, total): #Esta función calcula el saldo restante después de pagar una compra. Toma dos argumentos: disponible (el dinero disponible) y total (el valor total de la compra).
	return disponible - total #La función devuelve la diferencia entre el dinero disponible y el valor total de la compra, que representa el saldo restante después de pagar. Si el resultado es negativo, significa que el dinero es insuficiente para cubrir la compra.


 #La función main() es el punto de entrada principal del programa. Es comúnmente utilizada para organizar el flujo de ejecución del programa y llamar a otras funciones.

disponible = solicitar_flotante("Ingrese el dinero disponible: ") #Llama a la función solicitar_flotante() para solicitar al usuario que ingrese el dinero disponible. El valor ingresado se almacena en la variable disponible.
total = solicitar_flotante("Ingrese el valor total de la compra: ") #Llama a la función solicitar_flotante() nuevamente para solicitar al usuario que ingrese el valor total de la compra. El valor ingresado se almacena en la variable total.
saldo = calcular_saldo(disponible, total)#Llama a la función calcular_saldo() para calcular el saldo restante después de pagar la compra. Pasa los valores de disponible y total como argumentos, y el resultado se almacena en la variable saldo.
if saldo >= 0: #Si el saldo es mayor o igual a cero, se imprime el saldo restante después de pagar. Si el saldo es negativo, se calcula el monto faltante y se imprime un mensaje indicando que el dinero es insuficiente.
	print(f"Saldo restante después de pagar: ${saldo}") #Imprime el saldo restante después de pagar, formateado con dos decimales utilizando la sintaxis f-string.
else: #Si el saldo es negativo, se calcula el monto faltante utilizando la función abs() para obtener el valor absoluto del saldo negativo. 
	faltante = abs(saldo)
	print(f"Dinero insuficiente. Falta: ${faltante}")