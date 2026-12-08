#ejemplo con x crear archivo nuevo, si el archivo 
#ya existe se genera un error
try:
    with open("asistentes.txt","x", encoding="utf-8") as archivo:
        archivo.write("hola queridos alumnos del 306\n")
        archivo.write("es un plaser programar con ustedes")
        print("archivo creado")
except FileExistsError:
    print("El archivo ya existe")