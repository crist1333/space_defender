# 🚀 Space Defender

Un juego arcade de defensa espacial desarrollado en Python usando Pygame.

## 📋 Descripción

Space Defender es un juego donde controlas una nave espacial que debe defender la Tierra de oleadas progresivas de enemigos alienígenas. Enfrenta diferentes tipos de enemigos, recolecta power-ups y compite por el mejor puntaje.

## ✨ Características

### Jugabilidad
- Sistema de vidas y puntaje
- Oleadas progresivas de dificultad creciente
- Sistema de guardado de mejores puntajes (Top 5)
- Múltiples menús interactivos

### Enemigos (4 tipos)
- **Enemigo Básico** (Rojo): Movimiento recto hacia abajo - 10 puntos
- **Enemigo Zigzag** (Magenta): Movimiento ondulante lateral - 20 puntos
- **Enemigo Kamikaze** (Naranja): Persigue directamente al jugador - 30 puntos
- **Jefe** (Verde): Aparece cada 5 oleadas, más resistente - 100 puntos

### Power-Ups
- **Escudo** (S - Azul): Inmunidad temporal contra enemigos
- **Triple Disparo** (T - Naranja): Dispara tres proyectiles simultáneamente
- **Ralentizar** (R - Cyan): Reduce la velocidad de todos los enemigos

### Menús
- Menú Principal
- Instrucciones
- Mejores Puntajes
- Pausa (durante el juego)
- Game Over

## 🎮 Controles

| Tecla | Acción |
|-------|--------|
| ⬅️ ⬆️ ⬇️ ➡️ | Mover la nave |
| Espacio | Disparar |
| P | Pausar juego |
| ESC | Volver al menú |
| Enter | Seleccionar en menús |

## 🛠️ Instalación

### Requisitos Previos
- Python 3.7 o superior
- pip (gestor de paquetes de Python)

### Pasos de Instalación

1. **Crear entorno virtual**
```bash
python -m venv venv
```

2. **Activar entorno virtual**

Windows:
```bash
venv\Scripts\activate
```

Linux/Mac:
```bash
source venv/bin/activate
```

3. **Instalar dependencias**
```bash
pip install -r requirements.txt
```

4. **Ejecutar el juego**
```bash
python main.py
```

## 📦 Estructura del Proyecto
```
space_defender/
│
├── main.py              # Punto de entrada del juego
├── jugador.py           # Clase del jugador
├── proyectil.py         # Clase de proyectiles
├── enemigo.py           # Clase de enemigos
├── powerup.py           # Clase de power-ups
├── utilidades.py        # Funciones auxiliares
├── menus.py             # Sistema de menús
├── requirements.txt     # Dependencias
├── README.md            # Este archivo
└── puntajes.txt         # Guardado de puntajes (se crea automáticamente)
```

## 🎯 Objetivo del Juego

Sobrevive el mayor número de oleadas posible mientras acumulas puntos destruyendo enemigos. Cada 5 oleadas aparece un jefe que debes derrotar. ¡Compite por entrar en el Top 5 de mejores puntajes!

## 🔧 Tecnologías Utilizadas

- **Python 3.12**: Lenguaje de programación
- **Pygame 2.5.2**: Librería para desarrollo de videojuegos

## 👨‍💻 Desarrollo

### Funciones Principales

El proyecto incluye más de 15 funciones personalizadas:
- `cargar_mejores_puntajes()`: Carga puntajes guardados
- `guardar_puntaje()`: Guarda nuevo puntaje
- `generar_enemigos()`: Crea oleadas de enemigos
- `manejar_colisiones()`: Detecta y procesa colisiones
- `menu_principal()`: Muestra menú principal
- `jugar()`: Loop principal del juego
- `dibujar_hud()`: Muestra información en pantalla
- `actualizar_power_ups()`: Gestiona duración de power-ups
- `game_over()`: Pantalla de fin de juego
- `menu_pausa()`: Menú de pausa
- Y muchas más...

### Clases Implementadas

- **Jugador**: Maneja la nave del jugador
- **Proyectil**: Gestiona los disparos
- **Enemigo**: Define comportamiento de enemigos con 4 tipos diferentes
- **PowerUp**: Implementa mejoras temporales

## 🎓 Criterios de Evaluación Cumplidos

✅ Proyecto desarrollado en Python con Pygame
✅ Incluye funciones personalizadas (15+)
✅ Implementa clases (4 clases principales)
✅ Múltiples funciones y menús (5 menús diferentes)
✅ Varios tipos de enemigos (4 tipos distintos)
✅ Archivo README.md completo

## 📝 Autor

Desarrollado por: [Tu Nombre]
Proyecto educativo - Noviembre 2025

---

¡Disfruta del juego! 🚀🎮