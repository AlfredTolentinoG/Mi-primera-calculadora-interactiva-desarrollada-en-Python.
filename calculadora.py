def suma(a, b):
    return a + b

def resta(a, b):
    return a - b

def multiplicacion(a, b):
    return a * b

def division(a, b):
    return a / b if b != 0 else "Error: División por cero"

def main():
    print("===============================")
    print("         CALCULADORA           ")    
    print("===============================")

    a = float(input("Ingrese el primer número: "))
    b = float(input("Ingrese el segundo número: "))

    while True:
        print("\nSeleccione la operación:")
        print("1. Suma")
        print("2. Resta")
        print("3. Multiplicación")
        print("4. División")
        print("5. Ingresar nuevos números")
        print("0. Salir")
    
        opcion = input("Ingrese el número de la operación: ")
    
        if opcion == '1':
            resultado = suma(a, b)
            print(f"Resultado: {a} + {b} = {resultado}")
        elif opcion == '2':
            resultado = resta(a, b)
            print(f"Resultado: {a} - {b} = {resultado}")
        elif opcion == '3':
            resultado = multiplicacion(a, b)
            print(f"Resultado: {a} * {b} = {resultado}")
        elif opcion == '4':
            resultado = division(a, b)
            print(f"Resultado: {a} / {b} = {resultado}")
        elif opcion == '5':
            a = float(input("Ingrese el primer número: "))
            b = float(input("Ingrese el segundo número: "))
        elif opcion == '0':
            print("Saliendo de la calculadora...")
            break
        else:
            print("Opción no válida. Por favor, intente de nuevo.")
if __name__ == "__main__":
    main()  