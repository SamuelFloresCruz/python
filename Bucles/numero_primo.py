while True:
    try:
        contador = 0
        num1= int(input("Ingrese un numero "))
        for i in range(2, num1 + 1): 
            
            contador = 0
            for j in range (1, i + 1):
                if i % j == 0:
                    contador += 1 
            if contador == 2 :
                print(f"El numero {i} es primo")
        break      
    except ValueError:
       print()
    
    
        
        # contador = 0
        # num = int(input("Ingrese un numero entero positivo: "))
        # for i in range (1, num + 1):
        #     if num % i == 0  :
        #         contador += 1
                
        # if contador == 2 :
        #     print(f"El numero {num} es primo")