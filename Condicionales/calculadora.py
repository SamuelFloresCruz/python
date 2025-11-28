contra = "ADMIN"
print("Ingresa la contraseña para usar la calculadora")
contra_ingresada = input()
if contra_ingresada == contra:
    print("Bienvenido a la calculadora")
    print("Ingresa el primer número")
    n1 = float(input())
    print("Ingresa el segundo número")
    n2 = float(input())
    #Proceso de Suma
    suma = n1 + n2

    # Proceso de resta
    resta = n1 - n2
    # Proceso de multiplicación
    multi = n1 * n2 

    # Proceso de división
    divi = n1 / n2

    # Mostrar los resultados-
    print(f"El resultado de la suma es: {suma}")
    print(f"El resultado de la resta es: {resta}")
    print(f"El resultado de la multiplicación es: {multi}")
    print(f"El resultado de la división es: {divi}")
else:
    print("La contraseña es incorrecta")