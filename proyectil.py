import pygame

AMARILLO = (255, 255, 0)
NARANJA = (255, 165, 0)

class Proyectil:
    def __init__(self, x, y, tipo="normal"):
        self.x = x
        self.y = y
        self.ancho = 4
        self.alto = 15
        self.velocidad = 10
        self.tipo = tipo
        self.color = AMARILLO if tipo == "normal" else NARANJA
        
    def mover(self):
        self.y -= self.velocidad
        
    def dibujar(self, pantalla):
        pygame.draw.rect(pantalla, self.color, (self.x, self.y, self.ancho, self.alto))
        
    def fuera_pantalla(self):
        return self.y < 0
    
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.ancho, self.alto)