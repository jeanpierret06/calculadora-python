precio1=input("Ingrese el precio del primer producto: ")
cantidad1=int(input("Ingrese la cantidad del primer producto: ")) #Solicita al usuario que ingrese el precio del primer producto y lo almacena en la variable precio1.
precio2=input("Ingrese el precio del segundo producto: ") #Solicita al usuario que ingrese la cantidad del primer producto y lo almacena en la variable cantidad1.
cantidad2=int(input("Ingrese la cantidad del segundo producto: ")) #Solicita al usuario que ingrese el precio del segundo producto y lo almacena en la variable precio2.
precio3=input("Ingrese el precio del tercer producto: ") #Solicita al usuario que ingrese la cantidad del segundo producto y lo almacena en la variable cantidad2.
cantidad3=int(input("Ingrese la cantidad del tercer producto: ")) #Solicita al usuario que ingrese el precio del tercer producto y lo almacena en la variable precio3.
total1=int(precio1)*cantidad1 #Calcula el total del primer producto multiplicando el precio por la cantidad y lo almacena en la variable total1.
total2=int(precio2)*cantidad2 #Calcula el total del segundo producto multiplicando el precio por la cantidad y lo almacena en la variable total2.
total3=int(precio3)*cantidad3 #Calcula el total del tercer producto multiplicando el precio por la cantidad y lo almacena en la variable total3.
total_compra=total1+total2+total3 #Calcula el total de la compra sumando los totales de los tres productos y lo almacena en la variable total_compra.
print(f"El total de la compra es: ${total_compra}") #Imprime el