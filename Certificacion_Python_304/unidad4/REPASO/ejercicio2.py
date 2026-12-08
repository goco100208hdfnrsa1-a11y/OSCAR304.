total_piezas = 0
entradas_aceptadas = 0

for texto in ("12", "doce", "0", "101", "25", "8", "3.5", "1", "100"):

    print(f"entrada: {texto}")

    try:
        numero = int(texto)

        print(f"convertido: {numero}")

        total_piezas += numero
        entradas_aceptadas += 1

    except ValueError:
        print("no se pudo convertir")

    print("fin del intento")

print("Total de piezas ingresadas:", total_piezas)
print("Entradas aceptadas:", entradas_aceptadas)