texto = input("Dividor de 12:")
try:
    print(12/int(texto))
except ValueError:
    print("Introduce solo enteros")
except ZeroDivisionError:
    print("No se puede dividir entre cero")
    
    def convertir_minutos_a_horas(minutos):return minutos/60
try:
    minutos = float(input("Ingrsa los minutos:"))
except ValueError:
        print("Error : debes ingresar un numero")
except Exception:
    print(f"ocurrio un error")
else:
    horas = convertir_minutos_a_horas(minutos) 
    print(f"{minutos} minutos son {horas:.2f}horas {minutos} minutos")
finally:
    print("programa finalizado")