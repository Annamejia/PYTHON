# Ejercicio 9
subase = float(input("¿Cual es su sueldo base?: "))
ven1 = float(input("Ingresa el valor de la primera venta: "))
ven2 = float(input("Ingresa el valor de la segunda venta: "))
ven3 = float(input("Ingresa el valor de la tercera venta: "))

sumven=((ven1+ven2+ven3) * 0.10)
total= (subase+sumven)

print("En el mes recibira: ", total)
