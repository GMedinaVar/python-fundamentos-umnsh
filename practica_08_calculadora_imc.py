# Calcula el índice de masa corporal (IMC = peso / estatura²) con datos del usuario y muéstralo con un decimal.
peso = float(input ("¿cuanto pesas?")) 
estatura = float(input ("cuanto mides"))
imc = (peso / estatura ** 2)  
print (imc)