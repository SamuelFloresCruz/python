# Escribe un programa en Python que solicite al usuario ingresar dos números como cadena de texto (str), los convierta a números enteros (int), realice una suma y muestre el resultado en pantalla.
try:
   print("Ingresa el primer numero")
   n1 = (input()) #input automaticamente toma datos de texto osea (str)
   print("Ingresa el segundo numero")
   n2 = input()

   num_int_1 = int(n1)
   num_int_2 = int(n2)

   suma = num_int_1 + num_int_2
   print(f"La suma de {num_int_1} y {num_int_2} es: {suma}")

except ValueError:
    print("Por favor, ingresa solo numeros enteros")
    
#     La línea try: inicia un bloque de manejo de excepciones en Python. Su propósito es prevenir errores en tiempo de ejecución y permitir que el programa siga funcionando incluso si ocurre un problema.
# 🔹 Cómo funciona try-except:
# try: Aquí colocas el código que podría generar un error.
# except: Si se produce un error dentro del bloque try, el programa salta al bloque except, donde puedes manejarlo adecuadamente.

