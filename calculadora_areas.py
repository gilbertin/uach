"""Calculadora rápida de áreas: círculo, cuadrado y triángulo."""

import math

print("Calculadora de áreas")
print("1. Círculo")
print("2. Cuadrado")
print("3. Triángulo")

opcion = input("Elige una opción (1, 2 o 3): ")

if opcion == "1":
    radio = float(input("Ingresa el radio del círculo: "))
    area = math.pi * radio**2
    print(f"El área del círculo es: {area:.2f}")
elif opcion == "2":
    lado = float(input("Ingresa el lado del cuadrado: "))
    area = lado**2
    print(f"El área del cuadrado es: {area:.2f}")
elif opcion == "3":
    base = float(input("Ingresa la base del triángulo: "))
    altura = float(input("Ingresa la altura del triángulo: "))
    area = (base * altura) / 2
    print(f"El área del triángulo es: {area:.2f}")
else:
    print("Opción no válida. Ejecuta el programa de nuevo y elige 1, 2 o 3.")
