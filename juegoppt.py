
nombre1= input("nombre jugador 1")
nombre2= input("nombre jugador 2")


jugador1 = input ("HOLA ¿que eliges? PIEDRA, PAPEL O TIJERAS")
jugador2 = input ("HOLA ¿que eliges? PIEDRA, PAPEL O TIJERAS")

if jugador1 == jugador2:
    print("HA SIDO UN EMPATE")
elif (jugador1 == "piedra" and jugador2 == "tijeras") or (jugador1 == "papel" and jugador2 == "piedra") or (jugador1 == "tijeras" and jugador2 == "papel"):
    print("ha ganado el jugador 1", nombre1)
else:
    print("ha ganado el jugador 2", nombre2)



