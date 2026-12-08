def convertir_metros(texto):
    try:
        centimetros = float(texto)

    except ValueError:
        print("Error: cantidad inválida")

    else:
        metros = centimetros / 100
        print(f"{metros:.1f} metros")

    finally:
        print("Conversión finalizada")


convertir_metros("250")
convertir_metros("dos")