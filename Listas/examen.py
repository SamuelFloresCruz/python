while True:
    try:
        nombre = []
        nota = []
        num_Estudiante = int(input("Ingrese la cantidad de estudiantes: "))
        for i in range (num_Estudiante):
            print(f"Ingrese el nombre del estudiante: {i+1}")
            nombre.append(input())   # Linea 7 y 8 tambien se lo puede hacer haci: nombre.append(input("Ingrese el nombre del estudiante: "))
            
            while True:
                try:
                    nueva_nota = int(input(f"Ingrese la nota del estudiante {nombre[i]}: "))
                    if nueva_nota >= 0 and nueva_nota <= 100:
                        nota.append(nueva_nota)
                        break
                    else :
                        print("Error...Ingrese una nota valida entre 0 a 100")
                    
                except ValueError:
                    print("Error... Ingrese un dato valido entero")
         
        print("Califiación de estudiantes con nota Excelente ")   
        for n, nTa in zip(nombre, nota):
            if nTa >= 90 and nTa <= 100:
                print(n, "=", nTa)
                
        print()
         
        print("Califiación de estudiantes con nota Buena ")   
        for n, nTa in zip(nombre, nota): 
            if nTa >= 75 and nTa <= 89:
                print(n, "=", nTa)
        print()
               
        print("Califiación de estudiantes con nota Regular ")  
        for n, nTa in zip(nombre, nota):     
            if nTa >= 60 and nTa <= 74:         
                print(n, "=", nTa)
        print()
               
        print("Califiación de estudiantes con nota Reprobada ")  
        for n, nTa in zip(nombre, nota):  
            if nTa <=59:
                print(n, "=", nTa)
        print()
        
        print(f"El promedio de los {num_Estudiante} estudiantes es: ") 
        Sum= sum(nota)  
        promedio= int(Sum / num_Estudiante)    
        print(promedio)      
        print()
        while True:
            try:
                print("Menu de operaciones")
                print("1. Agregar estudiante")
                print("2. Eliminar estudiante")
                print("3. Mostrar lista ordenada de notas")
                print("4. Mostrar el nombre del estudiante con la mejor nota y con la peor nota")
                print("5. Salir")
                menu= int(input("Ingrese una de las 5 opciones: "))
                
                if menu == 1:
                    nombre.append(input("Ingrese el nombre del nuevo Estudiante: "))
                    print(nombre)
                elif menu == 2:
                    try:
                        nombre.remove(input("Ingrese el nombre del estudiante a eliminar: "))
                        print(nombre)
                    except ValueError:
                        print("El estudiante no existe")
                        
                elif menu == 3:
                    nota.sort()
                    print(nota)
                
                elif menu == 4:
                    print("El estudiante con la mejor nota es: ")
                    print(max(zip(nota, nombre))) #Max toma la primera lista, en caso de que haya datos iguales recien toma la segunda lista
                    print()
                    
                    print("El estudiante con la peor nota es: ")
                    print(min(zip(nota, nombre))) #Min toma la primera lista, en caso de que haya datos iguales recien toma la segunda lista
                    print()
                elif menu == 5:
                    print("Saliendo del sistema...")
                    break
            except ValueError:
                print("Selecciona una opcion valida")
        break
    except ValueError:
        pass
