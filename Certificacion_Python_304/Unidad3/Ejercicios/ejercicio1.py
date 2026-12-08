#Solisitamos el dato del cliente
cliente= input("Nombre:").split()
#Solisitamos el dato de cantidad
cantidad=int(input("Cantidad:"))
#Solisitamos el dato preicio
precio=float(input("precio por unidad"))
#Calcular el suptotal
subtotal=precio*cantidad
#Mostramos el suptotal
print(f"{cliente}|subtotal|{subtotal:.2f}")
