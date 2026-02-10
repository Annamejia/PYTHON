# Ejercicio 17
print("COLILLA DE PAGO")
salario = float(input("Ingresa el salario a pagar: "))
ahorprog= float(input("Ingresa el monto ahorrar: "))

EPS = (salario * 0.125)
pension = (salario * 0.16)

total_pago = (salario - EPS - pension)

print ("Salario total: ", salario)
print ("Su ahorro programado es de: ", ahorprog)
print ("Su deduccion de EPS es de: ", EPS)
print ("Su deduccion de pension es de: ", pension)
print ("Total a pagar es de : ", total_pago)