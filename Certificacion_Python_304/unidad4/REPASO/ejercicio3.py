"""generando una excepcion ---OSCAR---"""

def convertir(texto):
    if texto.isdigit():
        return int(texto)
    else:
        return "No se puede convertir a entero"

print(convertir("ocho"))