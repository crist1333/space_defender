import pygame

ANCHO = 800
ALTO = 600
NEGRO = (0, 0, 0)
BLANCO = (255, 255, 255)
AMARILLO = (255, 255, 0)
ROJO = (255, 0, 0)

def dibujar_texto(pantalla, texto, x, y, fuente, color=BLANCO):
    superficie = fuente.render(texto, True, color)
    rect = superficie.get_rect()
    rect.center = (x, y)
    pantalla.blit(superficie, rect)

def dibujar_hud(pantalla, puntaje, vidas, oleada, poder_activo, fuente_pequena):
    # Puntaje
    texto_puntaje = fuente_pequena.render(f"Puntaje: {puntaje}", True, BLANCO)
    pantalla.blit(texto_puntaje, (10, 10))
    
    # Vidas
    texto_vidas = fuente_pequena.render(f"Vidas: {vidas}", True, BLANCO)
    pantalla.blit(texto_vidas, (10, 40))
    
    # Oleada
    texto_oleada = fuente_pequena.render(f"Oleada: {oleada}", True, BLANCO)
    pantalla.blit(texto_oleada, (10, 70))
    
    # Power-up activo
    if poder_activo:
        texto_poder = fuente_pequena.render(f"Power: {poder_activo}", True, AMARILLO)
        pantalla.blit(texto_poder, (10, 100))

def menu_principal(pantalla, fuente, fuente_pequena, mejores_puntajes):
    opciones = ["JUGAR", "INSTRUCCIONES", "MEJORES PUNTAJES", "SALIR"]
    seleccion = 0
    
    while True:
        pantalla.fill(NEGRO)
        
        # Título
        dibujar_texto(pantalla, "SPACE DEFENDER", ANCHO // 2, 100, fuente)
        
        # Opciones
        for i, opcion in enumerate(opciones):
            color = AMARILLO if i == seleccion else BLANCO
            dibujar_texto(pantalla, opcion, ANCHO // 2, 250 + i * 60, fuente_pequena, color)
        
        # Instrucciones de navegación
        dibujar_texto(pantalla, "Flechas: Navegar | Enter: Seleccionar", ANCHO // 2, 550, fuente_pequena)
        
        pygame.display.flip()
        
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return "salir"
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_UP:
                    seleccion = (seleccion - 1) % len(opciones)
                elif evento.key == pygame.K_DOWN:
                    seleccion = (seleccion + 1) % len(opciones)
                elif evento.key == pygame.K_RETURN:
                    if seleccion == 0:
                        return "jugar"
                    elif seleccion == 1:
                        mostrar_instrucciones(pantalla, fuente, fuente_pequena)
                    elif seleccion == 2:
                        mostrar_mejores_puntajes(pantalla, fuente, fuente_pequena, mejores_puntajes)
                    elif seleccion == 3:
                        return "salir"

def mostrar_instrucciones(pantalla, fuente, fuente_pequena):
    esperando = True
    while esperando:
        pantalla.fill(NEGRO)
        
        dibujar_texto(pantalla, "INSTRUCCIONES", ANCHO // 2, 50, fuente)
        
        instrucciones = [
            "Flechas: Mover nave",
            "Espacio: Disparar",
            "P: Pausa",
            "ESC: Volver al menu",
            "",
            "ENEMIGOS:",
            "Rojo: Basico - 10 pts",
            "Magenta: Zigzag - 20 pts",
            "Naranja: Kamikaze - 30 pts",
            "Verde: Jefe - 100 pts",
            "",
            "POWER-UPS:",
            "S (Azul): Escudo",
            "T (Naranja): Triple disparo",
            "R (Cyan): Ralentizar enemigos"
        ]
        
        for i, linea in enumerate(instrucciones):
            dibujar_texto(pantalla, linea, ANCHO // 2, 120 + i * 30, fuente_pequena)
        
        dibujar_texto(pantalla, "Presiona ESC para volver", ANCHO // 2, 560, fuente_pequena, AMARILLO)
        
        pygame.display.flip()
        
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                exit()
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    esperando = False

def mostrar_mejores_puntajes(pantalla, fuente, fuente_pequena, mejores_puntajes):
    esperando = True
    while esperando:
        pantalla.fill(NEGRO)
        
        dibujar_texto(pantalla, "MEJORES PUNTAJES", ANCHO // 2, 80, fuente)
        
        if mejores_puntajes:
            for i, puntaje_top in enumerate(mejores_puntajes):
                dibujar_texto(pantalla, f"{i + 1}. {puntaje_top}", ANCHO // 2, 180 + i * 50, fuente_pequena)
        else:
            dibujar_texto(pantalla, "No hay puntajes aun", ANCHO // 2, 250, fuente_pequena)
        
        dibujar_texto(pantalla, "Presiona ESC para volver", ANCHO // 2, 550, fuente_pequena, AMARILLO)
        
        pygame.display.flip()
        
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                exit()
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    esperando = False

def menu_pausa(pantalla, fuente, fuente_pequena):
    opciones = ["CONTINUAR", "REINICIAR", "MENU PRINCIPAL"]
    seleccion = 0
    
    while True:
        # Dibujar con overlay oscuro
        overlay = pygame.Surface((ANCHO, ALTO))
        overlay.set_alpha(200)
        overlay.fill(NEGRO)
        pantalla.blit(overlay, (0, 0))
        
        dibujar_texto(pantalla, "PAUSA", ANCHO // 2, 150, fuente, AMARILLO)
        
        for i, opcion in enumerate(opciones):
            color = AMARILLO if i == seleccion else BLANCO
            dibujar_texto(pantalla, opcion, ANCHO // 2, 250 + i * 60, fuente_pequena, color)
        
        pygame.display.flip()
        
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return "salir"
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_UP:
                    seleccion = (seleccion - 1) % len(opciones)
                elif evento.key == pygame.K_DOWN:
                    seleccion = (seleccion + 1) % len(opciones)
                elif evento.key == pygame.K_RETURN or evento.key == pygame.K_p:
                    if seleccion == 0:
                        return "continuar"
                    elif seleccion == 1:
                        return "reiniciar"
                    elif seleccion == 2:
                        return "menu"

def game_over(pantalla, fuente, fuente_pequena, puntaje, oleada):
    esperando = True
    while esperando:
        pantalla.fill(NEGRO)
        
        dibujar_texto(pantalla, "GAME OVER", ANCHO // 2, 200, fuente, ROJO)
        dibujar_texto(pantalla, f"Puntaje Final: {puntaje}", ANCHO // 2, 280, fuente_pequena)
        dibujar_texto(pantalla, f"Oleadas Completadas: {oleada - 1}", ANCHO // 2, 320, fuente_pequena)
        dibujar_texto(pantalla, "Presiona ENTER para volver al menu", ANCHO // 2, 450, fuente_pequena, AMARILLO)
        
        pygame.display.flip()
        
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return "salir"
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_RETURN:
                    return "menu"