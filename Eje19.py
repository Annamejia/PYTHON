# Ejercicio 19
nombre = input("Ingresa tu nombre: ")
programa= input("Ingresa el nombre del programa: ")
ficha = input("Ingresa la ficha: ")

notas = []
for i in range(1,6):
    notas.append(float(input(f"Ingresa las notas {i}: ")))

promedio= sum(notas)/5

print("Nombre del estudiante: ", nombre)
print("Nombre del programa : ", programa)
print("Nombre de la ficha: ", ficha)
print("Promedio: ", promedio)
