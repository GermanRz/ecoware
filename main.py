import pygame
import sys

pygame.init()

# Configuración básica
WIDTH, HEIGHT = 1000, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("EcoWare Battle Cards")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None,20)

# Colores
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (180, 180, 180)
DARK_GREEN = (50, 100, 50)
LIGHT_BLUE = (180, 220, 255)

# Función para dibujar un "slot de carta"
def draw_slot(rect, text="Empty"):
    pygame.draw.rect(screen, GRAY, rect)
    pygame.draw.rect(screen, BLACK, rect, 2)
    label = font.render(text, True, BLACK)
    label_rect = label.get_rect(center=rect.center)
    screen.blit(label, label_rect)

# Bucle principal
def main():
    #tercer avance
    # creamos las cartas de ejemplo del jugador
    card_hand = [
        {"name": "EcoBot", "atk": 5, "def": 3},
        {"name": "GreenGuard", "atk": 4, "def": 4},
        {"name": "SolarSentry", "atk": 6, "def": 2}
    ]

    # 4 avance
    # variables para drag and drop
    dragging_card = None      # Índice de la carta que se está arrastrando
    dragging_offset = (0, 0)  # Diferencia entre mouse y esquina de la carta
    dragging_pos = (0, 0)     # Posición actual del mouse mientras arrastramos

    running = True
    while running:
        screen.fill(LIGHT_BLUE)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.MOUSEBUTTONDOWN:
                # 4 avance
                for i, slot in enumerate(mano_player):
                    if slot.collidepoint(event.pos):
                        print(f"mouse pos in card : {event.pos}")
                        dragging_card = i  #  4 Guardamos el índice de la carta
                        dragging_offset = (event.pos[0] - slot.x, event.pos[1] - slot.y)  # 4 Calculamos el offset
                        dragging_pos = event.pos
                        print(f"Clicked on player hand slot {i+1}")
                        print(f"Rect: {mano_player[i]}")
                        break
            
            elif event.type == pygame.MOUSEMOTION:
                # 4 avance actualizamos la posición de la carta arrastrada
                if dragging_card is not None:
                    dragging_pos = event.pos

            elif event.type == pygame.MOUSEBUTTONUP:
                # 4 avance soltamos la carta
                if dragging_card is not None:
                    placed = False
                    for slot in campo_player:
                        if slot.collidepoint(event.pos):
                            # 4 pegar la carta en el campo del jugador
                            mano_player[dragging_card] = slot
                            placed = True
                            break
                    if not placed:
                        # Si no se soltó en un slot, regresamos la carta a la mano
                        mano_player[dragging_card] = pygame.Rect(50 + dragging_card * 200, 450, 100, 150)
                    print(f"Released card {dragging_card + 1} at {dragging_pos}")
                    dragging_card = None
        
        # segundo avance
        screen.fill(WHITE)

        #etiquetamos los espacios de las cartas
        screen.blit(font.render("CPU Field", True, BLACK), (50, 20))
        screen.blit(font.render("Your Field", True, BLACK), (50, 220))  
        screen.blit(font.render("Your Hand", True, BLACK), (50, 420))
        # fin segundo avance

        # Dibujar campos y mano
        for slot in campo_cpu:
            draw_slot(slot, "CPU Slot")

        for slot in campo_player:
            draw_slot(slot, "Your Slot")

        for i, slot in enumerate(mano_player):
            draw_slot(slot, f"Card {i+1}")

        # 3 Dibujar cartas de la mano del jugador
        for i, card in enumerate(card_hand):
            card_rect = mano_player[i]
            # print(card_rect)
            name_label = font.render(card["name"], True, WHITE)
            atk_label = font.render(f"ATK: {card['atk']}", True, WHITE)
            def_label = font.render(f"DEF: {card['def']}", True, WHITE)
            # 3 Dibujar la carta
            pygame.draw.rect(screen, DARK_GREEN, card_rect)
            pygame.draw.rect(screen, BLACK, card_rect, 2)
            screen.blit(name_label, (card_rect.x + 5, card_rect.y + 5))
            screen.blit(atk_label, (card_rect.x + 5, card_rect.y + 25))
            screen.blit(def_label, (card_rect.x + 5, card_rect.y + 45))

        # 4 avance: dibujar la carta arrastrada
        # if dragging_card is not None:
        #     card = card_hand[dragging_card]
        #     card_rect = py

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    sys.exit()



if __name__ == "__main__":
    # Crear slots: campo y mano
    
    campo_cpu = [pygame.Rect(150 + i*220, 50, 100, 150) for i in range(2)]
    campo_player = [pygame.Rect(150 + i*220, 250, 100, 150) for i in range(2)]
    mano_player = [pygame.Rect(50 + i*200, 450, 100, 150) for i in range(3)]



    # campo_cpu = []
    # campo_cpu.append(pygame.Rect(150, 50, 100, 150))        # i = 0
    # campo_cpu.append(pygame.Rect(370, 50, 100, 150))        # i = 1 → 150 + 220 = 370

    # # campo_player = [pygame.Rect(150 + i*220, 200, 150, 100) for i in range(2)]
    # campo_player = []
    # campo_player.append(pygame.Rect(150, 250, 100, 150))   # más abajo para que no choquen
    # campo_player.append(pygame.Rect(370, 250, 100, 150))

    # # mano_player = [pygame.Rect(100 + i*250, 400, 150, 100) for i in range(3)]
    # mano_player = []
    # mano_player.append(pygame.Rect(50, 450, 100, 150))
    # mano_player.append(pygame.Rect(250, 450, 100, 150))
    # mano_player.append(pygame.Rect(450, 450, 100, 150))

    main()
