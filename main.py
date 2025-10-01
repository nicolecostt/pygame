import pygame
import os
import random
import sys

pygame.init()

SCREEN_HEIGHT = 600
SCREEN_WIDTH = 1100
SCREEN = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

RUNNING = [pygame.image.load(os.path.join("Assets/Cat", "CatRun1.png")),
           pygame.image.load(os.path.join("Assets/Cat", "CatRun2.png"))]
JUMPING = pygame.image.load(os.path.join("Assets/Cat", "CatJump.png"))
DUCKING = [pygame.image.load(os.path.join("Assets/Cat", "CatDuck1.png")),
           pygame.image.load(os.path.join("Assets/Cat", "CatDuck2.png"))]
SITTING = pygame.image.load(os.path.join("Assets/Cat", "CatIDLE.png"))

SMALL_OBJECT = [pygame.image.load(os.path.join("Assets/Object", "SmallObject1.png")),
                pygame.image.load(os.path.join("Assets/Object", "SmallObject2.png")),
                pygame.image.load(os.path.join("Assets/Object", "SmallObject3.png"))]
LARGE_OBJECT = [pygame.image.load(os.path.join("Assets/Object", "LargeObject1.png")),
                pygame.image.load(os.path.join("Assets/Object", "LargeObject2.png")),
                pygame.image.load(os.path.join("Assets/Object", "LargeObject3.png"))]

VASSOURA = [pygame.image.load(os.path.join("Assets/Vassoura", "Vassoura1.png")),
        pygame.image.load(os.path.join("Assets/Vassoura", "Vassoura2.png"))]

CLOUD = pygame.image.load(os.path.join("Assets/Other", "Cloud.png"))

BG = pygame.image.load(os.path.join("Assets/Other", "Background.png"))


X_POS = 80
Y_POS = 360
Y_POS_DUCK = 380
JUMP_VEL = 10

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

obstacles = []

def create_small_object():
    """Cria um dicionário representando um SmallObject."""
    img_type = random.randint(0, 2)
    image = SMALL_OBJECT[img_type]
    
    obstacle = {
        'type_id': 'small', # Identificador para a lógica de desenho/update
        'image_list': SMALL_OBJECT,
        'image_index': img_type, # Equivalente ao `self.type`
        'rect': image.get_rect(topleft=(SCREEN_WIDTH, 390))
    }
    return obstacle

def create_large_object():
    """Cria um dicionário representando um LargeObject."""
    img_type = random.randint(0, 2)
    image = LARGE_OBJECT[img_type]
    
    obstacle = {
        'type_id': 'large',
        'image_list': LARGE_OBJECT,
        'image_index': img_type,
        'rect': image.get_rect(topleft=(SCREEN_WIDTH, 350))
    }
    return obstacle

def create_vassoura():
    """Cria um dicionário representando uma Vassoura."""
    image = VASSOURA[0] # Imagem inicial
    
    obstacle = {
        'type_id': 'vassoura',
        'image_list': VASSOURA, # Lista de frames da animação
        'image_index': 0, # Não usado para escolher o tipo, mas sim para a animação
        'rect': image.get_rect(topleft=(SCREEN_WIDTH, 315)),
        'animation_index': 0 # Atributo extra, equivalente ao `self.index`
    }
    return obstacle

def update_obstacles(obstacle_list):
    """
    Move todos os obstáculos e remove os que saíram da tela.
    Retorna uma nova lista com os obstáculos ativos.
    """
    active_obstacles = []
    for obstacle in obstacle_list:
        obstacle['rect'].x -= game_speed
        # Se o obstáculo ainda está na tela, mantenha-o na lista
        if obstacle['rect'].right > 0:
            active_obstacles.append(obstacle)
            
    return active_obstacles

