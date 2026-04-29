#Marvin Gabriel Cano Godinez
#Ejercicio de bucles parte 2
import pyfiglet

titulo = pyfiglet.figlet_format("Marvin")
print(titulo)
#Librería pyfliget
while True:
    frase = input("Introduce algo: ")
    if frase == "salir":
        break
    print(frase)
#Mientras en el bucle while no se ingrese la palabra salir
#no parara