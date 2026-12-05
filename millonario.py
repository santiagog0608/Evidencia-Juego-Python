import random
import os
import time

# TUPLA con las 3 ayudas disponibles
ayudasDisponibles = ("Llamar a un amigo", "50/50", "Preguntar al público")
ayudasUsadas = []

# LISTA de DICCIONARIOS: 10 preguntas principales
preguntasPrincipales = [
    {"pregunta": "¿Cuál es la capital de Colombia?", "opciones": ["A. Medellín", "B. Bogotá", "C. Cali", "D. Barranquilla"], "correcta": "B", "premio": 100000},
    {"pregunta": "¿En qué año se proclamó la independencia de Colombia?", "opciones": ["A. 1810", "B. 1819", "C. 1821", "D. 1830"], "correcta": "A", "premio": 200000},
    {"pregunta": "¿Quién escribió Cien años de soledad?", "opciones": ["A. Mario Vargas Llosa", "B. Gabriel García Márquez", "C. Isabel Allende", "D. Jorge Isaacs"], "correcta": "B", "premio": 300000},
    {"pregunta": "¿Cuál es el río más largo de Colombia?", "opciones": ["A. Río Cauca", "B. Río Amazonas", "C. Río Magdalena", "D. Río Orinoco"], "correcta": "C", "premio": 500000},
    {"pregunta": "¿Qué océanos bañan las costas de Colombia?", "opciones": ["A. Atlántico y Índico", "B. Pacífico y Ártico", "C. Atlántico y Pacífico", "D. Índico y Pacífico"], "correcta": "C", "premio": 1000000},
    {"pregunta": "¿Qué tratado puso fin oficialmente a la Primera Guerra Mundial entre Alemania y los Aliados?", "opciones": ["A. Tratado de Tordesillas", "B. Tratado de Versalles", "C. Tratado de Utrecht", "D. Tratado de París"], "correcta": "B", "premio": 2000000},
    {"pregunta": "¿Qué cultura indígena habitó el altiplano cundiboyacense antes de la llegada de los españoles?", "opciones": ["A. Tayrona", "B. Quimbaya", "C. Muiscas", "D. Zenú"], "correcta": "C", "premio": 5000000},
    {"pregunta": "¿Cuál es el elemento químico con símbolo Au?", "opciones": ["A. Plata", "B. Aluminio", "C. Oro", "D. Cobre"], "correcta": "C", "premio": 10000000},
    {"pregunta": "¿En qué año llegó el ser humano a la Luna por primera vez?", "opciones": ["A. 1965", "B. 1969", "C. 1971", "D. 1973"], "correcta": "B", "premio": 20000000},
    {"pregunta": "¿Cuál es el satélite natural más grande de Saturno?", "opciones": ["A. Europa", "B. Titán", "C. Ganimedes", "D. Encélado"], "correcta": "B", "premio": 50000000}
]

# LISTA de DICCIONARIOS: 10 preguntas de cambio (respaldo por nivel)
preguntasCambio = [
    {"pregunta": "¿Cuántos departamentos tiene Colombia?", "opciones": ["A. 28", "B. 30", "C. 32", "D. 34"], "correcta": "C", "premio": 100000},
    {"pregunta": "¿Cuál es el océano más grande del mundo?", "opciones": ["A. Atlántico", "B. Índico", "C. Ártico", "D. Pacífico"], "correcta": "D", "premio": 200000},
    {"pregunta": "¿Cuántos planetas tiene el sistema solar?", "opciones": ["A. 7", "B. 8", "C. 9", "D. 10"], "correcta": "B", "premio": 300000},
    {"pregunta": "¿Quién pintó la Mona Lisa?", "opciones": ["A. Pablo Picasso", "B. Vincent van Gogh", "C. Leonardo da Vinci", "D. Salvador Dalí"], "correcta": "C", "premio": 500000},
    {"pregunta": "¿Cuál es el metal más ligero?", "opciones": ["A. Litio", "B. Hierro", "C. Cobre", "D. Plomo"], "correcta": "A", "premio": 1000000},
    {"pregunta": "¿En qué continente se encuentra Egipto?", "opciones": ["A. Asia", "B. Europa", "C. África", "D. Oceanía"], "correcta": "C", "premio": 2000000},
    {"pregunta": "¿Qué cultura indígena elaboró el famoso Poporo Quimbaya?", "opciones": ["A. Muiscas", "B. Quimbaya", "C. Tayrona", "D. San Agustín"], "correcta": "B", "premio": 5000000},
    {"pregunta": "¿Quién escribió Don Quijote de la Mancha?", "opciones": ["A. Lope de Vega", "B. Miguel de Cervantes", "C. Francisco de Quevedo", "D. Luis de Góngora"], "correcta": "B", "premio": 10000000},
    {"pregunta": "¿Cuál es la velocidad aproximada de la luz en el vacío?", "opciones": ["A. 150.000 km/s", "B. 300.000 km/s", "C. 500.000 km/s", "D. 1.000.000 km/s"], "correcta": "B", "premio": 20000000},
    {"pregunta": "¿En qué año cayó el Muro de Berlín?", "opciones": ["A. 1985", "B. 1987", "C. 1989", "D. 1991"], "correcta": "C", "premio": 50000000}
]

