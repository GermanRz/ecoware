import pygame
import sys
import random

pygame.init()

# Configuración básica
WIDTH, HEIGHT = 600, 900
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("EcoWare Battle Cards")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 20)

# Colores
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (180, 180, 180)
DARK_GREEN = (50, 100, 50)
LIGHT_BLUE = (180, 220, 255)
BLUE = (50, 50, 150)
RED = (150, 50, 50)

# Pool de cartas disponibles para el mazo
CARD_POOL = [
    {"name": "EcoBot", "atk": 5, "def": 3},
    {"name": "GreenGuard", "atk": 4, "def": 4},
    {"name": "SolarSentry", "atk": 6, "def": 2},
    {"name": "WindWarrior", "atk": 3, "def": 5},
    {"name": "TreeTitan", "atk": 7, "def": 1},
    {"name": "OceanGuard", "atk": 2, "def": 6},
    {"name": "EarthShield", "atk": 4, "def": 5},
    {"name": "SkyDefender", "atk": 5, "def": 4},
    {"name": "NatureSpirit", "atk": 3, "def": 3},
    {"name": "EcoWarrior", "atk": 6, "def": 3}
]

# Función para dibujar un "slot de carta"
def draw_slot(rect, text="Empty"):
    pygame.draw.rect(screen, GRAY, rect)
    pygame.draw.rect(screen, BLACK, rect, 2)
    label = font.render(text, True, BLACK)
    label_rect = label.get_rect(center=rect.center)
    screen.blit(label, label_rect)

def draw_card(card_data, rect, screen):
    """Función para dibujar una carta"""
    name_label = font.render(card_data["name"], True, WHITE)
    atk_label = font.render(f"ATK: {card_data['atk']}", True, WHITE)
    def_label = font.render(f"DEF: {card_data['def']}", True, WHITE)
    
    pygame.draw.rect(screen, DARK_GREEN, rect)
    pygame.draw.rect(screen, BLACK, rect, 2)
    screen.blit(name_label, (rect.x + 5, rect.y + 5))
    screen.blit(atk_label, (rect.x + 5, rect.y + 25))
    screen.blit(def_label, (rect.x + 5, rect.y + 45))

def draw_deck(rect, cards_count):
    """Función para dibujar el mazo"""
    # Dibujar fondo del mazo
    pygame.draw.rect(screen, BLUE, rect)
    pygame.draw.rect(screen, BLACK, rect, 3)
    
    # Mostrar cantidad de cartas
    count_text = font.render(f"DECK", True, WHITE)
    count_rect = count_text.get_rect(center=(rect.centerx, rect.centery - 10))
    screen.blit(count_text, count_rect)
    
    cards_text = font.render(f"{cards_count}", True, WHITE)
    cards_rect = cards_text.get_rect(center=(rect.centerx, rect.centery + 10))
    screen.blit(cards_text, cards_rect)

def create_random_deck(size=10):
    """Crear un mazo aleatorio"""
    deck = []
    for _ in range(size):
        card = random.choice(CARD_POOL).copy()  # .copy() para evitar referencias
        deck.append(card)
    return deck

def draw_card_from_deck(deck):
    """Robar una carta del mazo"""
    if len(deck) > 0:
        return deck.pop()  # Saca la última carta
    return None

def refill_hand(hand, deck, max_hand_size=3):
    """Rellenar la mano hasta el tamaño máximo"""
    while len([card for card in hand if card is not None]) < max_hand_size and len(deck) > 0:
        # Encontrar el primer slot vacío en la mano
        for i in range(len(hand)):
            if hand[i] is None:
                hand[i] = draw_card_from_deck(deck)
                break

