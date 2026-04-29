import random

num = [2,2,3,3,3,4,4,4,4,5,5,5,5,6,6,6,6,7,7,7,7,8,8,8,8,9,9,9,9,10,10,10,10,11]

class Jugador:
    def __init__(self,nombre,cartas):
        self.nombre = nombre
        self.cartas = cartas

    def pedir_carta(self):
        carta = random.choice(num)
        self.cartas.append(carta)

    def calcular_puntos(self):
        suma = sum(self.cartas)
        return suma

    def mostrar_mano(self):
        print(f"La mano es: {self.cartas} | Lo que da un puntaje de {self.calcular_puntos()} puntos")


nombre = input("Bienvenido jugador cual es tu nombre?: ")

cartas_jugador = [random.choice(num), random.choice(num)]
cartas_dealer = [random.choice(num), random.choice(num)]

j1 = Jugador(nombre, cartas_jugador)
j2 = Jugador("Dealer", cartas_dealer)

j1.calcular_puntos()

print(f"Hola {nombre}, vamos a jugar Blackjack.")
print("Vas a recibir 2 cartas iniciales y puedes pedir mas o plantarte, si llegas a 21 ganas")
print("Si te pasas pierdes, si te plantas y yo tengo un puntaje mas alto, yo gano")
print("Empecemos")
print("")
print("Tus cartas iniciales son:")

j1.mostrar_mano()
final = False

while j1.calcular_puntos() < 21:
    pedir = input("¿Quieres pedir carta o plantarte? (p/s): ")
    if pedir == "p":
        j1.pedir_carta()
        j1.calcular_puntos()
        j1.mostrar_mano()
        if j1.calcular_puntos() == 21:
            print("Ganaste, llegaste a 21.")
            final = True
        elif j1.calcular_puntos() > 21:
            print("Te pasaste de 21. Perdiste.")
            final = True
    elif pedir == "s":
        print(f"Te plantaste, tu puntaje es de {j1.calcular_puntos()}")
        break

if final == False:
    j2.calcular_puntos()
    print("Ahora le toca al dealer")    
    print("Cartas iniciales:")
    j2.mostrar_mano()

    while j2.calcular_puntos() < 17:
        print("El dealer pide carta")
        j2.pedir_carta()
        j2.calcular_puntos()
        j2.mostrar_mano()

    print("Resultado:")
    j1.mostrar_mano()
    j2.mostrar_mano()

    if j2.calcular_puntos() > 21:
        print("El dealer se pasó de 21, Ganaste!!!")
    elif j1.calcular_puntos() > j2.calcular_puntos():
        print("Ganaste!!!")
    elif j1.calcular_puntos() < j2.calcular_puntos():
        print("Gana el dealer")
    else:
        print("Gana la casa el Dealer")