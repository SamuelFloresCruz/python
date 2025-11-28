# Escribe un programa que genere un número aleatorio entre 1 y 100 (puedes usar el módulo random) y permita al usuario adivinarlo. El programa debe:
# Indicar si el número ingresado por el usuario es mayor, menor o igual al número generado.
# Continuar pidiendo números hasta que el usuario adivine correctamente.
# Mostrar cuántos intentos le tomó al usuario adivinar el número.
import random
num_adivinar = random.randint(1, 100)
num = int(input("Ingresa el numero aleatorio: "))
contador = 1
while num != num_adivinar:
    contador += 1
    if num > num_adivinar:
        print(f"El numero {num} es mayor al numero aleatorio")
        print()
        
    elif num < num_adivinar:
        print(f"EL numero {num} es menor al numero aleatorio")
        print()
        
    num = int(input("Ingresa otro numero: "))
        
print(f"Felicidades adivino el numero aleatorio en {contador} intentos")  
