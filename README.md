Avance de cambios realizados
Comentarios en línea: le agregue comentarios descriptivos en los puntos clave (entrada del jugador, manejo de empate, casos favorables/negativos).

Mensajes claros al usuario: se imprimen las elecciones de ambos jugadores y el resultado con frases explícitas.

Manejo de empate con reintento: si jugador == computadora, la computadora vuelve a jugar una vez y se vuelve a evaluar el resultado.

Reglas de victoria explícitas: se codificaron con una condición compuesta que cubre los tres casos en que gana el jugador.

Uso de f-strings: para interpolar directamente las jugadas desde el diccionario opciones.

Explicación de la codificación
Estructura de datos
opciones = {1: "Papel", 2: "Tijera", 3: "Piedra"}
Mapea el número ingresado a su nombre. Facilita imprimir “Papel/Tijera/Piedra” sin condicionales extra.

Entrada y aleatoriedad
jugador = int(input(...))
Solicita la jugada del usuario como entero (1, 2 o 3).

computadora = random.randint(1, 3)
Genera una jugada aleatoria para la computadora en el mismo rango.

Presentación de elecciones
print(f"Elegiste: {opciones[jugador]}")

print(f"La computadora eligió: {opciones[computadora]}")
Se usan f-strings para mostrar el texto legible de cada jugada.
