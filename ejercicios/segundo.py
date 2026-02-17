print("ingrese valor del producto")
container = 1 #inicializa la variable container con el valor 1, que se utilizará como contador para controlar el número de iteraciones del bucle while.
a=0 #inicializa la variable a con el valor 0, que se utilizará como acumulador para sumar los valores de los productos ingresados por el usuario.
while container <= 3 : #ejecuta un bloque de código continuamente siempre que una condición específica sea verdadera 
    producto = input() #aca el usuario ingresa valor del producto
    container += 1 #incrementa el valor de container en 1 cada vez que se ejecuta el bloque de código dentro del bucle while
    a = a + int(producto) #suma el valor de producto a en este caso es un acumulador, convirtiendo producto a un entero con int()
print(f"La suma total de los productos es: {a}") #imprime el valor final de a, que es la suma de los valores ingresados por el usuario para los productos.