# Bucle principal
def main():
    # Crear mazo aleatorio
    deck = create_random_deck(10)
    
    # Mano inicial (3 cartas)
    card_hand = [None, None, None]
    for i in range(3):
        if len(deck) > 0:
            card_hand[i] = draw_card_from_deck(deck)
    
    # Variables para drag and drop
    dragging_card = None      # Índice de la carta que se está arrastrando
    dragging_offset = (0, 0)  # Diferencia entre mouse y esquina de la carta
    dragging_pos = (0, 0)     # Posición actual del mouse mientras arrastramos
    
    # Seguimiento de cartas en campo (hasta 2 cartas en campo)
    cards_in_field = [None, None]  # Solo 2 slots de campo
    played_cards_data = [None, None]  # Datos de las cartas en los 2 slots de campo

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.MOUSEBUTTONDOWN:
                # Solo verificar cartas que están en la mano
                for i, slot in enumerate(mano_player):
                    if card_hand[i] is not None and cards_in_field[i] is None and slot.collidepoint(event.pos):
                        dragging_card = i
                        dragging_offset = (event.pos[0] - slot.x, event.pos[1] - slot.y)
                        dragging_pos = event.pos
                        print(f"Clicked on player hand slot {i+1}: {card_hand[i]['name']}")
                        break
            
            elif event.type == pygame.MOUSEMOTION:
                if dragging_card is not None:
                    dragging_pos = event.pos

            elif event.type == pygame.MOUSEBUTTONUP:
                if dragging_card is not None:
                    placed = False
                    # Verificar si se soltó en un slot del campo
                    for slot in campo_player:
                        if slot.collidepoint(event.pos):
                            # Verificar que el slot esté vacío
                            slot_occupied = False
                            for card_pos in cards_in_field:
                                if card_pos == slot:
                                    slot_occupied = True
                                    break
                            
                            if not slot_occupied:
                                # Buscar el próximo slot libre para la carta jugada
                                field_slot_index = None
                                for field_idx, field_card in enumerate(played_cards_data):
                                    if field_card is None:  # Slot libre en el campo
                                        field_slot_index = field_idx
                                        break
                                
                                if field_slot_index is not None:
                                    # Guardar los datos de la carta jugada en el slot del campo
                                    played_cards_data[field_slot_index] = card_hand[dragging_card].copy()
                                    cards_in_field[field_slot_index] = slot.copy()
                                    
                                    # Remover la carta de la mano
                                    played_card = card_hand[dragging_card]
                                    card_hand[dragging_card] = None
                                    placed = True
                                    print(f"Card {played_card['name']} placed in field slot {field_slot_index}")
                                    
                                    # Robar nueva carta del mazo INMEDIATAMENTE para el mismo slot de mano
                                    if len(deck) > 0:
                                        new_card = draw_card_from_deck(deck)
                                        card_hand[dragging_card] = new_card
                                        print(f"Drew new card: {new_card['name'] if new_card else 'None'}")
                                    else:
                                        print("No more cards in deck!")
                                else:
                                    print("No available field slots!")
                                
                                break
                    
                    if not placed:
                        print(f"Card returned to hand")
                    
                    dragging_card = None
        
        # Limpiar pantalla
        screen.fill(WHITE)

        # Etiquetas
        screen.blit(font.render("CPU Field", True, BLACK), (50, 20))
        screen.blit(font.render("Your Field", True, BLACK), (50, 220))  
        screen.blit(font.render("Your Hand", True, BLACK), (50, 420))
        screen.blit(font.render("Your Deck", True, BLACK), (50, 620))

        # Dibujar slots
        for slot in campo_cpu:
            draw_slot(slot, "CPU Slot")

        for slot in campo_player:
            # Verificar si hay una carta en este slot
            slot_text = "Your Slot"
            for i, card_pos in enumerate(cards_in_field):
                if card_pos == slot:
                    if played_cards_data[i] is not None:
                        slot_text = played_cards_data[i]['name'][:8] + "..."  # Mostrar nombre truncado
                    else:
                        slot_text = "Played"
                    break
            draw_slot(slot, slot_text)

        # Dibujar slots de la mano
        for i, slot in enumerate(mano_player):
            if card_hand[i] is not None:
                draw_slot(slot, f"Card {i+1}")
            else:
                draw_slot(slot, "Empty")

        # Dibujar mazo
        draw_deck(deck_rect, len(deck))

        # Dibujar cartas en la mano
        for i in range(3):
            if card_hand[i] is not None:  # Solo verificar si hay carta en la mano
                if dragging_card == i:
                    # Carta está siendo arrastrada
                    drag_rect = pygame.Rect(
                        dragging_pos[0] - dragging_offset[0],
                        dragging_pos[1] - dragging_offset[1],
                        100, 150
                    )
                    draw_card(card_hand[i], drag_rect, screen)
                else:
                    # Carta está en la mano
                    draw_card(card_hand[i], mano_player[i], screen)
        
        # Dibujar cartas que están en el campo
        for i in range(len(campo_player)):  # Solo 2 slots de campo
            if i < len(played_cards_data) and played_cards_data[i] is not None:
                draw_card(played_cards_data[i], cards_in_field[i], screen)

        # Mostrar información del estado
        info_text = font.render(f"Deck: {len(deck)} cards | Hand: {len([c for c in card_hand if c is not None])} cards", True, BLACK)
        screen.blit(info_text, (50, HEIGHT - 30))

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    # Crear slots: campo, mano y mazo
    campo_cpu = [pygame.Rect(150 + i*220, 50, 100, 150) for i in range(2)]
    campo_player = [pygame.Rect(150 + i*220, 250, 100, 150) for i in range(2)]
    mano_player = [pygame.Rect(50 + i*200, 450, 100, 150) for i in range(3)]
    deck_rect = pygame.Rect(250, 650, 100, 150)  # Mazo a la derecha de la mano

    main()