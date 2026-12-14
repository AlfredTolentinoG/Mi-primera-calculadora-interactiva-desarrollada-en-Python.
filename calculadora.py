print("===============================")
print("      CALCULADORA Alfred       ")    
print("===============================")

input1 = float(input("Ingrese el primer número: "))
input2 = float(input("Ingrese el segundo número: "))

while True:
    


        suma = input1 + input2
        resta = input1 - input2
        multiplicacion = input1 * input2
        division = input1 / input2 if input2 != 0 else "Error: División por cero"

        print("elige la operación que deseas realizar:")
        print("1. Suma")
        print("2. Resta")
        print("3. Multiplicación")
        print("4. División")
        print("5. Cambiar números")
        print("0. Salir")
    
        opcion = input("Ingrese el número de la operación que desea realizar: ")


        if opcion == "1":
            print(f"Suma: {suma}")
        elif opcion == "2":
            print(f"Resta: {resta}")
        elif opcion == "3":
            print(f"Multiplicación: {multiplicacion}")
        elif opcion == "4":
            print(f"División: {division}")
        elif opcion == "5":
            input1 = float(input("Ingrese el primer número: "))
            input2 = float(input("Ingrese el segundo número: "))
        elif opcion == "0":
            print("Saliendo de la calculadora...")
            break
        else:
            print("Opción no válida")

