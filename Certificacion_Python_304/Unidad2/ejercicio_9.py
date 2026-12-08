def resumir_calificacion(califccciones):
    menor=min(califccciones)
    mayor=max(califccciones)
    promedio=sum(califccciones)/ len(califccciones)
    return menor,mayor,promedio
minima,maxima,media=resumir_calificacion([80,90,100])
print(minima,maxima,media)