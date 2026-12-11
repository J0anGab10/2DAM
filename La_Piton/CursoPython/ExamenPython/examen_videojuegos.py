IVA = 0.21

catalogo_raw = [
    "  hades | roguelike | 24.50  ",
    "elden ring | rpg | 59.99",
    "  hollow knight | metroidvania | 14.99  ",
    "baldurs gate 3 | rpg | 59.99",
    "dead cells | roguelike | 24.50",
]

def cargar_catalogo(lineas):
    catalogo = []
    for lineas in catalogo_raw:
        part = lineas.split("|")
        titulo = part[0].strip()
        genero = part[1].strip().lower()
        try:
            precio = float(part[2].strip())
            catalogo.append((titulo, genero, precio))
        except ValueError:
            print("Error de Ejecución")
            continue
    return print("\nCatalogo:", catalogo)

def pedir_opcion():
    print("=== GESTION CATALOGO ===")
    print(" 1. Muestra el catálogo")
    print(" 2. Muestra cantidad juegos")
    print(" 3. Mostrar juegos mediante texto")
    print(" 4. Salir")
    opcion = leer_entero("Elige una Opción: ")



while True:
    pedir_opcion()

    match opcion:
        case 1:
            cargar_catalogo(lineas)

        case 2:
            print(f"La cantidad de juegos es {len(cargar_catalogo())}")

        case 3:
            print(f"Los juegos son {cargar_catalogo()}")

        case 4:
            print("Saliendo del programa...")
            break

        case _:
            print("Opción no válida")



def calcular_precio_final(precio, descuento=0):
    precio = 50
    descuento = 0.5
    precioConDescuento = precio - (1 - precio * descuento)
    precioFinal = float(precioConDescuento + (precioConDescuento * IVA))
    return print(f"El importe final es = {precioFinal:.2f}")

def criterio_orden(catalogo):
    codigo = catalogo[0]
    prioridad = catalogo[3]
    numero_catalogo = int(codigo.split("|")[1])
    return (prioridad, numero_ticket)

def ordenar_catalogo(catalogo):
    return sorted(tickets, key=criterio_orden)


