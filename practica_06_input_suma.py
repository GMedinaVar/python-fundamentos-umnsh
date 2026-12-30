#Pide dos números enteros al usuario y muestra su suma. Luego explica qué pasaría si no usaras int().

primero = int(input ("primer número: "))
segundo = int(input ("segundo número: "))
resultado = (primero + segundo)

print(resultado)
# Si no se usa el comando int el resultado se interpretara como str lo cual dará resultado de 55 en vez de 10