import random

opciones = {1: "Papel", 2: "Tijera", 3: "Piedra"}
jugador = int(input("Elige una opción:\n1. Papel\n2. Tijera\n3. Piedra\n> ")) #eleccion de elemento por parte del jugador
computadora = random.randint(1, 3)
print(f"Elegiste: {opciones[jugador]}")
print(f"La computadora eligió: {opciones[computadora]}")
if jugador == computadora: #En caso de empate
    print("Empate, la computadora volverá a jugar")
    computadora = random.randint(1, 3)
    print(f"Ahora la computadora eligió: {opciones[computadora]}")
#Casos favorables
if (jugador == 1 and computadora == 3) or \
   (jugador == 2 and computadora == 1) or \
   (jugador == 3 and computadora == 2):
    print("¡Venciste!")
#En caso de empate
elif jugador == computadora:  
    print("Empate otra vez.")
else:
    print("Perdiste.") #Casos negativos
