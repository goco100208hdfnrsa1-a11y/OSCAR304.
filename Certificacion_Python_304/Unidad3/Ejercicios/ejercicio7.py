"""demuestra como crear, vereficar y eliminar un archivo de prueba"""
import os 
from tempfile import TemporaryDirectory
#crea una carpeta temporar que se limpia al salir del bloque with.
with TemporaryDirectory() as carpeta:
    #construye la ruya de borrado.txt dentro de la carpeta temporal
    ruta=os.path.join(carpeta, "borrador.txt")
    #el modo x crea un archivo nuevo y evita sobrescribir uno existente.
    with open(ruta, "x", encoding="utf-8") as archivo:
        archivo.write("prueva de eliminacion\n")
    #exists() comprueva si la ruta existee isfile() si es un archivo.
    print("existe:", os.path.exists(ruta))
    print("es archivo:", os.path.isfile(ruta))
    #el bloque with de apen() ya cerro el archivo. ahora se puede eliminal.
    os.remove(ruta)
    print("aun existe:", os.path.exists(ruta))
