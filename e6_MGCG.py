#Marvin Gabriel Cano Godinez
#Ejercicio de bucles parte 2

n = int(input("Introduce la altura del triángulo (entero positivo): "))
for i in range(n):
    for j in range(i+1):
        print("*", end="")
    print("")

print("----------------SOLUCIÓN 2-------------------")

a = int(input("Introduce la altura del triángulo (entero positivo): "))
for o in range(a):
   print("*"*(o+1))