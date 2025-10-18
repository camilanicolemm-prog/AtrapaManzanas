import pygame
import random
import math

pygame.init()
ANCHO, ALTO = 900, 600
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("atrapa manzanas - ISB Prepa Area 1")

clock = pygame.time.Clock()
FPS = 60

BG_CLARO = (240, 244, 248)
NEGRO = (20, 20, 20)
ROJO = (255, 60, 60)
AZUL = (60, 120, 220)
BLANCO = (255, 255, 255)

font_h1 = pygame.font.Font(None, 64)
font_h2 = pygame.font.Font(None, 36)

J_SIZE = 50
VEL = 6
jugador = pygame.Rect(ANCHO//2 - J_SIZE//2, ALTO - 120, J_SIZE, J_SIZE)

R = 18 

# --- Sonidos ---
pygame.mixer.init()
pygame.mixer.music.load("fondo.mp3")   # música de fondo
pygame.mixer.music.play(-1)            # se repite infinitamente
sonido_comer = pygame.mixer.Sound("eat.wav")  # sonido al comer manzana

def pos_manzana_aleatoria():
    x = random.randint(R + 20, ANCHO -(R+20))
    y = random.randint(R + 80, ALTO - (R+ 20))
    return x, y

manzana_x, manzana_y = pos_manzana_aleatoria()

puntaje = 0
META = 10 
ganaste = False


def comer_manzana():
    sonido_comer.play()  # 🔊 reproduce el sonido al atrapar la manzana

def clamp_jugador(rect):
    if rect.left < 0: rect.left = 0
    if rect.right > ANCHO: rect.right = ANCHO
    if rect.top < 0: rect.top = 0
    if rect.bottom > ALTO: rect.bottom = ALTO
    
def hay_colision_cuadro_circulo(rect, cx, cy, r):
    px = max ( rect.left, min (cx, rect.right))
    py = max( rect.top, min (cy, rect.bottom))
    dx = cx - px
    dy = cy - py
    return (dx*dx + dy*dy) <= (r*r)
   
def dibujar_hud(): 
    barra = pygame.Rect(0, 0, ANCHO, 64)
    pygame.draw.rect(pantalla, BLANCO, barra)
    pygame.draw.line(pantalla, (220,220,220), (0,64), (ANCHO,64), 2)
    t1 = font_h2.render(f"puntaje: {puntaje}/{META}", True, NEGRO)
    pantalla.blit(t1,(20,20))
    t2 = font_h2.render("flechas:mover / R: reintentar / Esc: salir", True, (80,80,80))
    pantalla.blit(t2, (ANCHO - t2.get_width() - 20, 20))

def dibujar_escena():
    pantalla.fill(BG_CLARO)
    dibujar_hud()
    pygame.draw.rect(pantalla, AZUL, jugador, border_radius=6)
    pygame.draw.circle(pantalla, ROJO, (manzana_x, manzana_y), R)
    pygame.draw.circle(pantalla, (255, 120, 120), (manzana_x - 5, manzana_y - 5), max (6, R//3))
         
    if ganaste:
        msg = font_h1.render("¡Ganaste!", True, ROJO)
        sub = font_h1.render("Pulsa R para jugar de nuevo o Esc para salir",True, NEGRO)
        pantalla.blit(msg, ((ANCHO -msg.get_width()) //2, ALTO // 2-50))
        pantalla.blit(sub, ((ANCHO - sub.get_width()) // 2, ALTO // 2 + 20))
             
# ---------------- Bucle principal ----------------
ejecutando =True
while ejecutando:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            ejecutando = False
        elif e.type == pygame.KEYDOWN:
            if e.key == pygame.K_ESCAPE:
                ejecutando = False
            if e.key == pygame.K_r:
                puntaje = 0
                ganaste = False
                jugador.x = ANCHO // 2- J_SIZE // 2
                jugador.y = ALTO - 120
                manzana_x, manzana_y = pos_manzana_aleatoria()

    teclas = pygame.key.get_pressed()
    if not ganaste:
        if teclas [pygame.K_LEFT]:
            jugador.x -= VEL
        if teclas [pygame.K_RIGHT]:
            jugador.x += VEL
        if teclas [pygame.K_UP]:
            jugador.y -= VEL
        if teclas [pygame.K_DOWN]:
            jugador.y += VEL
                        
        clamp_jugador(jugador)
        if hay_colision_cuadro_circulo(jugador, manzana_x, manzana_y, R):
            puntaje += 1
            comer_manzana()
            if puntaje >= META:
                ganaste = True
            else:
                manzana_x, manzana_y = pos_manzana_aleatoria()
                                
    dibujar_escena()
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
