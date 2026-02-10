# Ejercicio 12
Hom = float(input("Ingresa la cantidad de hombres: "))
Muj= float(input("Ingresa la cantidad de mujeres: "))

sum = (Hom+Muj)
porceHom = ((Hom/sum) * 100)
porceMuj = ((Muj/sum) * 100)

print ("El porcentaje de hombres es: ", porceHom, "%")
print ("El porcentaje de mujeres es: ", porceMuj, "%")
