# PASO 1 : VARIABLES Y SALIDAS PANTALLA
linea_raw = " P-05 | Teclado mecanico | 49.99 | 3 "
partes = linea_raw.split("|")

codigo = partes[0].strip()
producto = partes[1].strip().lower()
precio = float(partes[2].strip())
unidades = int(partes[3].strip())

print(f"Codigo = {codigo} \nProducto = {producto} "
      f"\nPrecio = {precio} ({type(precio)})"
      f"\nUnidades = {unidades} ({type(unidades)})\n")
print(type(precio))
print(type(unidades))

# PASO 2 : WHILE Y BUCLES
while True:
    descuento = input("Descuento entre 0 y 50: ").strip()
    if not descuento.isdigit():
        print("No es un digito válido")
        continue
    descuento_numero = int(descuento)
    if descuento_numero < 0 or descuento_numero > 50:
        print("No es un número válido")
        continue
    break
print(f"\nEl descuento = {descuento} , sí es válido\n")

precio_final = precio * (1 - descuento_numero / 100)
categoria = None

if precio_final < 20:
    categoria = "Económico"
elif precio_final <= 60:
    categoria = "Estándar"
else:
    categoria = "Premium"

print(f"Descuento = {descuento_numero} \nPrecio inicial = {precio}"
      f"\nPrecio final = {round(precio_final,2)} "
      f"\nCategoria = {categoria}")

# PASO 3 : tuplas, listas, slicing y try / except
pedidos_raw = [
    "  P-05 | Teclado mecanico | 49.99 | 3  ",
    "P-12 | Raton inalambrico | 25.50 | 2",
    "  P-03 | Monitor 24 | 149.00 | dos  ",
    "P-20 | Alfombrilla XL | 14.99 | 5",
]
pedidos_exitosos = []
for linea in pedidos_raw:
    part = linea.split("|")
    code = part[0].strip()
    name = part[1].strip().lower()
    try:
        price = float(part[2].strip())
        stock = int(part[3].strip())
        pedidos_exitosos.append((code, name, price, stock))
    except ValueError:
        print(f"Saltando línea con dato invalido: {linea.strip()}")
        continue
print("\nPedidos validos:", pedidos_exitosos)
print("Dos primeros (slicing [:2]):", pedidos_exitosos[:2])
print("Último (slicing [-1:]):", pedidos_exitosos[-1:])

# PASO 4 : FUNCIONES
estados_envio_iniciales = {
    "P-12": "Enviado",
    "P-20": "Entregado",
}


def cargar_pedidos(raw_list):
    # Limpia cada línea y devuelve una lista de tuplas (codigo, producto, precio, unidades)
    pedidos = []

    for linea in raw_list:
        partes = [campo.strip() for campo in linea.split("|")]
        if len(partes) != 4:
            print(f"Saltando línea con formato incorrecto: {linea.strip()}")
            continue

        codigo = partes[0]
        producto = partes[1].lower()

        try:
            precio = float(partes[2])
            unidades = int(partes[3])
            pedidos.append((codigo, producto, precio, unidades))
        except ValueError:
            print(f"Saltando línea con dato numérico inválido: {linea.strip()}")
            continue

    return pedidos


def calcular_subtotales(pedidos):
    # Devuelve una nueva lista de tuplas (codigo, producto, subtotal) sin mutar pedidos
    subtotales = []

    for codigo, producto, precio, unidades in pedidos:
        subtotal = round(precio * unidades, 2)
        subtotales.append((codigo, producto, subtotal))

    return subtotales


# PASO 5 : BUSQUEDAS, DICCIONARIOS Y ORDENACION
def buscar_pedidos(pedidos, palabra_clave):
    # Busca sin distinguir mayúsculas/minúsculas en código o producto
    clave = palabra_clave.strip().lower()
    if not clave:
        return []

    encontrados = []
    for pedido in pedidos:
        codigo, producto, _precio, _unidades = pedido
        if clave in codigo.lower() or clave in producto.lower():
            encontrados.append(pedido)

    return encontrados


def resumen_pedidos(pedidos, estados_previos):
    # Cuenta unidades por producto y consulta estado con valor por defecto
    unidades_por_producto = {}
    estado_por_codigo = {}

    for codigo, producto, _precio, unidades in pedidos:
        unidades_por_producto[producto] = unidades_por_producto.get(producto, 0) + unidades
        estado_por_codigo[codigo] = estados_previos.get(codigo, "En preparación")

    return unidades_por_producto, estado_por_codigo


def criterio_orden_subtotal(subtotal_item):
    # Ordena de mayor a menor subtotal (-subtotal) y empata por número de pedido ascendente
    codigo, _producto, subtotal = subtotal_item
    numero_pedido = int(codigo.split("-")[1])
    return (-subtotal, numero_pedido)


def ordenar_subtotales(subtotales):
    # Devuelve una nueva lista ordenada sin modificar la original
    return sorted(subtotales, key=criterio_orden_subtotal)


if __name__ == "__main__":
    pedidos_limpios = cargar_pedidos(pedidos_raw)
    print("\n--- Resultados con funciones (Pasos 4 y 5) ---")
    print("Pedidos limpios:", pedidos_limpios)

    subtotales = calcular_subtotales(pedidos_limpios)
    print("\nSubtotales:", subtotales)

    busqueda = buscar_pedidos(pedidos_limpios, "teclado")
    print("\nBúsqueda 'teclado':", busqueda)

    unidades_prod, estados_cod = resumen_pedidos(pedidos_limpios, estados_envio_iniciales)
    print("\nUnidades por producto:", unidades_prod)
    print("Estados por código:", estados_cod)

    ordenados = ordenar_subtotales(subtotales)
    print("\nSubtotales ordenados (mayor a menor):", ordenados)
    if ordenados:
        print("Mayor subtotal:", ordenados[0])
        print("Menor subtotal:", ordenados[-1])