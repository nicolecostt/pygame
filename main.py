import pygame
import os
import random
import sys

pygame.init()  # inicializa todos os módulos do Pygame

SCREEN_HEIGHT = 600  # largura de 600 pixels
SCREEN_WIDTH = 1100  # altura de 1100 pixels
# cria a tela do jogo baseada nas dimensões (altura e largura)
SCREEN = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

# o jogo carrega várias imagens da pasta "assets", criando listas para diferentes animações
# a funcao os.path.join é usada para garantir que os caminhos dos arquivos funcionem em diferentes sistemas operacionais
# a função junta os componentes usando o separador correto para o sistema operacional atual
RUNNING = [pygame.image.load(os.path.join("Assets/Cat", "CatRun1.png")),
           pygame.image.load(os.path.join("Assets/Cat", "CatRun2.png"))]
JUMPING = pygame.image.load(os.path.join("Assets/Cat", "CatJump.png"))
DUCKING = [pygame.image.load(os.path.join("Assets/Cat", "CatDuck1.png")),
           pygame.image.load(os.path.join("Assets/Cat", "CatDuck2.png"))]
SITTING = pygame.image.load(os.path.join("Assets/Cat", "CatIDLE.png"))
DEAD = pygame.image.load(os.path.join("Assets/Cat", "CatDead2.png"))

SMALL_OBJECT = [pygame.image.load(os.path.join("Assets/Object", "SmallObject1.png")),
                pygame.image.load(os.path.join(
                    "Assets/Object", "SmallObject2.png")),
                pygame.image.load(os.path.join("Assets/Object", "SmallObject3.png"))]
LARGE_OBJECT = [pygame.image.load(os.path.join("Assets/Object", "LargeObject1.png")),
                pygame.image.load(os.path.join(
                    "Assets/Object", "LargeObject2.png")),
                pygame.image.load(os.path.join("Assets/Object", "LargeObject3.png"))]

VASSOURA = [pygame.image.load(os.path.join("Assets/Vassoura", "Vassoura1.png")),
            pygame.image.load(os.path.join("Assets/Vassoura", "Vassoura2.png"))]

BG = pygame.image.load(os.path.join("Assets/Other", "Background.png"))

'''sounds'''
# pygame.mixer.sound é usado para carregar arquivos de som em uma variável
# isso permite que o som seja trocado durante o jogo
start_sound = pygame.mixer.Sound('Sound/start.mp3')
jump_sound = pygame.mixer.Sound('Sound/jump.mp3')
lose_sound = pygame.mixer.Sound('Sound/lose.mp3')
soundtrack = pygame.mixer.Sound('Sound/soundtrack.mp3')
soundtrack.set_volume(0.1)
jump_sound.set_volume(0.7)
lose_sound.set_volume(1.2)
start_sound.set_volume(1.0)


X_POS = 80  # define a posição horizontal fixa do gato. sempre está a 80 pixels da borda esquerda
Y_POS = 360  # define a posição vertical do gato, mas só quando ele está parado ou correndo no chão
Y_POS_DUCK = 380  # define a posição vertical do gato quando ele está agachado. 380 pixels da borda superior
JUMP_VEL = 10  # define a velocidade inicial do pulo do gato. controla a altura e a duração do pulo


def inicializar_gato():
    # cria um dicionário representando o gato com valores iniciais
    gato = {
        # listas de imagens para diferentes estados do gato
        'run_img': RUNNING,
        'jump_img': JUMPING,
        'duck_img': DUCKING,

        # são flags booleanos que indicam o estado atual do gato
        # controlam o estado atual do gato
        'is_ducking': False,
        'is_running': True,  # no inicio do jogo, o gato começa correndo
        'is_jumping': False,

        # contador numérico usado para percorrer as imagens de animação
        'step_index': 0,
        # armazena a velocidade atual do pulo, começa com o valor inicial JUMP_VEL
        'jump_vel': JUMP_VEL,

        # armazena a imagem atual do gato e seu retângulo de colisão
        'image': None,  # guarda a imagem que vai ser desenhada na tela
        'rect': None  # guarda um obj pygame.Rect que define a posição e o tamanho do gato na tela, usado para colisões
    }
    # imagem inicial do gato definida como a primeira imagem da animação de corrida
    gato['image'] = gato['run_img'][0]
    # um retangulo de colisão é criado com base nas dimensões da imagem inicial
    gato['rect'] = gato['image'].get_rect()
    # precisa-se definir as posicões do retangulo, pois o get_rect() cria na posição (0,0) por padrão
    gato['rect'].x = X_POS  # a posição horizontal do retângulo é fixada em X_POS
    gato['rect'].y = Y_POS  # a posição vertical do retângulo é fixada em Y_POS
    return gato

# as funcões abaixo manipulam o dicionário do gato para atualizar seu estado e imagem com base na entrada do usuário


