"""intenta eliminar un borrador y avisa si es archvo existe"""
import os 
try:
    #busca el archivo en la carpeta de trabajo e intenta eliminarlo.
    os.remove("asistentes.txt")
except FileNotFoundError:
    print("el archivo ya no existe")


