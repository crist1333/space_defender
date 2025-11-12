import pygame

ALTO = 600
AZUL = (0, 100, 255)
NARANJA = (255, 165, 0)
CYAN = (0, 255, 255)
BLANCO = (255, 255, 255)

class PowerUp:
    def __init__(self, x, y, tipo):
        self.x = x
        self.y = y
        self.ancho = 25
        self.alto = 25
        self.tipo = tipo
        self.velocidad = 2
        
        if tipo == "escudo":
            self.color = AZUL
        elif tipo == "triple":
            self.color = NARANJA
        elif tipo == "ralentizar":
            self.color = CYAN
    
    def mover(self):
        self.y += self.velocidad
    
    def dibujar(self, pantalla, fuente_pequena):
        pygame.draw.circle(pantalla, self.color, (int(self.x), int(self.y)), self.ancho // 2)
        # Letra del power-up
        if self.tipo == "escudo":
            letra = fuente_pequena.render("S", True, BLANCO)
        elif self.tipo == "triple":
            letra = fuente_pequena.render("T", True, BLANCO)
        else:
            letra = fuente_pequena.render("R", True, BLANCO)
        pantalla.blit(letra, (self.x - 7, self.y - 10))
    
    def fuera_pantalla(self):
        return self.y > ALTO
    
    def get_rect(self):
        return pygame.Rect(self.x - self.ancho // 2, self.y - self.alto // 2, self.ancho, self.alto)