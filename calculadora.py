def calculadora():
    print("=== Calculadora en Python ===")
    print("Operaciones disponibles: +, -, *, /")
    
    while True:
        try:
            # Pedimos los números
            num1 = float(input("Ingrese el primer número: "))
            num2 = float(input("Ingrese el segundo número: "))
            
            # Pedimos la operación
            operacion = input("Ingrese la operación (+, -, *, /): ")
            
            # Calculamos según la operación
            if operacion == "+":
                resultado = num1 + num2
            elif operacion == "-":
                resultado = num1 - num2
            elif operacion == "*":
                resultado = num1 * num2
            elif operacion == "/":
                if num2 == 0:
                    raise ZeroDivisionError("No se puede dividir entre cero.")
                resultado = num1 / num2
            else:
                raise ValueError("Operación no válida.")
            
            print(f"El resultado es: {resultado}")
        
        except ValueError as ve:
            print(f"Error de valor: {ve}")
        except ZeroDivisionError as zde:
            print(f"Error matemático: {zde}")
        except Exception as e:
            print(f"Ocurrió un error inesperado: {e}")
        
        # Preguntamos si desea continuar
        continuar = input("¿Desea hacer otro cálculo? (s/n): ").lower()
        if continuar != "s":
            print("¡Gracias por usar la calculadora!")
            break

# Ejecutamos la calculadora
calculadora()
