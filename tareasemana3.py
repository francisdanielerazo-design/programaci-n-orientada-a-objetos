# Programa en Python usando Programación Tradicional
# Registro de temperaturas diarias y cálculo del promedio semanal

def ingresar_temperaturas():
    """
    Función para ingresar las temperaturas de 7 días
    Retorna una lista con las temperaturas ingresadas
    """
    temperaturas = []

    for dia in range(1, 8):
        temp = float(input(f"Ingrese la temperatura del día {dia}: "))
        temperaturas.append(temp)

    return temperaturas


def calcular_promedio(temperaturas):
    """
    Función que calcula el promedio semanal
    """
    suma = 0

    for temp in temperaturas:
        suma += temp

    promedio = suma / len(temperaturas)
    return promedio


def main():
    print("REGISTRO DE TEMPERATURAS SEMANALES\n")

    temperaturas = ingresar_temperaturas()
    promedio = calcular_promedio(temperaturas)

    print(f"\nEl promedio semanal de temperatura es: {promedio:.2f}")


# Punto de entrada del programa
if __name__ == "__main__":
    main()