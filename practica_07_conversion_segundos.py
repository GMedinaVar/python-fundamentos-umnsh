# Convierte una cantidad de segundos escrita por el usuario a horas, minutos y segundos. Por ejemplo, 3725 → 1 h 2 min 5 s. Usa // y %.
segundos = int(input("ingresa los segundos"))
minutos = int(segundos / 60)
minutos1 = int(minutos % 60)
horas = int(minutos // 60)
resultado = (segundos % 60)
print("horas:", horas,"/" "minutos:", minutos1, "/" "segundos:", resultado)