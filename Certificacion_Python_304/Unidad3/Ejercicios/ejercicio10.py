import sys
if len(sys.argv) !=3:
    sys.exit("uso python ejercicio10.py NOMBRE REPETICIONES")
nombre = sys.argv[1]
repeticiones = int(sys.argv[2])
print(f"Hola, {nombre}. Repeticiones: {repeticiones}")