def draw_obstacles(obstacle_list, screen):
    """
    Desenha todos os obstáculos, aplicando a lógica correta para cada tipo.
    Isto substitui o polimorfismo (métodos `draw` diferentes).
    """
    for obstacle in obstacle_list:
        # Aqui, verificamos o tipo para decidir como desenhar
        if obstacle['type_id'] == 'vassoura':
            # Lógica de desenho da Vassoura (com animação)
            # Pega o frame correto da animação
            image_to_draw = obstacle['image_list'][obstacle['animation_index'] // 5]
            screen.blit(image_to_draw, obstacle['rect'])
            
            # Atualiza o índice da animação
            obstacle['animation_index'] += 1
            if obstacle['animation_index'] >= 10: # 2 frames, 5 ticks cada
                obstacle['animation_index'] = 0
        else:
            # Lógica de desenho padrão para 'small' e 'large'
            image_to_draw = obstacle['image_list'][obstacle['image_index']]
            screen.blit(image_to_draw, obstacle['rect'])

# --- Populando a lista com algumas nuvens iniciais ---
for _ in range(1):
    clouds.append(create_cloud())

def main():
    global game_speed, x_pos_bg, y_pos_bg, points
    run = True
    clock = pygame.time.Clock()
    player = inicializar_gato()
    spawn_timer = 0
    game_speed = 14
    x_pos_bg = 0
    y_pos_bg = 0
    points = 0
    font = pygame.font.Font('C:\\Users\\Nicole\\OneDrive\\Área de Trabalho\\pygame\\Assets\\Font\\Minecraftia-Regular.ttf', 20)
    obstacles = []
    death_count = 0

    def score():
        global points, game_speed
        points += 1
        if points % 100 == 0:
            game_speed += 1
        text = font.render("Score: " + str(points), True, (0, 0, 0))
        textRect = text.get_rect()
        textRect.center = (1000, 40)
        SCREEN.blit(text, textRect)

    def background():
        global x_pos_bg, y_pos_bg
        image_width = BG.get_width()
        SCREEN.blit(BG, (x_pos_bg, y_pos_bg))
        SCREEN.blit(BG, (image_width + x_pos_bg, y_pos_bg))
        if x_pos_bg <= -image_width:
            SCREEN.blit(BG, (image_width + x_pos_bg, y_pos_bg))
            x_pos_bg = 0
        x_pos_bg -= game_speed

    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

        SCREEN.fill((255, 255, 255))
        user_input = pygame.key.get_pressed()

        background()

        # Atualiza a lógica do gato
        update(player, user_input)
        # Desenha o gato na tela
        draw(player, SCREEN)


        for cloud in clouds:
            update_cloud(cloud)
            draw_cloud(cloud)

        score()

        if not obstacles or spawn_timer <= 0:
            choice = random.choice(['small', 'large', 'vassoura'])
            if choice == 'small':
                obstacles.append(create_small_object())
            elif choice == 'large':
                obstacles.append(create_large_object())
            else:
                obstacles.append(create_vassoura())
            spawn_timer = random.randint(50, 120) # Define um tempo para o próximo obstáculo
        spawn_timer -= 1

        obstacles = update_obstacles(obstacles) 
        draw_obstacles(obstacles, SCREEN)
        if player['rect'].colliderect(obstacles[0]['rect']) if obstacles else False:
            pygame.time.delay(2000)
            death_count += 1
            menu(death_count)

        clock.tick(30)
        pygame.display.update()

def menu(death_count):
    global points
    run = True
    while run:
        SCREEN.blit(BG, (0, 0))
        font = pygame.font.Font('C:\\Users\\Nicole\\OneDrive\\Área de Trabalho\\pygame\\Assets\\Font\\Minecraftia-Regular.ttf', 30)

        if death_count == 0:
            text = font.render("Pressione para iniciar", True, (0, 0, 0))
        elif death_count > 0:
            text = font.render("Pressione para reiniciar", True, (0, 0, 0))
            score = font.render("Score: " + str(points), True, (0, 0, 0))
            scoreRect = score.get_rect()
            scoreRect.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50)
            SCREEN.blit(score, scoreRect)
        textRect = text.get_rect()
        textRect.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
        SCREEN.blit(text, textRect)
        gato_rect = SITTING.get_rect()
        gato_rect.center = (80, 400) 
        SCREEN.blit(SITTING, gato_rect)
        pygame.display.update()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                pygame.quit() #  fecha a janela do Pygame e libera recursos gráficos.
                sys.exit() # encerra o programa Python.
            if event.type == pygame.KEYDOWN:
                main()

menu(death_count=0)
   
