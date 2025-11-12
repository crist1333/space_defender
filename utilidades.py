import json
import os
import random
from enemigo import Enemigo
from powerup import PowerUp

ANCHO = 800
ALTO = 600

def cargar_mejores_puntajes():
    try:
        if os.path.exists("puntajes.txt"):
            with open("puntajes.txt", "r") as archivo:
                return json.load(archivo)
        else:
            return []
    except:
        return []

def guardar_puntaje(puntaje_nuevo, mejores_puntajes):
    mejores_puntajes.append(puntaje_nuevo)
    mejores_puntajes.sort(reverse=True)
    mejores_puntajes = mejores_puntajes[:5]
    
    with open("puntajes.txt", "w") as archivo:
        json.dump(mejores_puntajes, archivo)
    
    return mejores_puntajes

def generar_enemigos(oleada_num):
    enemigos = []
    cantidad = 3 + oleada_num
    
    # Generar jefe cada 5 oleadas
    if oleada_num % 5 == 0:
        enemigos.append(Enemigo(ANCHO // 2, -100, "jefe"))
    
    for i in range(cantidad):
        x = random.randint(50, ANCHO - 50)
        y = random.randint(-600, -50)
        
        # Probabilidad de tipos
        rand = random.random()
        if rand < 0.5:
            tipo = "basico"
        elif rand < 0.8:
            tipo = "zigzag"
        else:
            tipo = "kamikaze"
        
        enemigos.append(Enemigo(x, y, tipo))
    
    return enemigos

def generar_power_up(x, y):
    if random.random() < 0.3:  # 30% de probabilidad
        tipo = random.choice(["escudo", "triple", "ralentizar"])
        return PowerUp(x, y, tipo)
    return None

def manejar_colisiones(jugador, proyectiles, enemigos, power_ups):
    puntaje_ganado = 0
    vidas_perdidas = 0
    nuevos_power_ups = []
    poder_aplicado = None
    
    # Colisiones proyectiles con enemigos
    for proyectil in proyectiles[:]:
        for enemigo in enemigos[:]:
            if proyectil.get_rect().colliderect(enemigo.get_rect()):
                if proyectil in proyectiles:
                    proyectiles.remove(proyectil)
                enemigo.vidas -= 1
                if enemigo.vidas <= 0:
                    puntaje_ganado += enemigo.puntos
                    # Generar power-up
                    power_up = generar_power_up(enemigo.x, enemigo.y)
                    if power_up:
                        nuevos_power_ups.append(power_up)
                    enemigos.remove(enemigo)
                break
    
    # Colisiones jugador con enemigos
    for enemigo in enemigos[:]:
        if jugador.get_rect().colliderect(enemigo.get_rect()):
            vidas_perdidas += 1
            enemigos.remove(enemigo)
    
    # Colisiones jugador con power-ups
    for power_up in power_ups[:]:
        if jugador.get_rect().colliderect(power_up.get_rect()):
            poder_aplicado = power_up.tipo
            power_ups.remove(power_up)
    
    return puntaje_ganado, vidas_perdidas, nuevos_power_ups, poder_aplicado