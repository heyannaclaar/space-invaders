from PPlay.window import Window
from PPlay.mouse import Mouse
from PPlay.keyboard import Keyboard
from PPlay.gameimage import GameImage
from PPlay.sprite import Sprite
import random

# =========================
# JANELA
# =========================

janela = Window(1024, 576)
janela.set_title("Space Invaders - Anna")

mouse = Mouse()
teclado = Keyboard()
nome_jogador = input("Digite seu nome: ")

# =========================
# IMAGENS
# =========================

fundo = GameImage("assets/fundo.png")

fundo_jogo = GameImage("assets/fundo_estrelado.png")

logo = GameImage("assets/logo.png")
logo.set_position(185, 20)

# =========================
# PLAYER
# =========================

player = Sprite("assets/player_temp.png")

player.x = 480
player.y = 500

velocidade_player = 500

# =========================
# TIROS
# =========================

tiros = []

velocidade_tiro = 800

tempo_tiro = 0
# =========================
# TIROS DOS MONSTROS
# =========================

tiros_monstros = []

tempo_tiro_monstro = 1.5

# =========================
# VIDAS
# =========================

vidas = 3

# =========================
# INVENCIBILIDADE
# =========================

invencivel = False
tempo_invencivel = 0

# =========================
# FPS
# =========================

contador_tempo_fps = 0
contador_frames = 0
fps = 0

# FASE

fase = 1
pontuacao = 0
bonus_velocidade = 0
ranking_salvo = False


# =========================
# FUNÇÃO MATRIZ MONSTROS
# =========================

def criar_matriz_monstros(
    linhas,
    colunas,
    sprite_path,
    inicio_x,
    inicio_y
):

    matriz = []

    sprite_base = Sprite(sprite_path)

    largura_sprite = sprite_base.width
    altura_sprite = sprite_base.height

    espacamento_x = largura_sprite / 2
    espacamento_y = altura_sprite / 2

    for linha in range(linhas):

        linha_monstros = []

        for coluna in range(colunas):

            monstro = Sprite(sprite_path)

            monstro.x = (
                inicio_x
                + coluna * (
                    largura_sprite
                    + espacamento_x
                )
            )

            monstro.y = (
                inicio_y
                + linha * (
                    altura_sprite
                    + espacamento_y
                )
            )

            linha_monstros.append(monstro)

        matriz.append(linha_monstros)

    return matriz

# =========================
# CONFIG MATRIZ
# =========================

linhas = 4
colunas = 6

sprite_teste = Sprite("assets/monstro_temp.png")

espacamento_x = sprite_teste.width / 2

largura_total = (
    colunas * sprite_teste.width
    + (colunas - 1) * espacamento_x
)

inicio_x = (
    janela.width - largura_total
) / 2

inicio_y = 80

matriz_monstros = criar_matriz_monstros(
    linhas,
    colunas,
    "assets/monstro_temp.png",
    inicio_x,
    inicio_y
)

# =========================
# MOVIMENTO MONSTROS
# =========================

direcao_monstros = 1

descida_monstros = 20

# =========================
# FONTE
# =========================

fonte = "fonts/pixel.ttf"

# =========================
# ESTADOS
# =========================

MENU = 0
JOGO = 1
DIFICULDADE = 2
RANKING = 3
GAME_OVER = 4
VITORIA = 5

estado = MENU

# =========================
# DIFICULDADE
# =========================

dificuldade = "MEDIO"

tempo_recarga = 0.22

# =========================
# POSIÇÕES MENU
# =========================

x_texto = 410

y_jogar = 240
y_dificuldade = 320
y_ranking = 400
y_sair = 480

# =========================
# MENU
# =========================

def desenhar_opcao(texto, y):

    mx, my = mouse.get_position()

    cor = (255, 255, 255)

    if 350 <= mx <= 700 and y <= my <= y + 40:
        cor = (255, 0, 255)

    janela.draw_text(
        texto,
        x_texto,
        y,
        28,
        cor,
        fonte
    )

# =========================
# LOOP PRINCIPAL
# =========================

