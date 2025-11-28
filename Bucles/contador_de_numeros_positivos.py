# Contador de números positivos
# Enunciado: Escribe un programa que permita al usuario ingresar números enteros uno por uno. El programa debe:
# Continuar pidiendo números hasta que el usuario ingrese el número 0.
# Contar cuántos números positivos se ingresaron antes de que el usuario escribiera 0.
# Mostrar el conteo al final.

contador=0
while True:
    try:
        num = int(input("Ingrese numeros enteros positivos: "))
        if num > 0:
            contador += 1 
    
        else:
            print(f"El usuario ingreso: {contador} veces")
            break
    
    except ValueError:
        print("Erro... favor de ingresar un numero entero")
        