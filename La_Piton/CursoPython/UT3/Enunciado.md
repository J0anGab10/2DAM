# Práctica: Calculadora Matemática Modular (`04_calculadora_modular.py`)

**Objetivo:** Diseñar un programa estructurado mediante funciones (UT 3 – RA 3), aplicando distintos tipos de parámetros, retorno de valores, iteración y recursividad, e integrando el control de errores en las entradas.

Crea un programa en Python llamado `04_calculadora_modular.py` que funcione como una calculadora matemática por consola. Todo el cálculo y la interacción deben estar organizados en las siguientes funciones obligatorias:

1. **Función sin parámetros ni retorno:**
   * `mostrar_menu`: Muestra por pantalla las opciones disponibles:
     1. Potencia
     2. Suma de rango
     3. Suma de dígitos (recursiva)
     4. Salir
2. **Función con parámetro y retorno (validación):**
   * `leer_entero`: Recibe el mensaje que se mostrará al usuario, solicita un número entero y, si el dato introducido no es válido, controla el error e insiste hasta obtener un entero correcto.
   * Una vez tiene un número correcto pide los parámetros necesarios para la funcion que sea.
3. **Función con parámetro por defecto:**
   * `calcular_potencia`: Recibe una base y un exponente, y devuelve el resultado de la potencia. Si no se le proporciona el exponente, por defecto deberá calcular el cuadrado (exponente 2).
   * *Uso en el programa:* Permite que el usuario pulse Enter sin escribir ningún exponente para que el programa llame a la función usando únicamente la base.
4. **Función iterativa:**
   * `sumar_rango`: Recibe un número de inicio y otro de fin, y devuelve la suma de todos los números enteros comprendidos entre ambos (incluidos) utilizando un bucle. Si el inicio es mayor que el fin, la función debe intercambiarlos o gestionar la situación con un aviso controlado.
5. **Función recursiva obligatoria:**
   * `suma_digitos`: Recibe un número entero y devuelve la suma de todas sus cifras (por ejemplo, para 458 debe devolver 17, ya que $4 + 5 + 8 = 17$).
   * **Requisito obligatorio:** Debe implementarse **sí o sí mediante una función recursiva. No está permitido** utilizar bucles ni convertir el número a texto para recorrerlo.
   * **Lógica a seguir:**
     * *Números negativos:* Asegúrate de que funcione también con enteros negativos trabajando con su valor positivo.
     * *Caso base:* Si el número tiene una sola cifra, la suma de sus dígitos es ese mismo número.
     * *Caso recursivo:* Separa la última cifra de la derecha y súmala al resultado de volver a llamar a la función con el resto del número sin esa última cifra.

### Programa principal:

* Debe mantenerse en ejecución de forma repetitiva mostrando el menú, pidiendo la opción mediante la función de validación y ejecutando la operación correspondiente hasta que el usuario elija la opción 4 (Salir).
* Muestra los resultados por consola de forma clara y bien formateada.