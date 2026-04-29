#Marvin Gabriel Cano Godinez
#Ejercicio de bucles parte 2

age = int(input("¿Cuántos años tienes? "))
#Solicitamos al usuario que ingrese su edad
for i in range(age):
    print("Has cumplido " + str(i+1) + " años")
#Con el bucle hacemos que salga un mensaje de "Has cumplido" hasta llegar a la cantidad de años que tiene el usuario