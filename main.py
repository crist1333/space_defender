import pygame
import random
from jugador import Jugador
from proyectil import Proyectil
from utilidades import cargar_mejores_puntajes, guardar_puntaje, generar_enemigos, manejar_colisiones
from menus import menu_principal, menu_pausa, game_over, dibujar_hud

# Inicializar Pygame
pygame.init()

# Constantes
ANCHO = 800
ALTO = 600
FPS = 45
NEGRO = (0, 0, 0)
BLANCO = (255, 255, 255)
AZUL = (0, 100, 255)

# Configuración de pantalla
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Space Defender")
reloj = pygame.time.Clock()
fuente = pygame.font.Font(None, 36)
fuente_pequena = pygame.font.Font(None, 24)

def inicializar_juego():
    return {
        'puntaje': 0,
        'vidas': 5,
        'oleada': 1,
        'poder_activo': None,
        'tiempo_poder': 0
    }

def actualizar_power_ups(estado):
    if estado['poder_activo'] and pygame.time.get_ticks() - estado['tiempo_poder'] > 5000:
        estado['poder_activo'] = None

def jugar():
    estado = inicializar_juego()
    
    jugador = Jugador()
    proyectiles = []
    enemigos = generar_enemigos(estado['oleada'])
    power_ups = []
    
    ultimo_disparo = 0
    cadencia_disparo = 250
    
    corriendo = True
    
    while corriendo:
        reloj.tick(FPS)
        tiempo_actual = pygame.time.get_ticks()
        
        # Eventos
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return "salir"
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_p:
                    resultado = menu_pausa(pantalla, fuente, fuente_pequena)
                    if resultado == "salir":
                        return "salir"
                    elif resultado == "reiniciar":
                        return "jugar"
                    elif resultado == "menu":
                        return "menu"
                if evento.key == pygame.K_ESCAPE:
                    return "menu"
        
        # Controles
        teclas = pygame.key.get_pressed()
        jugador.mover(teclas)
        
        # Disparar
        if teclas[pygame.K_SPACE] and tiempo_actual - ultimo_disparo > cadencia_disparo:
            if estado['poder_activo'] == "triple":
                proyectiles.append(Proyectil(jugador.x + jugador.ancho // 2 - 2, jugador.y, "triple"))
                proyectiles.append(Proyectil(jugador.x + 5, jugador.y + 10, "triple"))
                proyectiles.append(Proyectil(jugador.x + jugador.ancho - 5, jugador.y + 10, "triple"))
            else:
                proyectiles.append(Proyectil(jugador.x + jugador.ancho // 2 - 2, jugador.y))
            ultimo_disparo = tiempo_actual
        
        # Actualizar proyectiles
        for proyectil in proyectiles[:]:
            proyectil.mover()
            if proyectil.fuera_pantalla():
                proyectiles.remove(proyectil)
        
        # Actualizar enemigos
        for enemigo in enemigos[:]:
            if enemigo.tipo == "kamikaze":
                enemigo.mover(jugador.x + jugador.ancho // 2, jugador.y)
            else:
                enemigo.mover()
            
            if estado['poder_activo'] == "ralentizar":
                enemigo.y -= enemigo.velocidad * 0.5
            
            if enemigo.fuera_pantalla():
                enemigos.remove(enemigo)
                estado['vidas'] -= 1
        
        # Actualizar power-ups
        for power_up in power_ups[:]:
            power_up.mover()
            if power_up.fuera_pantalla():
                power_ups.remove(power_up)
        
        # Colisiones
        if estado['poder_activo'] == "escudo":
            puntaje_ganado, _, nuevos_power_ups, poder_aplicado = manejar_colisiones(
                jugador, proyectiles, enemigos, power_ups
            )
        else:
            puntaje_ganado, vidas_perdidas, nuevos_power_ups, poder_aplicado = manejar_colisiones(
                jugador, proyectiles, enemigos, power_ups
            )
            estado['vidas'] -= vidas_perdidas
        
        estado['puntaje'] += puntaje_ganado
        power_ups.extend(nuevos_power_ups)
        
        if poder_aplicado:
            estado['poder_activo'] = poder_aplicado
            estado['tiempo_poder'] = pygame.time.get_ticks()
        
        # Actualizar duración de power-ups
        actualizar_power_ups(estado)
        
        # Nueva oleada
        if len(enemigos) == 0:
            estado['oleada'] += 1
            enemigos = generar_enemigos(estado['oleada'])
        
        # Game Over
        if estado['vidas'] <= 0:
            mejores = cargar_mejores_puntajes()
            mejores = guardar_puntaje(estado['puntaje'], mejores)
            resultado = game_over(pantalla, fuente, fuente_pequena, estado['puntaje'], estado['oleada'])
            return resultado
        
        # Dibujar
        pantalla.fill(NEGRO)
        
        # Fondo de estrellas
        for i in range(50):
            x = random.randint(0, ANCHO)
            y = random.randint(0, ALTO)
            pygame.draw.circle(pantalla, BLANCO, (x, y), 1)
        
        jugador.dibujar(pantalla)
        
        for proyectil in proyectiles:
            proyectil.dibujar(pantalla)
        
        for enemigo in enemigos:
            enemigo.dibujar(pantalla)
        
        for power_up in power_ups:
            power_up.dibujar(pantalla, fuente_pequena)
        
        dibujar_hud(pantalla, estado['puntaje'], estado['vidas'], estado['oleada'], 
                   estado['poder_activo'], fuente_pequena)
        
        # Efecto de escudo
        if estado['poder_activo'] == "escudo":
            pygame.draw.circle(pantalla, AZUL, 
                             (jugador.x + jugador.ancho // 2, jugador.y + jugador.alto // 2), 35, 2)
        
        pygame.display.flip()

def main():
    mejores_puntajes = cargar_mejores_puntajes()
    
    while True:
        resultado = menu_principal(pantalla, fuente, fuente_pequena, mejores_puntajes)
        
        if resultado == "salir":
            break
        elif resultado == "jugar":
            resultado_juego = jugar()
            if resultado_juego == "salir":
                break
            # Recargar puntajes después de jugar
            mejores_puntajes = cargar_mejores_puntajes()
    
    pygame.quit()

if __name__ == "__main__":
    main()