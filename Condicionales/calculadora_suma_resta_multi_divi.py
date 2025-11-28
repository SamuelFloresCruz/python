while True:
    try:
        print("Calculadora basica")
        print("1: Suma")
        print("2: Resta")
        print("3: Multiplicación")
        print("4: División")
        print("5: Salir")
        
        menu = int(input("Seleccione una opción: "))
        print()
        if menu == 1:  
            print("Selescionaste Suma")
            num1 = int(input("Ingrese el primer número: "))
            num2 = int(input("Ingrese el segundo número: "))
            suma = num1 + num2
            print()
            print(f"El resultado de {num1} + {num2} es: {suma}")
            print()
            
        elif menu == 2:
            print("Selescionaste Resta")
            num1 = int(input("Ingrese el primer número: "))
            num2 = int(input("Ingrese el segundo número: "))
            resta = num1 - num2   
            print()
            print(f"El resultado de {num1} - {num2} es: {resta}")
            print()
        
        elif menu == 3:
            print("Selescionaste Multiplicación")
            num1 = int(input("Ingrese el primer número: "))
            num2 = int(input("Ingrese el segundo número: "))
            multi = num1 * num2   
            print()
            print(f"El resultado de {num1} x {num2} es: {multi}")
            print()
            
        elif menu == 4:
            print("Selescionaste Divisón")
            num1 = int(input("Ingrese el primer número: "))
            num2 = int(input("Ingrese el segundo número: "))
            div = num1 / num2   
            print()
            print(f"El resultado de {num1} / {num2} es: {div}")
            print()
            
        elif menu == 5:
            break
        else:
            print("Selecciona una de las 5 opciones")       
    except ValueError:   
        print("Error... ingrese una opción valida")
        print()