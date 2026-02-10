# Ejercicio 11
pro1 = float(input("Ingrese el promedio 1: "))
pro2 = float(input("Ingrese el promedio 2: "))
pro3 = float(input("Ingrese el promedio 3: "))
exa = float(input("Ingresa la nota de los examenes: "))
trafin = float(input("Ingresa la nota de los trabajos finales: "))

tprom = ((pro1 + pro2 + pro3)/3)

porcen= (tprom*0.55 + exa*0.30 + trafin*0.15)
print ("La nota final sera: ", porcen)
