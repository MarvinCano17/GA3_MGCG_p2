#Marvin Gabriel Cano Godinez
#Ejercicio de bucles parte 2
import pyfiglet

titulo = pyfiglet.figlet_format("Marvin")
print(titulo)
#Libreria pyfiglet
word = input("Introduce una palabra: ")
for i in range(len(word)-1, -1, -1):
    print(word[i])
#bucle for con decremento