# PORTADA

# Nombre: Luis Roberto Garcia Guillen
# Matrícula: 2530041
# Grupo: 1-3

# RESUMEN EJECUTIVO
"""
    La serie de Fibonacci es una secuencia donde cada número resulta
    de la suma de los dos anteriores, iniciando en 0 y 1. Este programa
    pedirá al usuario un número de términos, validará la entrada y
    generará la serie utilizando un bucle.
"""

# Descripción:
# Este programa solicita al usuario la cantidad de términos (n)
# que desea generar de la serie Fibonacci y los muestra en pantalla.

# Entradas:
# - n (int; cantidad de términos)

# Salidas:
# - "Fibonacci series:" seguido de los términos generados separados por espacios.

# Validaciones:
# - La entrada debe ser un número entero.
# - n debe ser >= 1
# - n debe ser <= 50

# Casos de prueba:
"""
1) Normal:   
    Entrada: 7
    Salida: Fibonacci series: 0 1 1 2 3 5 8

2) Borde:
     Entrada: 1
    Salida: Fibonacci series: 0

3) Error:
     Entrada: -5, "hola", 100
     Salida: Error: invalid input
"""

# Diagrama (descripción):
"""
    Inicio → Leer dato → Validar → Si válido: calcular serie → Mostrar →
    Si inválido: mostrar error → Fin
"""

# CÓDIGO

user_input = input("Number of terms: ")

if not user_input.isdigit():
    print("Error: invalid input")
else:
    terms_count = int(user_input)

    if terms_count < 1 or terms_count > 50:
        print("Error: invalid input")
    else:
        print("Fibonacci series:", end=" ")

        first_term = 0
        second_term = 1

        for _ in range(terms_count):
            print(first_term, end=" ")
            next_term = first_term + second_term
            first_term = second_term
            second_term = next_term

        print()


# CONCLUSIONES

# El uso de bucles facilita la generación automática de la serie.
# Validar las entradas garantiza que el programa funcione sin errores.
# Esta lógica puede reutilizarse para otros cálculos matemáticos secuenciales.


# REFERENCIAS

# 1) Documentación Python: manejo de ciclos for e input
# 2) Apuntes de clase sobre serie Fibonacci
# 3) W3Schools: Python Loops
