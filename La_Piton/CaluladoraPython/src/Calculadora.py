numero = none

def leer_entero(numero):
    num = int(input("Escribe un número: "))
    numero = num
    return numero

def mostrar_menu(numero):
    while True:
        print("=== MENU DE LA CALCULADORA ===")
        print(" 1. Calcular Potencia")
        print(" 2. Sumar Rango")
        print(" 3. Suma de los Digitos")
        print(" 4. Salir")
        print(" Elige un Opción: ")

        opcion = input()
        match opcion:
            case "1":
                calcular_potencia(numero)

            case "2":
                calcular_potencia(numero)

            case "3":
                suma_digitos(numero)

            case "4":
                print("Saliendo...")
                break

            case _:
                print("Opción no válida\nEscoge una opción del 1 al 4")


def calcular_potencia():

def sumar_rango():

def suma_digitos():
