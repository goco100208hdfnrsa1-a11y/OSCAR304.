def crear_archivo():
    try:
        nombre=input("Nombre: ")
        grupo=input("Grupo:")
        promedio=input("promedio:")
        with open("datos.txt", "x", encoding="utf-8") as archivo:
            archivo.write(f"Nombre{nombre}\n")
            archivo.write(f"Grupo{grupo}\n")
            archivo.write(f"promedio{promedio}\n") 
            print("Archivo creado")
    except FileExistsError:
        print("El arcgivo ya existe" )

    