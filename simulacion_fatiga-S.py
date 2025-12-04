import random
import time

def calc_temp_factor(t):
    if t < 15:
        return 1.1
    elif t < 25:
        return 1.0
    elif t < 30:
        return 1.2
    else:
        return 1.5

def calc_player_factor(tipo):
    factores = {
        "delantero": 1.2,
        "medio": 1.0,
        "defensa": 0.9,
        "portero": 0.5
    }
    return factores.get(tipo, 1.0)

def simulacion():
    print("\n--- Simulacion de fatiga ---\n")

    jugador = input("Tipo de jugador (delantero/medio/defensa/portero): ").strip().lower()
    energia_inicial = float(input("Energia inicial (10 - 100): "))
    duracion = int(input("Duracion del partido en minutos: "))
    temperatura = float(input("Temperatura ambiente: "))
    ritmo = float(input("Ritmo del partido (0 a 100): ")) / 100
    sprints_min = float(input("Sprints por minuto (ej 1.5): "))

    energia = energia_inicial
    tiempo = []
    energias = []

    temp_factor = calc_temp_factor(temperatura)
    player_factor = calc_player_factor(jugador)

    print("\nSimulando...\n")

    for minuto in range(1, duracion + 1):

        base = 0.8 * ritmo
        temp_eff = base * temp_factor
        player_eff = temp_eff * player_factor

        sprints = random.randint(0, int(sprints_min * 2))  # simplificado
        sprint_eff = sprints * 0.7 * ritmo

        hidratacion = 0
        if minuto > 45 and minuto % 15 == 0:
            hidratacion = random.uniform(0.5, 1.5)

        variacion = random.uniform(-0.3, 0.3)

        delta = -(player_eff + sprint_eff - hidratacion + variacion)

        if 45 < minuto < 55:
            delta *= 0.6

        energia = max(10, min(100, energia + delta))

        tiempo.append(minuto)
        energias.append(energia)

        print(f"Min {minuto}: energia = {energia:.2f}%")

        time.sleep(0.05)

    print("\n--- Estadisticas ---\n")
    print(f"Energia minima: {min(energias):.2f}%")
    print(f"Energia maxima: {max(energias):.2f}%")
    print(f"Energia promedio: {sum(energias)/len(energias):.2f}%")
    print(f"Energia final: {energias[-1]:.2f}%")

    fatiga = (energias[0] - energias[-1]) / len(energias)
    print(f"Tasa de fatiga: {fatiga:.3f} por minuto")

    critico = None
    for i, e in enumerate(energias):
        if e <= 40:
            critico = i + 1
            break

    if critico:
        print(f"Momento critico: minuto {critico}")
    else:
        print("Nunca entro en zona critica (<40%)")

    print("\nSimulacion terminada.\n")


# Ejecutar
simulacion()
