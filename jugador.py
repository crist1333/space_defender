import pygame

# Constantes
ANCHO = 800
ALTO = 600
CYAN = (0, 255, 255)
BLANCO = (255, 255, 255)

class Jugador:
    def __init__(self):
        self.x = ANCHO // 2
        self.y = ALTO - 80
        self.ancho = 40
        self.alto = 40
        self.velocidad = 5
        self.color = CYAN
        
    def mover(self, teclas):
        if teclas[pygame.K_LEFT] and self.x > 0:
            self.x -= self.velocidad
        if teclas[pygame.K_RIGHT] and self.x < ANCHO - self.ancho:
            self.x += self.velocidad
        if teclas[pygame.K_UP] and self.y > ALTO // 2:
            self.y -= self.velocidad
        if teclas[pygame.K_DOWN] and self.y < ALTO - self.alto:
            self.y += self.velocidad
    
    def dibujar(self, pantalla):
        # Cuerpo de la nave
        pygame.draw.polygon(pantalla, self.color, [
            (self.x + self.ancho // 2, self.y),
            (self.x, self.y + self.alto),
            (self.x + self.ancho, self.y + self.alto)
        ])
        # Detalle de la nave
        pygame.draw.circle(pantalla, BLANCO, (self.x + self.ancho // 2, self.y + 20), 5)
    
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.ancho, self.alto)