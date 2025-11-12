import pygame
import math

ALTO = 600
ROJO = (255, 0, 0)
VERDE = (0, 255, 0)
MAGENTA = (255, 0, 255)
NARANJA = (255, 165, 0)
BLANCO = (255, 255, 255)

class Enemigo:
    def __init__(self, x, y, tipo="basico"):
        self.x = x
        self.y = y
        self.ancho = 30
        self.alto = 30
        self.tipo = tipo
        self.vidas = 1
        self.tiempo = 0
        
        if tipo == "basico":
            self.velocidad = 1
            self.color = ROJO
            self.puntos = 10
        elif tipo == "zigzag":
            self.velocidad = 1
            self.color = MAGENTA
            self.puntos = 20
            self.amplitud = 50
        elif tipo == "kamikaze":
            self.velocidad = 1.5
            self.color = NARANJA
            self.puntos = 30
        elif tipo == "jefe":
            self.velocidad = 0.5
            self.color = VERDE
            self.ancho = 60
            self.alto = 60
            self.vidas = 10
            self.puntos = 100
    
    def mover(self, jugador_x=None, jugador_y=None):
        self.tiempo += 1
        
        if self.tipo == "basico":
            self.y += self.velocidad
        elif self.tipo == "zigzag":
            self.y += self.velocidad
            self.x += math.sin(self.tiempo * 0.1) * 3
        elif self.tipo == "kamikaze" and jugador_x and jugador_y:
            dx = jugador_x - self.x
            dy = jugador_y - self.y
            distancia = math.sqrt(dx**2 + dy**2)
            if distancia > 0:
                self.x += (dx / distancia) * self.velocidad
                self.y += (dy / distancia) * self.velocidad
        elif self.tipo == "jefe":
            self.y += self.velocidad
            if self.y > 100:
                self.x += math.sin(self.tiempo * 0.05) * 2
    
    def dibujar(self, pantalla):
        if self.tipo == "jefe":
            # Dibujar jefe más grande
            pygame.draw.rect(pantalla, self.color, (self.x, self.y, self.ancho, self.alto))
            pygame.draw.circle(pantalla, BLANCO, (int(self.x + self.ancho // 3), int(self.y + 15)), 8)
            pygame.draw.circle(pantalla, BLANCO, (int(self.x + 2 * self.ancho // 3), int(self.y + 15)), 8)
            # Barra de vida del jefe
            barra_ancho = self.ancho
            barra_vida = (self.vidas / 10) * barra_ancho
            pygame.draw.rect(pantalla, ROJO, (self.x, self.y - 10, barra_ancho, 5))
            pygame.draw.rect(pantalla, VERDE, (self.x, self.y - 10, barra_vida, 5))
        else:
            pygame.draw.rect(pantalla, self.color, (self.x, self.y, self.ancho, self.alto))
            # Ojos del enemigo
            pygame.draw.circle(pantalla, BLANCO, (int(self.x + 10), int(self.y + 10)), 4)
            pygame.draw.circle(pantalla, BLANCO, (int(self.x + 20), int(self.y + 10)), 4)
    
    def fuera_pantalla(self):
        return self.y > ALTO
    
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.ancho, self.alto)