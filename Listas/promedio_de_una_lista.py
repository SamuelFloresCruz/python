#Ejercicio 2:
while True:
    try:
        list_num = [] 
        print("Ingrese los 4 numeros, para sacar el promedio: ") 
        
        for i in range (1, 4+1):
           list_num.append(int(input(f"numero {i}: ")))
            
        Suma = sum(list_num)
        print (Suma)
        promedio = int(Suma / 4)
        
        print ((f"El promedio es: {promedio}"))
        break
    except ValueError:
        pass