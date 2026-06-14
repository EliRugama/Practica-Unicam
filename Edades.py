edades = []
for i in range(1, 7):
    while True:
        try:
            entrada = input(f"Ingrese la edad del estudiante {i}: ").strip()
            edad = int(entrada)
            if edad < 0:
                print("La edad no puede ser negativa. Intente de nuevo.")
                continue
            edades.append(edad)
            break
        except ValueError:
            print("Entrada inválida. Ingrese un número entero.")

promedio = sum(edades) / len(edades)
print(f"El promedio de edad de los {len(edades)} estudiantes es: {promedio:.2f}")
