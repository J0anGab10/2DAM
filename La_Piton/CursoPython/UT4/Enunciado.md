# Práctica: Gestor de Tickets de Soporte (`10_gestor_tickets.py`)

**Objetivo:** Aplicar cadenas, listas, tuplas y diccionarios en Python (UT 4) sobre un caso práctico habitual: limpiar registros de incidencias tal como llegan, buscar información, resumir estados y ordenar prioridades.

Crea el archivo `10_gestor_tickets.py` a partir de estos datos de entrada:

```python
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
```

1. **Limpieza inicial de datos (`cargar_tickets`):**
   * Recibe `tickets_raw` y devuelve una lista de tuplas `(codigo, usuario, asunto, prioridad)` con los textos limpios y la prioridad convertida a entero (`1` = alta, `2` = media, `3` = baja), sin modificar la lista original.
   * *Salida esperada:*
     `[('T-102', 'ana.lopez', 'Impresora sin tóner', 2), ('T-15', 'carlos.ruiz', 'Error acceso VPN', 1), ('T-88', 'ana.lopez', 'Pantalla parpadea', 3), ('T-204', 'marta.gil', 'Teclado no responde', 1)]`
2. **Búsqueda por texto (`buscar_tickets`):**
   * Recibe la lista de tickets y una palabra clave (por ejemplo, un usuario, una palabra del asunto o un código) y devuelve los tickets que coincidan, sin que importen las mayúsculas o minúsculas.
   * *Salida esperada buscando `"ana.Lopez"`:*
     `[('T-102', 'ana.lopez', 'Impresora sin tóner', 2), ('T-88', 'ana.lopez', 'Pantalla parpadea', 3)]`
3. **Estado y carga por usuario (`resumen_usuarios`):**
   * Construye un diccionario que indique cuántos tickets tiene asignados cada usuario y consulta el estado previo de cada ticket en `resueltos_iniciales` usando un valor por defecto (por ejemplo, `"Pendiente"`) cuando el código aún no figure en ese diccionario.
   * *Salida esperada para el conteo por usuario:*
     `{'ana.lopez': 2, 'carlos.ruiz': 1, 'marta.gil': 1}`
4. **Ordenación por prioridad (`ordenar_tickets`):**
   * Ordena los tickets por prioridad (de más urgente a menos, es decir, `1` antes que `2` y `3`) y, si coinciden en prioridad, por el número del ticket (`15` antes que `204`, no como texto).
   * *Salida esperada:*
     `[('T-15', 'carlos.ruiz', 'Error acceso VPN', 1), ('T-204', 'marta.gil', 'Teclado no responde', 1), ('T-102', 'ana.lopez', 'Impresora sin tóner', 2), ('T-88', 'ana.lopez', 'Pantalla parpadea', 3)]`

### Programa principal:

* Ejecuta las funciones anteriores con los datos de ejemplo y muestra los resultados por consola de forma legible, incluyendo el ticket con mayor y menor prioridad (o el primero y último tras ordenar).