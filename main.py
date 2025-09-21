import pygame
import os
import random

pygame.init()

SCREEN_HEIGHT = 600
SCREEN_WIDTH = 1100
SCREEN = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

RUNNING = [pygame.image.load(os.path.join("Assets/Cat", "CatRun1.png")),
           pygame.image.load(os.path.join("Assets/Cat", "CatRun2.png"))]
JUMPING = pygame.image.load(os.path.join("Assets/Cat", "CatJump.png"))
DUCKING = [pygame.image.load(os.path.join("Assets/Cat", "CatDuck1.png")),
           pygame.image.load(os.path.join("Assets/Cat", "CatDuck2.png"))]

SMALL_OBJECT = [pygame.image.load(os.path.join("Assets/Object", "SmallObject1.png")),
                pygame.image.load(os.path.join("Assets/Object", "SmallObject2.png")),
                pygame.image.load(os.path.join("Assets/Object", "SmallObject3.png"))]
LARGE_OBJECT = [pygame.image.load(os.path.join("Assets/Object", "LargeObject1.png")),
                pygame.image.load(os.path.join("Assets/Object", "LargeObject2.png")),
                pygame.image.load(os.path.join("Assets/Object", "LargeObject3.png"))]

VASSOURA = [pygame.image.load(os.path.join("Assets/Vassoura", "Vassoura1.png")),
        pygame.image.load(os.path.join("Assets/Vassoura", "Vassoura2.png"))]

CLOUD = pygame.image.load(os.path.join("Assets/Other", "Cloud.png"))

BG = pygame.image.load(os.path.join("Assets/Other", "Track.png"))


X_POS = 80
Y_POS = 310
Y_POS_DUCK = 340
JUMP_VEL = 8.5

def inicializar_gato():
    gato = {
        'run_img': RUNNING,
        'jump_img': JUMPING,
        'duck_img': DUCKING,
        
        'is_ducking': False,
        'is_running': True,
        'is_jumping': False,
        
        'step_index': 0,
        'jump_vel': JUMP_VEL,
        
        'image': None,
        'rect': None
    }
    gato['image'] = gato['run_img'][0]
    gato['rect'] = gato['image'].get_rect()
    gato['rect'].x = X_POS
    gato['rect'].y = Y_POS 
    return gato

def run(gato):
    """Atualiza o estado do gato para o de 'correndo'."""
    gato['image'] = gato['run_img'][gato['step_index'] // 5]
    gato['rect'] = gato['image'].get_rect()
    gato['rect'].x = X_POS
    gato['rect'].y = Y_POS
    gato['step_index'] += 1

def duck(gato):
    """Atualiza o estado do gato para o de 'agachado'."""
    gato['image'] = gato['duck_img'][gato['step_index'] // 5]
    gato['rect'] = gato['image'].get_rect()
    gato['rect'].x = X_POS
    gato['rect'].y = Y_POS_DUCK
    gato['step_index'] += 1

def jump(gato):
    """Atualiza o estado do gato para o de 'pulando'."""
    gato['image'] = gato['jump_img']
    if gato['is_jumping']:
        gato['rect'].y -= gato['jump_vel'] * 4
        gato['jump_vel'] -= 0.8
    if gato['jump_vel'] < -JUMP_VEL:
        gato['is_jumping'] = False
        gato['jump_vel'] = JUMP_VEL

def update(gato, user_input):
    """Atualiza o estado do gato com base na entrada do usuário."""
    # 1. Determina o estado com base na entrada do usuário
    if user_input[pygame.K_UP] and not gato['is_jumping']:
        gato['is_ducking'] = False
        gato['is_running'] = False
        gato['is_jumping'] = True
    elif user_input[pygame.K_DOWN] and not gato['is_jumping']:
        gato['is_ducking'] = True
        gato['is_running'] = False
        gato['is_jumping'] = False
    elif not (gato['is_jumping'] or user_input[pygame.K_DOWN]):
        gato['is_ducking'] = False
        gato['is_running'] = True
        gato['is_jumping'] = False

    # 2. Executa a ação correspondente ao estado atual
    if gato['is_ducking']:
        duck(gato)
    if gato['is_running']:
        run(gato)
    if gato['is_jumping']:
        jump(gato)

    # 3. Reseta o índice da animação se necessário
    if gato['step_index'] >= 10:
        gato['step_index'] = 0

def draw(gato, SCREEN):
    """Desenha o gato na tela."""
    SCREEN.blit(gato['image'], (gato['rect'].x, gato['rect'].y))

clouds = []
def create_cloud():
    """
    Cria um dicionário representando uma nova nuvem com valores iniciais.
    Equivalente ao `__init__` da classe.
    """
    cloud = {
        'x': SCREEN_WIDTH + random.randint(800, 1000),
        'y': random.randint(50, 100),
        'image': CLOUD,
        'width': CLOUD.get_width()
    }
    return cloud

def update_cloud(cloud):
    """
    Atualiza a posição da nuvem.
    Equivalente ao método `update`.
    """
    cloud['x'] -= game_speed
    # Se a nuvem saiu completamente da tela pela esquerda
    if cloud['x'] < -cloud['width']:
        # Reposiciona a nuvem na direita com novos valores aleatórios
        cloud['x'] = SCREEN_WIDTH + random.randint(2500, 3000)
        cloud['y'] = random.randint(50, 100)

def draw_cloud(cloud):
    SCREEN.blit(cloud['image'], (cloud['x'], cloud['y']))


# --- Populando a lista com algumas nuvens iniciais ---
for _ in range(1):
    clouds.append(create_cloud())

def main():
    global game_speed
    run = True
    clock = pygame.time.Clock()
    player = inicializar_gato()
    game_speed = 14
    
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

        SCREEN.fill((255, 255, 255))
        user_input = pygame.key.get_pressed()

        # Atualiza a lógica do gato
        update(player, user_input)
        # Desenha o gato na tela
        draw(player, SCREEN)

        for cloud in clouds:
            update_cloud(cloud)
            draw_cloud(cloud)

        clock.tick(30)
        pygame.display.update()

main()
   
