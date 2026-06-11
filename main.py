import random

# Tamaño del tablero
ANCHO = 10
ALTO = 10

# Símbolos que se mostrarán en pantalla
VACIO = "."
SERPIENTE = "S"
COMIDA = "F"


def mostrar_menu():
    """
    Muestra el menú principal del juego.
    """
    print("\n===== JUEGO DE LA SERPIENTE =====")
    print("1. Iniciar partida")
    print("2. Salir")


def crear_comida(serpiente):
    """
    Genera una comida en una posición aleatoria del tablero.
    La comida no puede aparecer encima de la serpiente.
    """
    while True:
        comida = [random.randint(0, ALTO - 1), random.randint(0, ANCHO - 1)]

        if comida not in serpiente:
            return comida


def mostrar_tablero(serpiente, comida, puntaje):
    """
    Muestra el tablero del juego en consola.
    """
    print("\nPuntaje:", puntaje)

    for fila in range(ALTO):
        for columna in range(ANCHO):
            posicion_actual = [fila, columna]

            if posicion_actual == serpiente[0]:
                print(SERPIENTE, end=" ")
            elif posicion_actual in serpiente:
                print("s", end=" ")
            elif posicion_actual == comida:
                print(COMIDA, end=" ")
            else:
                print(VACIO, end=" ")

        print()


def obtener_movimiento():
    """
    Solicita al jugador una dirección de movimiento.
    """
    print("\nMovimientos:")
    print("W = Arriba")
    print("S = Abajo")
    print("A = Izquierda")
    print("D = Derecha")

    movimiento = input("Ingrese movimiento: ").lower()
    return movimiento


def mover_serpiente(serpiente, movimiento):
    """
    Mueve la cabeza de la serpiente según la tecla ingresada.
    """
    cabeza = serpiente[0].copy()

    if movimiento == "w":
        cabeza[0] -= 1
    elif movimiento == "s":
        cabeza[0] += 1
    elif movimiento == "a":
        cabeza[1] -= 1
    elif movimiento == "d":
        cabeza[1] += 1
    else:
        print("Movimiento no válido. La serpiente no se moverá.")

    serpiente.insert(0, cabeza)


def verificar_colision(serpiente):
    """
    Verifica si la serpiente chocó con una pared o con su propio cuerpo.
    """
    cabeza = serpiente[0]

    # Colisión con paredes
    if cabeza[0] < 0 or cabeza[0] >= ALTO or cabeza[1] < 0 or cabeza[1] >= ANCHO:
        return True

    # Colisión con el propio cuerpo
    if cabeza in serpiente[1:]:
        return True

    return False


def iniciar_juego():
    """
    Función principal que ejecuta la partida.
    """
    serpiente = [[5, 5]]
    comida = crear_comida(serpiente)
    puntaje = 0
    juego_activo = True

    while juego_activo:
        mostrar_tablero(serpiente, comida, puntaje)

        movimiento = obtener_movimiento()
        mover_serpiente(serpiente, movimiento)

        if verificar_colision(serpiente):
            print("\nLa serpiente chocó. Fin del juego.")
            print("Puntaje final:", puntaje)
            juego_activo = False

        elif serpiente[0] == comida:
            puntaje += 1
            print("La serpiente comió alimento. Puntaje aumentado.")
            comida = crear_comida(serpiente)

        else:
            serpiente.pop()

    preguntar_reinicio()


def preguntar_reinicio():
    """
    Pregunta al jugador si desea jugar nuevamente.
    """
    respuesta = input("\n¿Desea jugar otra vez? (s/n): ").lower()

    if respuesta == "s":
        iniciar_juego()
    else:
        print("Gracias por jugar.")


def main():
    """
    Controla el menú principal del programa.
    """
    salir = False

    while not salir:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            iniciar_juego()
        elif opcion == "2":
            print("Saliendo del programa.")
            salir = True
        else:
            print("Opción no válida. Intente nuevamente.")


# Inicio del programa
main()