while True:

    dt = janela.delta_time()

    # =========================
    # CONTADOR FPS
    # =========================

    contador_tempo_fps += dt

    contador_frames += 1

    if contador_tempo_fps >= 1:

        fps = contador_frames

        contador_frames = 0

        contador_tempo_fps = 0


    # ====================================
    # MENU
    # ====================================

    if estado == MENU:

        fundo.draw()
        logo.draw()

        desenhar_opcao("JOGAR", y_jogar)
        desenhar_opcao("DIFICULDADE", y_dificuldade)
        desenhar_opcao("RANKING", y_ranking)
        desenhar_opcao("SAIR", y_sair)

        mx, my = mouse.get_position()

        if mouse.is_button_pressed(1):

            if 350 <= mx <= 700 and y_jogar <= my <= y_jogar + 40:
                estado = JOGO

            elif 350 <= mx <= 700 and y_dificuldade <= my <= y_dificuldade + 40:
                estado = DIFICULDADE

            elif 350 <= mx <= 700 and y_ranking <= my <= y_ranking + 40:
                estado = RANKING

            elif 350 <= mx <= 700 and y_sair <= my <= y_sair + 40:
                janela.close()

    # ====================================
    # JOGO
    # ====================================

    elif estado == JOGO:

        fundo_jogo.draw()

        # =========================
        # INVENCIBILIDADE
        # =========================

        if invencivel:

           tempo_invencivel -= dt

           if tempo_invencivel <= 0:

                invencivel = False

        # =========================
        # VELOCIDADE MONSTROS
        # =========================

        if dificuldade == "FACIL":

            velocidade_monstros = 35 + bonus_velocidade
            tempo_recarga = 0.12

        elif dificuldade == "MEDIO":

            velocidade_monstros = 60 + bonus_velocidade
            tempo_recarga = 0.22

        elif dificuldade == "DIFICIL":

            velocidade_monstros = 100 + bonus_velocidade
            tempo_recarga = 0.35

        # =========================
        # MOVIMENTO PLAYER
        # =========================

        if teclado.key_pressed("LEFT"):
            player.x -= velocidade_player * dt

        if teclado.key_pressed("RIGHT"):
            player.x += velocidade_player * dt

        # =========================
        # LIMITES PLAYER
        # =========================

        if player.x < 0:
            player.x = 0

        if player.x + player.width > janela.width:
            player.x = janela.width - player.width

        # =========================
        # RECARGA TIRO
        # =========================

        tempo_tiro -= dt

        # =========================
        # RECARGA TIRO MONSTROS
        # =========================

        tempo_tiro_monstro -= dt

        # =========================
        # ATIRAR
        # =========================

        if teclado.key_pressed("SPACE") and tempo_tiro <= 0:

            novo_tiro = Sprite("assets/tiro_temp.png")

            novo_tiro.x = (
                player.x
                + player.width / 2
                - novo_tiro.width / 2
            )

            novo_tiro.y = player.y

            tiros.append(novo_tiro)

            tempo_tiro = tempo_recarga


        # TIRO DOS MONSTROS

        if tempo_tiro_monstro <= 0:
            monstros_vivos = []
            
            for linha in matriz_monstros:
                for monstro in linha:
                    monstros_vivos.append(monstro)

            if len(monstros_vivos) > 0:
                atirador = random.choice(monstros_vivos)
                tiro_monstro = Sprite("assets/tiro_temp.png")
                tiro_monstro.x = (
                    atirador.x
                    + atirador.width / 2
                    - tiro_monstro.width / 2
                )

                tiro_monstro.y = (
                    atirador.y
                    + atirador.height

                )

                tiros_monstros.append(tiro_monstro)
            tempo_tiro_monstro = random.uniform(1.2, 2.0)


        # =========================
        # MOVIMENTO MATRIZ
        # =========================

        inverter = False

        for linha in matriz_monstros:

            for monstro in linha:

                monstro.x += (
                    velocidade_monstros
                    * direcao_monstros
                    * dt
                )

                if monstro.x + monstro.width >= janela.width:
                    inverter = True

                if monstro.x <= 0:
                    inverter = True

        # =========================
        # INVERTER DIREÇÃO
        # =========================

        if inverter:

            direcao_monstros *= -1

            for linha in matriz_monstros:

                for monstro in linha:

                    monstro.y += descida_monstros

        # =========================
        # GAME OVER
        # =========================

        game_over = False

        limite_game_over = player.y + 15

        for linha in matriz_monstros:

            for monstro in linha:

                if (
                    monstro.y + monstro.height
                    >= limite_game_over
                ):

                    game_over = True

        if game_over:

            estado = GAME_OVER

        # =========================
        # VITÓRIA
        # =========================

        venceu = True

        for linha in matriz_monstros:

            if len(linha) > 0:

                venceu = False

        if venceu:

            fase += 1
            bonus_velocidade += 10

            matriz_monstros = criar_matriz_monstros(
                linhas,
                colunas,
                "assets/monstro_temp.png",
                inicio_x,
                inicio_y
            )

            tiros_monstros.clear()

        # =========================
        # PLAYER
        # =========================

        if invencivel:

            if int(tempo_invencivel * 10) % 2 == 0:

                player.draw()

        else:

            player.draw()
        # =========================
        # TIROS + COLISÃO
        # =========================

        for tiro in tiros[:]:

            tiro.y -= velocidade_tiro * dt

            colidiu = False

            # =========================
            # COLISÃO TIRO / MONSTRO
            # =========================

            for linha in matriz_monstros:

                if colidiu:
                    break

                for monstro in linha[:]:

                    if tiro.collided(monstro):

                        linha.remove(monstro)

                        pontuacao += 10

                        tiros.remove(tiro)

                        colidiu = True

                        break

            # =========================
            # TIRO FORA DA TELA
            # =========================

            if not colidiu:

                if tiro.y < -50:

                    tiros.remove(tiro)

                else:

                    tiro.draw()

        # MOVIMENTO TIROS MONSTROS

        for tiro in tiros_monstros[:]:

            tiro.y += 350 * dt

            if not invencivel:
                if tiro.collided(player):
                    tiros_monstros.remove(tiro)
                    vidas -= 1

                    player.x = 480
                    player.y = 500

                    invencivel = True
                    tempo_invencivel = 2

                    if vidas <= 0:

                        from datetime import datetime
                        data_jogo = datetime.now().strftime("%d/%m/%Y")

                        with open("ranking.txt", "a", encoding="utf-8") as arquivo:
                            arquivo.write(
                                f"{nome_jogador};{pontuacao};{data_jogo}\n"
                            )

                        estado = GAME_OVER

                        continue

            #saiu da tela
            if tiro.y > janela.height:
                tiros_monstros.remove(tiro)

            else:
                tiro.draw()


        # =========================
        # DESENHAR MONSTROS
        # =========================

        for linha in matriz_monstros:

            for monstro in linha:

                monstro.draw()

        # =========================
        # HUD
        # =========================

        janela.draw_text(
            "ESC PARA VOLTAR",
            15,
            15,
            16,
            (255, 255, 255),
            fonte
        )

        janela.draw_text(
            "DIFICULDADE: " + dificuldade,
            15,
            40,
            16,
            (255, 0, 255),
            fonte
        )

        janela.draw_text(
            "FPS: " + str(fps),
            15,
            65,
            16,
            (0, 255, 0),
            fonte
        )

        janela.draw_text(
            "FASE: " + str(fase),
            15,
            115,
            16,
            (255, 255, 255),
            fonte
        )

        janela.draw_text(
            "PONTOS: " + str(pontuacao),
            15,
            140,
            16,
            (255, 255, 255),
            fonte
        )

        janela.draw_text(
            "VIDAS: " + str(vidas),
            15,
            90,
            16,
            (255, 255, 255),
            fonte
        )

        if teclado.key_pressed("ESC"):
            estado = MENU

    # ====================================
    # DIFICULDADE
    # ====================================

    elif estado == DIFICULDADE:

        fundo_jogo.draw()

        janela.draw_text(
            "ESCOLHA A DIFICULDADE",
            180,
            100,
            35,
            (255, 255, 255),
            fonte
        )

        janela.draw_text(
            "1 - FACIL",
            340,
            220,
            30,
            (0, 255, 0),
            fonte
        )

        janela.draw_text(
            "2 - MEDIO",
            340,
            320,
            30,
            (255, 255, 0),
            fonte
        )

        janela.draw_text(
            "3 - DIFICIL",
            340,
            420,
            30,
            (255, 0, 0),
            fonte
        )

        if teclado.key_pressed("1"):
            dificuldade = "FACIL"

        elif teclado.key_pressed("2"):
            dificuldade = "MEDIO"

        elif teclado.key_pressed("3"):
            dificuldade = "DIFICIL"

        if teclado.key_pressed("ESC"):
            estado = MENU

    # RANKING

    elif estado == RANKING:
        fundo_jogo.draw()

        janela.draw_text(
            "TOP 5 JOGADORES",
            220,
            50,
            40,
            (255, 255, 255),
            fonte
        )

        jogadores = []


        with open("ranking.txt", "r", encoding="utf-8") as arquivo:

           for linha in arquivo:

              linha = linha.strip()

              if linha == "":
                continue

              nome, pontos, data = linha.split(";")

              jogadores.append(
                (nome, int(pontos), data)
              )

        jogadores.sort(
            key=lambda x: x[1],
            reverse=True
        )

        y = 140

        for jogador in jogadores[:5]:

            texto = (
            f"{jogador[0]} - "
            f"{jogador[1]} pts - "
            f"{jogador[2]}"
            )

            janela.draw_text(
               texto,
               60,
               y,
               32,
               (255, 255, 255),
               fonte
             )

            y += 60                          

        
        if teclado.key_pressed("ESC"):
            estado = MENU                                                    

    # ====================================
    # GAME OVER
    # ====================================

    elif estado == GAME_OVER:

        fundo_jogo.draw()


        janela.draw_text(
            "GAME OVER",
            320,
            180,
            60,
            (255, 0, 0),
            fonte
        )

        janela.draw_text(
            "ENTER - JOGAR NOVAMENTE",
            210,
            300,
            28,
            (255, 255, 255),
            fonte
        )

        janela.draw_text(
            "ESC - MENU",
            360,
            380,
            28,
            (255, 255, 255),
            fonte
        )

        if teclado.key_pressed("ENTER"):

            vidas = 3
            pontuacao = 0
            fase = 1
            bonus_velocidade = 0
            ranking_salvo = False

            invencivel = False
            tempo_invencivel = 0

            tiros.clear()
            tiros_monstros.clear()
            tempo_tiro_monstro = 1.5

            matriz_monstros = criar_matriz_monstros(
                linhas,
                colunas,
                "assets/monstro_temp.png",
                inicio_x,
                inicio_y
            )

            tiros.clear()

            player.x = 480
            player.y = 500

            direcao_monstros = 1

            estado = JOGO

        if teclado.key_pressed("ESC"):

            estado = MENU

        

    # ====================================
    # VITÓRIA
    # ====================================

    elif estado == VITORIA:

        fundo_jogo.draw()

        janela.draw_text(
            "VOCE VENCEU!",
            250,
            170,
            60,
            (0, 255, 0),
            fonte
        )

        janela.draw_text(
            "ENTER - JOGAR NOVAMENTE",
            180,
            290,
            28,
            (255, 255, 255),
            fonte
        )

        janela.draw_text(
            "ESC - MENU",
            330,
            370,
            28,
            (255, 255, 255),
            fonte
        )

        


        # =========================
        # JOGAR NOVAMENTE
        # =========================

        if teclado.key_pressed("ENTER"):

            vidas = 3
            invencivel = False
            tempo_invencivel = 0
            tiros_monstros.clear()
            tempo_tiro_monstro = 1.5

            matriz_monstros = criar_matriz_monstros(
                linhas,
                colunas,
                "assets/monstro_temp.png",
                inicio_x,
                inicio_y
            )

            tiros.clear()

            player.x = 480
            player.y = 500

            direcao_monstros = 1

            estado = JOGO

        # =========================
        # MENU
        # =========================

        if teclado.key_pressed("ESC"):

            estado = MENU

    janela.update()