def run(gato):
    """Atualiza o estado do gato para o de 'correndo'."""
    gato['image'] = gato['run_img'][gato['step_index'] //
                                    # step_index // 5 alterna entre 0 e 1 a cada 5 frames (obj de deixar a animação mais lenta que a lógica do jogo)
                                    5]
    # atualiza o retângulo de colisão com base na nova imagem
    gato['rect'] = gato['image'].get_rect()
    # isso garante que o gato permaneça na posição horizontal correta
    gato['rect'].x = X_POS
    # isso garante que o gato permaneça na posição vertical correta
    gato['rect'].y = Y_POS
    # isso q faz a animação progredir, cada vez que a função run é chamada, o índice da animação aumenta em 1, fazendo o gato alternar entre as imagens de corrida
    gato['step_index'] += 1


def duck(gato):
    """Atualiza o estado do gato para o de 'agachado'."""
    gato['image'] = gato['duck_img'][gato['step_index'] // 5]
    gato['rect'] = gato['image'].get_rect()
    gato['rect'].x = X_POS
    # sua posição vertical é ajustada para Y_POS_DUCK, da o efeito visual de agachar
    gato['rect'].y = Y_POS_DUCK
    gato['step_index'] += 1


def jump(gato):
    """Atualiza o estado do gato para o de 'pulando'."""
    gato['image'] = gato['jump_img']
    # o gato só pula se a flag is_jumping for True
    if gato['is_jumping']:
        # move o gato para cima, subtraindo da coordenada y. multiplica por 4 para um movimento mais perceptível
        gato['rect'].y -= gato['jump_vel'] * 4
        # simula a gravidade, reduzindo a velocidade do pulo a cada frame
        gato['jump_vel'] -= 0.8
    # quando a velocidade do pulo fica menor que o negativo da velocidade inicial, o gato aterrissa no chão
    if gato['jump_vel'] < -JUMP_VEL:
        gato['is_jumping'] = False
        # redefine a vel do pulo para seu valor inicial
        gato['jump_vel'] = JUMP_VEL


def update(gato, user_input):
    """Atualiza o estado do gato com base na entrada do usuário."""
    # 1. Determina o estado com base na entrada do usuário
    # a segunda condição previne pulo duplo
    if user_input[pygame.K_UP] and not gato['is_jumping']:
        jump_sound.play()
        # muda as flags para refletir que o gato está pulando
        gato['is_ducking'] = False
        gato['is_running'] = False
        gato['is_jumping'] = True
    # a segunda condição previne pular enquanto agacha
    elif user_input[pygame.K_DOWN] and not gato['is_jumping']:
        # muda as flags para refletir que o gato está agachado
        gato['is_ducking'] = True
        gato['is_running'] = False
        gato['is_jumping'] = False
    # se o gato não está pulando ou agachado, ele deve estar correndo
    elif not (gato['is_jumping'] or user_input[pygame.K_DOWN]):
        # muda as flags para refletir que o gato está correndo
        gato['is_ducking'] = False
        gato['is_running'] = True
        gato['is_jumping'] = False

    # 2. Executa a função correspondente ao estado atual
    if gato['is_ducking']:
        duck(gato)
    if gato['is_running']:
        run(gato)
    if gato['is_jumping']:
        jump(gato)

    # 3. Reseta o índice da animação se necessário
    # isso garante que a animação reinicie corretamente. Cada animação tem 10 frames (2 imagens * 5 ticks cada)
    if gato['step_index'] >= 10:
        gato['step_index'] = 0


def draw(gato, SCREEN):
    """Desenha o gato na tela."""
    # blit significa "Block Transfer" - é a operação de desenhar uma imagem (superfície) em outra
    SCREEN.blit(gato['image'], (gato['rect'].x, gato['rect'].y))


# uma lista vazia é criada para adicionar objs conforme o jogo avança
obstacles = []

def create_small_object():
    """Cria um dicionário representando um SmallObject."""
    img_type = random.randint(0, 2) # escolhe aleatoriamente um dos três tipos de SmallObject
    image = SMALL_OBJECT[img_type] # usa um num aleat para selecionar uma img da lista de imgs SMALL_OBJECT
    obstacle = {
        'type_id': 'small',  # Identificador para a lógica de desenho/update
        'image_list': SMALL_OBJECT,
        'image_index': img_type,  # Equivalente ao `self.type`
        'rect': image.get_rect(topleft=(SCREEN_WIDTH, 390)) # o topleft posiciona o obst com seu canto superior esquerdo na borda direita da tela (SCREEN_WIDTH), 390 é a altura vertical
    }
    return obstacle

def create_large_object():
    """Cria um dicionário representando um LargeObject."""
    img_type = random.randint(0, 2)
    image = LARGE_OBJECT[img_type]

    obstacle = {
        'type_id': 'large',
        'image_list': LARGE_OBJECT,
        'image_index': img_type, # representa o indice da imagem sorteada
        'rect': image.get_rect(topleft=(SCREEN_WIDTH, 350))
    }
    return obstacle

def create_vassoura():
    """Cria um dicionário representando uma Vassoura."""
    image = VASSOURA[0]  # Imagem inicial

    obstacle = {
        'type_id': 'vassoura',
        'image_list': VASSOURA,  # Lista de frames da animação
        'image_index': 0,  # Não usado para escolher o tipo, mas sim para a animação
        'rect': image.get_rect(topleft=(SCREEN_WIDTH, 315)), # Posição vertical da vassoura
        'animation_index': 0  # Atributo extra, equivalente ao `self.index`
    }
    return obstacle

# essa função será chamada a cada frame para atualizar a posição dos obstáculos
def update_obstacles(obstacle_list):
    """
    Move todos os obstáculos para a esquerda e remove os que saíram da tela.
    Retorna uma nova lista com os obstáculos ativos.
    """
    active_obstacles = [] # metodo seguro para evitar problemas ao iterar e modificar a lista ao mesmo tempo
    for obstacle in obstacle_list: # percorre cada obstaculo que ainda está na tela
        obstacle['rect'].x -= game_speed # essa é a linha que move o obstaculo para a esquerda, subtraindo a velocidade do jogo da coordenada x do retangulo do obstaculo
        # Se o obstáculo ainda está na tela, mantenha-o na lista
        if obstacle['rect'].right > 0: # verifica se o lado direito do retângulo do obstáculo ainda está visível na tela
            active_obstacles.append(obstacle)

    return active_obstacles


def draw_obstacles(obstacle_list, screen):

    # Desenha todos os obstáculos, aplicando a lógica correta para cada tipo.

    for obstacle in obstacle_list:
        # Aqui, verificamos o tipo para decidir como desenhar
        if obstacle['type_id'] == 'vassoura':
            # Lógica de desenho da Vassoura (com animação)
            # Pega o frame correto da animação
            image_to_draw = obstacle['image_list'][obstacle['animation_index'] // 5]
            screen.blit(image_to_draw, obstacle['rect'])

            # Atualiza o índice da animação
            obstacle['animation_index'] += 1
            if obstacle['animation_index'] >= 10:  # 2 frames, 5 ticks cada
                obstacle['animation_index'] = 0
        else:
            # Lógica de desenho padrão para 'small' e 'large'
            image_to_draw = obstacle['image_list'][obstacle['image_index']]
            screen.blit(image_to_draw, obstacle['rect'])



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

    soundtrack.play(-1)

    def score():
        global points, game_speed
        points += 1
        if points % 100 == 0:
            game_speed += 1
        # Simulação: aumenta o volume da música para dar sensação de aceleração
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

        # Atualiza obstáculos antes do gato
        if not obstacles or spawn_timer <= 0:
            choice = random.choice(['small', 'large', 'vassoura'])
            if choice == 'small':
                obstacles.append(create_small_object())
            elif choice == 'large':
                obstacles.append(create_large_object())
            else:
                obstacles.append(create_vassoura())
            spawn_timer = random.randint(50, 120)
        spawn_timer -= 1

        obstacles = update_obstacles(obstacles)
        draw_obstacles(obstacles, SCREEN)

        # Verifica colisão ANTES de atualizar/desenhar o gato
        if player['rect'].colliderect(obstacles[0]['rect']) if obstacles else False:
            lose_sound.play()
            player['image'] = DEAD
            # Não atualize/desenhe o gato normal, só desenhe o morto
            draw(player, SCREEN)
            pygame.display.update()
            pygame.time.delay(1200)
            soundtrack.stop()
            death_count += 1
            menu(death_count)
            continue  # pula o resto do loop para evitar desenhar o gato normal

        # Só atualiza/desenha o gato se não morreu
        update(player, user_input)
        draw(player, SCREEN)

        score()

        clock.tick(30)
        pygame.display.update()


def menu(death_count):
    global points
    run = True
    start_sound.play()
    while run:
        SCREEN.blit(BG, (0, 0))
        font = pygame.font.Font('C:\\Users\\Nicole\\OneDrive\\Área de Trabalho\\pygame\\Assets\\Font\\Minecraftia-Regular.ttf', 30)

        titulo_font = pygame.font.Font('C:\\Users\\Nicole\\OneDrive\\Área de Trabalho\\pygame\\Assets\\Font\\Daydream.otf', 40)
        titulo = titulo_font.render("STICK AT THE CAT", True, (0, 0, 0))
        titulo_rect = titulo.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 100))
        SCREEN.blit(titulo, titulo_rect)

        if death_count == 0:
            text = font.render("Pressione para iniciar", True, (0, 0, 0))
        elif death_count > 0:
            text = font.render("Pressione para reiniciar", True, (0, 0, 0))
            score = font.render("Score anterior: " +
                                str(points), True, (0, 0, 0))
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
                # fecha a janela do Pygame e libera recursos gráficos.
                pygame.quit()
                sys.exit()  # encerra o programa Python.
            if event.type == pygame.KEYDOWN:
                main()


menu(death_count=0)