# Variables del juego
acumuladorDinero = 0
valorGanado = 0
retirado = False

os.system("cls")
print("*" * 40)
print("===== ¿QUIÉN QUIERE SER MILLONARIO? =====")
print("*" * 40)
nombre = input("Digite su nombre: ")
print("Bienvenido", nombre, "- Cargando el juego...")
time.sleep(2)

# Ciclo principal por los 10 niveles
for i in range(len(preguntasPrincipales)):
    preguntaActual = preguntasPrincipales[i]
    cambioUsadoEnNivel = False

    print("*" * 40)
    print("NIVEL", i + 1, "- Premio: $", preguntaActual["premio"])
    print("Acumulador de dinero: $", acumuladorDinero)
    print("*" * 40)
    print(preguntaActual["pregunta"])
    for op in preguntaActual["opciones"]:
        print(op)

    while True:
        print("*" * 40)
        print("============== MENÚ ==============")
        print("1. Responder pregunta")
        print("2. Utilizar una ayuda")
        print("3. Cambiar pregunta")
        print("4. Retirarse del juego")
        print("*" * 40)
        opcion = input("Digite una opcion valida: ")

        match opcion:
            case "1":
                print("*" * 40)
                print("Usted escogio la opcion Responder pregunta")
                print("*" * 40)
                respuesta = input("Digite su respuesta (A, B, C o D): ").upper()
                break

            case "2":
                print("*" * 40)
                print("Usted escogio la opcion Utilizar una ayuda")
                print("*" * 40)
                for j in range(len(ayudasDisponibles)):
                    estado = "(USADA)" if ayudasDisponibles[j] in ayudasUsadas else "(DISPONIBLE)"
                    print(j + 1, ".", ayudasDisponibles[j], estado)

                numAyuda = input("Digite el número de la ayuda: ")
                if numAyuda == "1" or numAyuda == "2" or numAyuda == "3":
                    ayudaElegida = ayudasDisponibles[int(numAyuda) - 1]
                    if ayudaElegida in ayudasUsadas:
                        print("Esa ayuda ya fue utilizada")
                    else:
                        ayudasUsadas.append(ayudaElegida)
                        letras = ["A", "B", "C", "D"]
                        correcta = preguntaActual["correcta"]

                        if ayudaElegida == "Llamar a un amigo":
                            indiceRandom = random.randint(0, 3)
                            print("-> Tu amigo dice: 'Creo que la respuesta correcta es la", letras[indiceRandom], "'")

                        elif ayudaElegida == "50/50":
                            incorrectas = []
                            for letra in letras:
                                if letra != correcta:
                                    incorrectas.append(letra)
                            otraLetra = incorrectas[random.randint(0, 2)]
                            print("-> 50/50: Quedan disponibles las opciones", correcta, "y", otraLetra)

                        elif ayudaElegida == "Preguntar al público":
                            porcentaje = random.randint(50, 85)
                            indiceRandom = random.randint(0, 3)
                            print("-> El público votó", porcentaje, "% por la opción", letras[indiceRandom])
                else:
                    print("Opcion no valida")
                time.sleep(2)

            case "3":
                print("*" * 40)
                print("Usted escogio la opcion Cambiar pregunta")
                print("*" * 40)
                if cambioUsadoEnNivel == False:
                    preguntaActual = preguntasCambio[i]
                    cambioUsadoEnNivel = True
                    print("Pregunta cambiada con éxito. Nueva pregunta:")
                    print("*" * 40)
                    print(preguntaActual["pregunta"])
                    for op in preguntaActual["opciones"]:
                        print(op)
                else:
                    print("Ya cambiaste la pregunta en este nivel")
                time.sleep(2)

            case "4":
                print("*" * 40)
                print("Usted escogio la opcion Retirarse del juego")
                print("*" * 40)
                retirado = True
                break

            case _:
                print("*" * 40)
                print("Opcion no valida")
                time.sleep(2)

    if retirado == True:
        valorGanado = acumuladorDinero
        break

    print("*" * 40)
    print("Validando respuesta...")
    time.sleep(2)

    if respuesta == preguntaActual["correcta"]:
        acumuladorDinero += preguntaActual["premio"]
        valorGanado = acumuladorDinero
        print("¡CORRECTO! Acumulas $", acumuladorDinero)
        time.sleep(2)
    else:
        print("¡INCORRECTO! La respuesta era:", preguntaActual["correcta"])
        if i >= 5:
            valorGanado = 1000000
        else:
            valorGanado = 0
        time.sleep(2)
        break

print("*" * 40)
print("============= FIN DEL JUEGO =============")
print("Jugador:", nombre)
print("Valor ganado final: $", valorGanado)
print("Hecho por: David Santiago Gonzalez y Juan Manuel Enciso.")
print("*" * 40)