numero = None


def mostrar_menu():
    print("=== MENU DE LA CALCULADORA ===")
    print(" 1. Calcular Potencia")
    print(" 2. Sumar Rango")
    print(" 3. Suma de los Digitos")
    print(" 4. Salir")


def leer_entero(texto):
    # Repite hasta que el usuario escriba un entero valido
    while True:
        try:
            num = int(input(texto))
            return num
        except ValueError:
            print("Introduce un número entero válido.")


def calcular_potencia(base, exponente=2):
    return base ** exponente


def sumar_rango(inicio, fin):
    # Si el inicio es mayor que el fin, se intercambian con aviso
    if inicio > fin:
        print("Aviso: inicio mayor que fin, se intercambian los valores.")
        inicio, fin = fin, inicio

    suma = 0
    for i in range(inicio, fin + 1):
        suma += i
    return suma


def suma_digitos(num):
    n = abs(num)
    # Caso base: una sola cifra
    if n < 10:
        return n
    # Caso recursivo: ultima cifra + resto sin ultima cifra
    return (n % 10) + suma_digitos(n // 10)


while True:
    mostrar_menu()
    opcion = leer_entero("Elige una Opción: ")

    match opcion:
        case 1:
            base = leer_entero("Escribe la base: ")
            exp_texto = input("Escribe el exponente (Enter para 2): ").strip()
            if exp_texto == "":
                resultado = calcular_potencia(base)
            else:
                try:
                    exponente = int(exp_texto)
                    resultado = calcular_potencia(base, exponente)
                except ValueError:
                    print("Exponente no válido, se usa 2 por defecto.")
                    resultado = calcular_potencia(base)
            print(f"Resultado: {resultado}")

        case 2:
            inicio = leer_entero("Escribe el inicio: ")
            fin = leer_entero("Escribe el fin: ")
            resultado = sumar_rango(inicio, fin)
            print(f"Resultado: {resultado}")

        case 3:
            numero = leer_entero("Escribe un número: ")
            resultado = suma_digitos(numero)
            print(f"Resultado: {resultado}")

        case 4:
            print("Saliendo...")
            break

        case _:
            print("Opción no válida\nEscoge una opción del 1 al 4")