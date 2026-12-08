def calcular(precio1, precio2, precio3):
    calcular = (precio1 + precio2 + precio3)
    return calcular
def calculariva(calcular):
    calculariva = (calcular * 0.16)
    return calculariva
def ventatotal(calcular, calculariva):
    ventatotal = (calcular + calculariva)
    return ventatotal 
subtotal = calcular(100, 200, 300)
iva = calculariva(subtotal)
total = ventatotal(subtotal,iva)
print("Venta sin iva:",subtotal)
print("iva:", iva)
print("Venta mas el iva:",total)