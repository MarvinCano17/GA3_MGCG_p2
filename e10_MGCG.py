#Marvin Gabriel Cano Godinez
#Ejercicio de bucles parte 2

n = int(input("Introduce un número entero positivo mayor que 2: "))
i = 2
while n % i != 0:
    i += 1
if i == n:
    print(str(n) + " es primo")
else:
    print(str(n) + " no es primo")

print("----------------------------------SOLUCIÓN 2------------------------------------")

m = int(input("Introduce un número entero positivo mayor que 2: "))
for o in range(2, m):
    if m % o == 0:
        break
if (o + 1)  == m:
    print(str(m) + " es primo")
else: 
    print(str(m) + " no es primo")