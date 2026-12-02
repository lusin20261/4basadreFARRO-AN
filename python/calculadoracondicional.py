print("====================")
print("  MI CALCULADORA    ")
print("====================")

while True:
    print("")
    print("¿Qué operación deseas realizar?")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicación")
    print("4. Dividir")
    print("5. Salir")

    opción = input("Elige una opción")

    if opción == "1":
        num1 = input("Ingrese el primer número:")
        num1 = int(num1)
        num2 = input("Ingrese el segundo número:")
        num2 = int(num2)
        print("El resultado de la suma es:", num1+num2) 

    elif opción == "2":

        num1 = input("Ingrese el primer número:")
        num1 = int(num1)
        num2 = input("Ingrese el segundo número:")
        num2 = int(num2)
        print("El resultado de la resta es:", num1-num2)

    elif opción == "3":

        num1 = input("Ingrese el primer número:")
        num1 = int(num1)
        num2 = input("Ingrese el segundo número:")
        num2 = int(num2)
        print("El resultado de la multiplicación es:", num1*num2)

    elif opción == "4":

        num1 = input("Ingrese el primer número:")
        num1 = int(num1)
        num2 = input("Ingrese el segundo número:")
        num2 = int(num2)
        print("El resultado de la división es:", num1/num2)

    elif opción == "5":        
        print("Gracias por usar la calculadora")
        break
