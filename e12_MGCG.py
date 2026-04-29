#Marvin Gabriel Cano Godinez
#Ejercicio de bucles parte 2
import pyfiglet

titulo = pyfiglet.figlet_format("Marvin")
print(titulo)
#Libreria pyfiglet
frase = input("Introduce una frase: ")
letra = input("Introduce una letra: ")
#Pedimos al usuario que introduzca una frase y una letra
contador = 0
#Contador en cero
for i in frase:
    if i == letra:
        contador += 1
print("La letra '%s' aparece %2i veces en la frase '%s'." % (letra, contador, frase))
#Mensaje para que nos diga cuantas veces aparece determinada letra