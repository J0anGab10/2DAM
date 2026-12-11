tickets_raw = [
    "  T-102 | ana.lopez | Impresora sin tóner | media  ",
    "T-15 | carlos.ruiz | Error acceso VPN | alta",
    "  T-88 | ana.lopez | Pantalla parpadea | Baja  ",
    "T-204 | marta.gil | Teclado no responde | Alta",
]

resueltos_iniciales = {
    "T-12": "Cerrado",
    "T-15": "En revisión",
}

PRIORIDADES = {
    "alta": 1,
    "media": 2,
    "baja": 3,
}


def cargar_tickets(raw_list):
    tickets = []

    for linea in raw_list:
        # Esto separa por '|' y quita espacios sobrantes de cada campo
        codigo, usuario, asunto, prioridad_txt = [campo.strip() for campo in linea.split("|")]
        prioridad_num = PRIORIDADES[prioridad_txt.lower()]

        # Crea una tupla sin tocar tickets_raw
        tickets.append((codigo, usuario, asunto, prioridad_num))

    return tickets


def buscar_tickets(tickets, palabra_clave):
    clave = palabra_clave.strip().lower()
    encontrados = []

    for ticket in tickets:
        codigo, usuario, asunto, _prioridad = ticket
        if clave in codigo.lower() or clave in usuario.lower() or clave in asunto.lower():
            encontrados.append(ticket)

    return encontrados


def resumen_usuarios(tickets, estados_previos):
    conteo_por_usuario = {}
    estados_por_ticket = {}

    for codigo, usuario, _asunto, _prioridad in tickets:
        conteo_por_usuario[usuario] = conteo_por_usuario.get(usuario, 0) + 1
        estados_por_ticket[codigo] = estados_previos.get(codigo, "Pendiente")

    return conteo_por_usuario, estados_por_ticket


def criterio_orden(ticket):
    codigo = ticket[0]
    prioridad = ticket[3]
    numero_ticket = int(codigo.split("-")[1])
    return (prioridad, numero_ticket)


def ordenar_tickets(tickets):
    # sorted devuelve una lista nueva y no modifica la original
    return sorted(tickets, key=criterio_orden)


if __name__ == "__main__":
    tickets = cargar_tickets(tickets_raw)
    print("1. Tickets limpios:")
    for t in tickets:
        print(" ", t)

    consulta = "ana.lopez"
    resultados = buscar_tickets(tickets, consulta)
    print(f"\n2. Búsqueda '{consulta}':")
    if resultados:
        for t in resultados:
            print(" ", t)
    else:
        print("  No se encontraron coincidencias.")

    conteo, estados = resumen_usuarios(tickets, resueltos_iniciales)
    print("\n3. Resumen por usuario y estado previo:")
    for usuario, total in conteo.items():
        print(f"  Usuario {usuario}: {total} ticket(s)")
    print("  Estado previo por ticket:")
    for codigo, estado in estados.items():
        print(f"    {codigo} -> {estado}")

    ordenados = ordenar_tickets(tickets)
    print("\n4. Tickets ordenados:")
    for t in ordenados:
        print(" ", t)

    print("\nMayor y menor prioridad:")
    print("  Mayor prioridad (primero):", ordenados[0])
    print("  Menor prioridad (último):", ordenados[-1])