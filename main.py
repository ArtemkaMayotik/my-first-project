import pygame
import sys
import random
import math
import os

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

pygame.init()
pygame.mixer.init()

try:
    hit_sound = pygame.mixer.Sound(resource_path("hit.wav"))
except:
    hit_sound = None

TILE_SIZE = 40
GRID_WIDTH = 20
GRID_HEIGHT = 15
WIDTH = TILE_SIZE * GRID_WIDTH
HEIGHT = TILE_SIZE * GRID_HEIGHT

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Dungeon Run")
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 20)
big_font = pygame.font.SysFont("Arial", 40)
title_font = pygame.font.SysFont("Arial", 60, bold=True)
name_font = pygame.font.SysFont("Arial", 14, bold=True)
card_font = pygame.font.SysFont("Arial", 18, bold=True)
stat_font = pygame.font.SysFont("Arial", 16)

vignette_surf = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
for i in range(15):
    alpha = int(200 - i * 15)
    pygame.draw.rect(vignette_surf, (255, 0, 0, max(0, alpha)), (i*10, i*10, WIDTH - i*20, HEIGHT - i*20), 10)

current_lang = "ru"
current_biome = "dungeon"

texts = {
    "ru": {
        "title": "DUNGEON RUN", "menu_start": "1 - Начать игру", "menu_exit": "2 - Выход",
        "menu_lang": "L - Сменить язык", "char_title": "Выбери своего героя",
        "char_back": "Esc - Вернуться в меню", "char_hint": "Нажми 1, 2 или 3 для выбора",
        "paused": "ПАУЗА", "pause_resume": "1 - Продолжить", "pause_menu": "2 - Выйти в главное меню",
        "game_over": "ВЫ ПОГИБЛИ", "game_over_r": "Нажмите R, чтобы начать заново",
        "game_over_esc": "Нажмите Esc, чтобы выйти в меню", "intro": "Вы очнулись в подземелье...",
        "intro_hell": "Вы спустились в огненные глубины...",
        "win": "ВЫ ПОБЕДИЛИ!", "win_text": "Вы прошли все 5 уровней и спаслись!",
        "win_esc": "Нажмите Esc, чтобы выйти в меню",
        "lvl": "Уровень:", "dmg": "Урон:", "potions": "Зелья (E):", "hp": "HP:",
        "sword": "В руках: Меч (+25)", "staff": "Сломанный посох воина (удары: {})",
        "bow": "В руках: Лук (Стрельба на Space)", "axe": "В руках: Тяжелый топор (+40)",
        "slow": "ЗАМЕДЛЕНИЕ (ход пропущен)", "boss_enraged": "БОСС В ЯРОСТИ! БЕРЕГИСЬ ЯДА!",
        "hint": "Space - способность/стрельба | E - зелье | Esc - пауза",
        "spider_name": "Паук", "harry_name": "Гарри", "me_name": "Я сам",
        "spider_ability": "Паутина", "harry_ability": "Оглушение", "me_ability": "Лечение"
    },
    "en": {
        "title": "DUNGEON RUN", "menu_start": "1 - Start Game", "menu_exit": "2 - Exit",
        "menu_lang": "L - Change Language", "char_title": "Choose your hero",
        "char_back": "Esc - Back to menu", "char_hint": "Press 1, 2 or 3 to select",
        "paused": "PAUSED", "pause_resume": "1 - Resume", "pause_menu": "2 - Main Menu",
        "game_over": "YOU DIED", "game_over_r": "Press R to restart",
        "game_over_esc": "Press Esc to return to menu", "intro": "You woke up in the dungeon...",
        "intro_hell": "You descended into the fiery depths...",
        "win": "YOU WIN!", "win_text": "You cleared all 5 levels and escaped!",
        "win_esc": "Press Esc to return to menu",
        "lvl": "Level:", "dmg": "Damage:", "potions": "Potions (E):", "hp": "HP:",
        "sword": "Equipped: Sword (+25)", "staff": "Broken Warrior's Staff (hits: {})",
        "bow": "Equipped: Bow (Shoot on Space)", "axe": "Equipped: Heavy Axe (+40)",
        "slow": "SLOWED (turn skipped)", "boss_enraged": "BOSS ENRAGED! BEWARE POISON!",
        "hint": "Space - ability/shoot | E - potion | Esc - pause",
        "spider_name": "Spider", "harry_name": "Harry", "me_name": "Myself",
        "spider_ability": "Web", "harry_ability": "Stun", "me_ability": "Heal"
    }
}

try:
    player_img = pygame.image.load(resource_path("player.png")).convert_alpha()
    player_img = pygame.transform.scale(player_img, (TILE_SIZE * 2, TILE_SIZE * 2))
    has_player_img = True
except:
    has_player_img = False

try:
    harry_img = pygame.image.load(resource_path("harry.png")).convert_alpha()
    harry_img = pygame.transform.scale(harry_img, (TILE_SIZE * 2, TILE_SIZE * 2))
    has_harry_img = True
except:
    has_harry_img = False

try:
    myself_img = pygame.image.load(resource_path("me.png")).convert_alpha()
    myself_img = pygame.transform.scale(myself_img, (TILE_SIZE * 2, TILE_SIZE * 2))
    has_myself_img = True
except:
    has_myself_img = False

try:
    slime_img = pygame.image.load(resource_path("slime.png")).convert_alpha()
    slime_img = pygame.transform.scale(slime_img, (TILE_SIZE * 2, TILE_SIZE * 2))
    has_slime_img = True
except:
    has_slime_img = False

try:
    rat_img = pygame.image.load(resource_path("rat.png")).convert_alpha()
    rat_img = pygame.transform.scale(rat_img, (TILE_SIZE * 2, TILE_SIZE * 2))
    has_rat_img = True
except:
    has_rat_img = False

try:
    skeleton_img = pygame.image.load(resource_path("skeleton.png")).convert_alpha()
    skeleton_img = pygame.transform.scale(skeleton_img, (TILE_SIZE * 2, TILE_SIZE * 2))
    has_skeleton_img = True
except:
    has_skeleton_img = False

try:
    bat_img = pygame.image.load(resource_path("bat.png")).convert_alpha()
    bat_img = pygame.transform.scale(bat_img, (TILE_SIZE * 2, TILE_SIZE * 2))
    has_bat_img = True
except:
    has_bat_img = False

try:
    boss_img = pygame.image.load(resource_path("bossSlime.png")).convert_alpha()
    boss_img = pygame.transform.scale(boss_img, (TILE_SIZE * 3, TILE_SIZE * 3))
    has_boss_img = True
except:
    has_boss_img = False

try:
    weapon_img = pygame.image.load(resource_path("weapon1.png")).convert_alpha()
    weapon_img = pygame.transform.scale(weapon_img, (TILE_SIZE * 2, TILE_SIZE * 2))
    has_weapon_img = True
except:
    has_weapon_img = False

try:
    bow_img = pygame.image.load(resource_path("bow.png")).convert_alpha()
    bow_img = pygame.transform.scale(bow_img, (TILE_SIZE * 2, TILE_SIZE * 2))
    has_bow_img = True
except:
    has_bow_img = False

try:
    axe_img = pygame.image.load(resource_path("axe.png")).convert_alpha()
    axe_img = pygame.transform.scale(axe_img, (TILE_SIZE * 2, TILE_SIZE * 2))
    has_axe_img = True
except:
    has_axe_img = False

try:
    sword_img = pygame.image.load(resource_path("sword.png")).convert_alpha()
    sword_img = pygame.transform.scale(sword_img, (TILE_SIZE * 2, TILE_SIZE * 2))
    has_sword_img = True
except:
    has_sword_img = False

game_state = "MAIN_MENU"
player_char = ""
player_color = (0, 255, 0)
current_player_img = None
portal_alive = False
enemy_type = "slime"
current_level = 1
is_boss_level = False
boss_hits = 0
ult_used = False
toxic_tiles = []
lava_tiles = []
torches = []
blood_splats = []
particles = []
dust_particles = []
arrows = []
spike_traps = []
turn_counter = 0
intro_alpha = 0
intro_timer = 0
anim_timer = 0
damage_flash = 0

base_atk = 0
has_staff = False
staff_uses = 0
player_stun = 0
player_facing = (0, 1)

player_vis_x, player_vis_y = 0, 0
enemy_vis_x, enemy_vis_y = 0, 0

def play_hit():
    if hit_sound:
        hit_sound.play()

def spawn_particles(px, py, color, count=15):
    for _ in range(count):
        particles.append({
            "x": px * TILE_SIZE + TILE_SIZE // 2, "y": py * TILE_SIZE + TILE_SIZE // 2,
            "vx": random.uniform(-3, 3), "vy": random.uniform(-5, -1),
            "life": random.randint(20, 40), "max_life": 40, "color": color
        })

def draw_hp_bar(surface, x, y, current_hp, max_hp, width=TILE_SIZE):
    bar_height = 6
    bar_x = x * TILE_SIZE
    if width > TILE_SIZE:
        bar_x = x * TILE_SIZE - (width - TILE_SIZE) // 2
        bar_y = y * TILE_SIZE - 50
    else:
        bar_y = y * TILE_SIZE - 35
    
    pygame.draw.rect(surface, (255, 0, 0), (bar_x, bar_y, width, bar_height))
    hp_ratio = max(0, current_hp / max_hp) 
    pygame.draw.rect(surface, (0, 255, 0), (bar_x, bar_y, width * hp_ratio, bar_height))
    pygame.draw.rect(surface, (0, 0, 0), (bar_x, bar_y, width, bar_height), 1)

def draw_eyes(surface, x, y, target_x, target_y):
    cx = x * TILE_SIZE + TILE_SIZE // 2
    cy = y * TILE_SIZE + TILE_SIZE // 2
    dx = 1 if target_x > x else (-1 if target_x < x else 0)
    dy = 1 if target_y > y else (-1 if target_y < y else 0)
    pygame.draw.circle(surface, (255, 255, 255), (cx - 8, cy - 5), 5)
    pygame.draw.circle(surface, (255, 255, 255), (cx + 8, cy - 5), 5)
    pygame.draw.circle(surface, (0, 0, 0), (cx - 8 + dx*2, cy - 5 + dy*2), 2)
    pygame.draw.circle(surface, (0, 0, 0), (cx + 8 + dx*2, cy - 5 + dy*2), 2)

def generate_map():
    level_map = []
    for y in range(GRID_HEIGHT):
        row = []
        for x in range(GRID_WIDTH):
            if x == 0 or x == GRID_WIDTH - 1 or y == 0 or y == GRID_HEIGHT - 1:
                row.append(1) 
            else:
                if random.random() < 0.15:
                    row.append(1)
                else:
                    row.append(0)
        level_map.append(row)
    return level_map

def get_free_tile(level_map, occupied):
    while True:
        tx = random.randint(1, GRID_WIDTH-2)
        ty = random.randint(1, GRID_HEIGHT-2)
        if level_map[ty][tx] == 0 and (tx, ty) not in occupied:
            occupied.append((tx, ty))
            return tx, ty

def setup_level():
    global level_map, player_x, player_y, enemy_x, enemy_y, enemy_hp, enemy_max_hp, enemy_alive, enemy_stunned, enemy_atk, enemy_speed, enemy_color, enemy_type
    global potion_x, potion_y, potion_alive, buff_x, buff_y, buff_alive, sword_x, sword_y, sword_alive, bow_x, bow_y, bow_alive, axe_x, axe_y, axe_alive
    global barrels, spike_traps, portal_alive, chest_x, chest_y, chest_alive, is_boss_level, boss_hits, ult_used, toxic_tiles, player_stun, torches, blood_splats
    global player_vis_x, player_vis_y, enemy_vis_x, enemy_vis_y, turn_counter, intro_alpha, intro_timer, current_biome, lava_tiles, arrows, player_facing, damage_flash
    global inventory_potions
    
    level_map = generate_map()
    occupied_tiles = []
    
    player_x, player_y = 10, 7
    player_vis_x, player_vis_y = player_x, player_y
    level_map[player_y][player_x] = 0
    occupied_tiles.append((player_x, player_y))
    
    toxic_tiles, boss_hits, ult_used, player_stun, blood_splats, turn_counter, lava_tiles, arrows = [], 0, False, 0, [], 0, [], []
    player_facing = (0, 1)
    damage_flash = 0
    
    if current_level > 1:
        inventory_potions += 1
    
    current_biome = "hell" if current_level >= 4 else "dungeon"
    
    if current_level == 1 or current_level == 4:
        intro_alpha, intro_timer = 255, 60
    else:
        intro_alpha, intro_timer = 0, 0
    
    torches = []
    for ty in range(GRID_HEIGHT):
        for tx in range(GRID_WIDTH):
            if level_map[ty][tx] == 1 and 0 < tx < GRID_WIDTH-1 and 0 < ty < GRID_HEIGHT-1:
                if random.random() < 0.1:
                    torches.append([tx, ty])
                    
    if current_biome == "hell":
        for _ in range(15):
            lx, ly = get_free_tile(level_map, occupied_tiles)
            lava_tiles.append([lx, ly])
            
    level_bonus = (current_level - 1) * 5
    
    if current_level % 3 == 0:
        is_boss_level = True
        enemy_type = "boss"
        enemy_hp = 200 + level_bonus * 2
        enemy_max_hp = enemy_hp
        enemy_atk, enemy_speed, enemy_color = 20 + current_level, 1, (139, 0, 0)
    else:
        is_boss_level = False
        enemy_type = random.choice(["slime", "rat", "skeleton", "bat"])
        if enemy_type == "slime":
            enemy_hp = 50 + level_bonus
            enemy_max_hp = enemy_hp
            enemy_atk, enemy_speed, enemy_color = 10 + current_level, 1, (255, 50, 50)
        elif enemy_type == "rat":
            enemy_hp = 30 + level_bonus
            enemy_max_hp = enemy_hp
            enemy_atk, enemy_speed, enemy_color = 5 + current_level, 2, (160, 82, 45)
        elif enemy_type == "skeleton":
            enemy_hp = 40 + level_bonus
            enemy_max_hp = enemy_hp
            enemy_atk, enemy_speed, enemy_color = 12 + current_level, 1, (220, 220, 220)
        else:
            enemy_hp = 20 + level_bonus
            enemy_max_hp = enemy_hp
            enemy_atk, enemy_speed, enemy_color = 5 + current_level, 2, (100, 0, 100)

    enemy_x, enemy_y = get_free_tile(level_map, occupied_tiles)
    enemy_vis_x, enemy_vis_y = enemy_x, enemy_y
    enemy_alive, enemy_stunned = True, 0
    
    potion_x, potion_y = get_free_tile(level_map, occupied_tiles)
    potion_alive = True
    
    buff_x, buff_y = get_free_tile(level_map, occupied_tiles)
    buff_alive = True

    sword_x, sword_y = get_free_tile(level_map, occupied_tiles)
    sword_alive = True

    bow_x, bow_y = get_free_tile(level_map, occupied_tiles)
    bow_alive = True

    axe_x, axe_y = get_free_tile(level_map, occupied_tiles)
    axe_alive = True
    
    if is_boss_level:
        chest_x, chest_y = player_x + 2, player_y
        if level_map[chest_y][chest_x] != 0:
            chest_alive = False
        else:
            chest_alive = True
            occupied_tiles.append((chest_x, chest_y))
    else:
        chest_x, chest_y = get_free_tile(level_map, occupied_tiles)
        chest_alive = True
    
    barrels = []
    for _ in range(8):
        bx, by = get_free_tile(level_map, occupied_tiles)
        barrels.append([bx, by])
            
    spike_traps = []
    for _ in range(10):
        sx, sy = get_free_tile(level_map, occupied_tiles)
        spike_traps.append([sx, sy])

    portal_alive = False

running = True
while running:
    anim_timer += 1
    
    if game_state == "MAIN_MENU":
        screen.fill((15, 15, 20))
        title = title_font.render(texts[current_lang]["title"], True, (200, 0, 0))
        screen.blit(title, (WIDTH//2 - title.get_width()//2, 150))
        
        text1 = font.render(texts[current_lang]["menu_start"], True, (255, 255, 255))
        text2 = font.render(texts[current_lang]["menu_exit"], True, (255, 255, 255))
        text_lang = font.render(texts[current_lang]["menu_lang"], True, (150, 150, 150))
        
        screen.blit(text1, (WIDTH//2 - text1.get_width()//2, 300))
        screen.blit(text2, (WIDTH//2 - text2.get_width()//2, 350))
        screen.blit(text_lang, (WIDTH//2 - text_lang.get_width()//2, 450))
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT: running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1: game_state = "CHAR_SELECT"
                elif event.key == pygame.K_2: running = False
                elif event.key == pygame.K_l: current_lang = "en" if current_lang == "ru" else "ru"

    elif game_state == "CHAR_SELECT":
        screen.fill((15, 15, 20))
        title = big_font.render(texts[current_lang]["char_title"], True, (255, 255, 255))
        screen.blit(title, (WIDTH//2 - title.get_width()//2, 30))
        
        card_w, card_h = 200, 300
        gap = 40
        start_x = (WIDTH - (card_w * 3 + gap * 2)) // 2
        card_y = 110

        cards = [
            {"id": 1, "name": texts[current_lang]["spider_name"], "hp": 50, "dmg": 20, "ability": texts[current_lang]["spider_ability"], "color": (200, 0, 0), "img": player_img if has_player_img else None},
            {"id": 2, "name": texts[current_lang]["harry_name"], "hp": 70, "dmg": 30, "ability": texts[current_lang]["harry_ability"], "color": (150, 50, 255), "img": harry_img if has_harry_img else None},
            {"id": 3, "name": texts[current_lang]["me_name"], "hp": 120, "dmg": 15, "ability": texts[current_lang]["me_ability"], "color": (0, 255, 0), "img": myself_img if has_myself_img else None}
        ]

        for i, card in enumerate(cards):
            cx = start_x + i * (card_w + gap)
            pygame.draw.rect(screen, (30, 30, 35), (cx, card_y, card_w, card_h))
            pygame.draw.rect(screen, card["color"], (cx, card_y, card_w, card_h), 4)
            
            if card["img"]:
                img_rect = card["img"].get_rect(center=(cx + card_w//2, card_y + 90))
                screen.blit(card["img"], img_rect)
            else:
                pygame.draw.rect(screen, card["color"], (cx + card_w//2 - 40, card_y + 50, 80, 80))
                
            name_surf = card_font.render(card["name"], True, (255, 255, 255))
            screen.blit(name_surf, (cx + card_w//2 - name_surf.get_width()//2, card_y + 150))
            hp_surf = stat_font.render(f"HP: {card['hp']}", True, (0, 255, 0))
            screen.blit(hp_surf, (cx + 20, card_y + 190))
            dmg_surf = stat_font.render(f"DMG: {card['dmg']}", True, (255, 100, 100))
            screen.blit(dmg_surf, (cx + 20, card_y + 215))
            ab_surf = stat_font.render(card["ability"], True, (150, 150, 255))
            screen.blit(ab_surf, (cx + 20, card_y + 240))
            key_surf = big_font.render(str(card["id"]), True, (200, 200, 200))
            screen.blit(key_surf, (cx + card_w//2 - key_surf.get_width()//2, card_y + 260))

        hint_surf = font.render(texts[current_lang]["char_hint"], True, (150, 150, 150))
        screen.blit(hint_surf, (WIDTH//2 - hint_surf.get_width()//2, 440))
        back_surf = font.render(texts[current_lang]["char_back"], True, (100, 100, 100))
        screen.blit(back_surf, (WIDTH//2 - back_surf.get_width()//2, 480))

        for event in pygame.event.get():
            if event.type == pygame.QUIT: running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE: game_state = "MAIN_MENU"
                elif event.key == pygame.K_l: current_lang = "en" if current_lang == "ru" else "ru"
                elif event.key == pygame.K_1:
                    player_char, player_color = texts[current_lang]["spider_name"], (200, 0, 0)
                    player_hp, player_max_hp, base_atk = 50, 50, 20
                    current_player_img = player_img if has_player_img else None
                    game_state, current_level, inventory_potions, player_speed_boost = "PLAYING", 1, 0, 0
                    has_sword, has_staff, staff_uses, has_bow, has_axe = False, False, 0, False, False
                    particles = []
                    setup_level()
                elif event.key == pygame.K_2:
                    player_char, player_color = texts[current_lang]["harry_name"], (150, 50, 255)
                    player_hp, player_max_hp, base_atk = 70, 70, 30
                    current_player_img = harry_img if has_harry_img else None
                    game_state, current_level, inventory_potions, player_speed_boost = "PLAYING", 1, 0, 0
                    has_sword, has_staff, staff_uses, has_bow, has_axe = False, False, 0, False, False
                    particles = []
                    setup_level()
                elif event.key == pygame.K_3:
                    player_char, player_color = texts[current_lang]["me_name"], (0, 255, 0)
                    player_hp, player_max_hp, base_atk = 120, 120, 15
                    current_player_img = myself_img if has_myself_img else None
                    game_state, current_level, inventory_potions, player_speed_boost = "PLAYING", 1, 0, 0
                    has_sword, has_staff, staff_uses, has_bow, has_axe = False, False, 0, False, False
                    particles = []
                    setup_level()

    elif game_state == "PLAYING":
        player_atk = base_atk + (current_level - 1) * 3
        if has_sword: player_atk += 25
        if has_axe: player_atk += 40
        if has_bow: player_atk += 10

        player_moved = False
        enemy_attacked = False

        for event in pygame.event.get():
            if event.type == pygame.QUIT: running = False
            if event.type == pygame.KEYDOWN:
                new_x, new_y = player_x, player_y
                
                if event.key in (pygame.K_w, pygame.K_s, pygame.K_a, pygame.K_d):
                    if player_stun > 0:
                        player_stun -= 1
                        player_moved = True
                    else:
                        if event.key == pygame.K_w: new_y -= 1; player_moved = True; player_facing = (0, -1)
                        elif event.key == pygame.K_s: new_y += 1; player_moved = True; player_facing = (0, 1)
                        elif event.key == pygame.K_a: new_x -= 1; player_moved = True; player_facing = (-1, 0)
                        elif event.key == pygame.K_d: new_x += 1; player_moved = True; player_facing = (1, 0)
                        
                elif event.key == pygame.K_ESCAPE: game_state = "PAUSED"
                
                elif event.key == pygame.K_e:
                    if inventory_potions > 0 and player_hp < player_max_hp:
                        inventory_potions -= 1
                        player_hp = min(player_max_hp, player_hp + 30)
                        player_moved = True
                
                elif event.key == pygame.K_SPACE and enemy_alive:
                    dist = abs(player_x - enemy_x) + abs(player_y - enemy_y)
                    
                    if player_x < enemy_x: player_facing = (1, 0)
                    elif player_x > enemy_x: player_facing = (-1, 0)
                    elif player_y < enemy_y: player_facing = (0, 1)
                    elif player_y > enemy_y: player_facing = (0, -1)

                    if has_bow and dist <= 4:
                        enemy_hp -= player_atk
                        enemy_attacked = True
                        play_hit()
                        arrows.append({
                            "x": player_vis_x, "y": player_vis_y,
                            "tx": enemy_x, "ty": enemy_y,
                            "progress": 0.0, "speed": 0.15, "life": 15
                        })
                        spawn_particles(enemy_x, enemy_y, (255, 100, 0), 10)
                        blood_splats.append([enemy_x, enemy_y])
                        if is_boss_level and enemy_hp > 0: boss_hits += 1
                        if enemy_hp <= 0: 
                            enemy_alive = False
                            spawn_particles(enemy_x, enemy_y, enemy_color, 30)
                            portal_alive, portal_x, portal_y = True, enemy_x, enemy_y
                    elif player_char == texts[current_lang]["spider_name"] and dist == 2:
                        if has_staff and staff_uses > 0:
                            enemy_hp -= enemy_max_hp // 2
                            staff_uses -= 1
                            player_stun = 1
                            if staff_uses <= 0: has_staff = False
                        else: enemy_hp -= player_atk
                        enemy_attacked = True
                        play_hit()
                        spawn_particles(enemy_x, enemy_y, enemy_color, 5)
                        blood_splats.append([enemy_x, enemy_y])
                        if is_boss_level and enemy_hp > 0: boss_hits += 1
                        if enemy_hp <= 0: 
                            enemy_alive = False
                            spawn_particles(enemy_x, enemy_y, enemy_color, 30)
                            portal_alive, portal_x, portal_y = True, enemy_x, enemy_y
                    elif player_char == texts[current_lang]["harry_name"] and dist == 2:
                        enemy_stunned = 1
                        enemy_attacked = True
                
                if 0 <= new_x < GRID_WIDTH and 0 <= new_y < GRID_HEIGHT:
                    if level_map[new_y][new_x] == 0:
                        if [new_x, new_y] in barrels:
                            barrels.remove([new_x, new_y])
                            if random.random() < 0.6: inventory_potions += 1
                            player_moved = True
                        elif enemy_alive and new_x == enemy_x and new_y == enemy_y:
                            if has_staff and staff_uses > 0:
                                enemy_hp -= enemy_max_hp // 2
                                staff_uses -= 1
                                player_stun = 1
                                if staff_uses <= 0: has_staff = False
                            else: enemy_hp -= player_atk
                            enemy_attacked = True
                            play_hit()
                            spawn_particles(enemy_x, enemy_y, enemy_color, 5)
                            blood_splats.append([enemy_x, enemy_y])
                            if is_boss_level and enemy_hp > 0: boss_hits += 1
                            if enemy_hp <= 0: 
                                enemy_alive = False
                                spawn_particles(enemy_x, enemy_y, enemy_color, 30)
                                portal_alive, portal_x, portal_y = True, enemy_x, enemy_y
                                if player_char == texts[current_lang]["me_name"]: player_hp = min(player_max_hp, player_hp + 20)
                        else:
                            player_x, player_y = new_x, new_y
                            for _ in range(5):
                                dust_particles.append({
                                    "x": player_vis_x * TILE_SIZE + TILE_SIZE // 2,
                                    "y": player_vis_y * TILE_SIZE + TILE_SIZE - 5,
                                    "vx": random.uniform(-1.5, 1.5),
                                    "vy": random.uniform(-2, 0),
                                    "life": random.randint(10, 20),
                                    "max_life": 20
                                })
                            
                            if [player_x, player_y] in toxic_tiles:
                                player_hp -= int(player_max_hp * 0.3)
                                damage_flash = 15
                                play_hit()
                                blood_splats.append([player_x, player_y])
                                if player_hp < 1: player_hp = 1
                            if [player_x, player_y] in lava_tiles:
                                player_hp -= 20
                                damage_flash = 15
                                play_hit()
                                spawn_particles(player_x, player_y, (255, 100, 0), 15)
                                if player_hp < 1: player_hp = 1
                            
                            if portal_alive and player_x == portal_x and player_y == portal_y:
                                current_level += 1
                                if current_level > 5:
                                    game_state = "GAME_WIN"
                                else:
                                    setup_level()
                            else:
                                if potion_alive and player_x == potion_x and player_y == potion_y:
                                    inventory_potions += 1; potion_alive = False
                                if buff_alive and player_x == buff_x and player_y == buff_y:
                                    player_speed_boost = 3; buff_alive = False
                                if sword_alive and player_x == sword_x and player_y == sword_y:
                                    has_sword, has_bow, has_axe = True, False, False
                                    sword_alive = False
                                    spawn_particles(player_x, player_y, (220, 220, 220), 10)
                                if bow_alive and player_x == bow_x and player_y == bow_y:
                                    has_bow, has_sword, has_axe = True, False, False
                                    bow_alive = False
                                    spawn_particles(player_x, player_y, (0, 255, 0), 10)
                                if axe_alive and player_x == axe_x and player_y == axe_y:
                                    has_axe, has_sword, has_bow = True, False, False
                                    axe_alive = False
                                    spawn_particles(player_x, player_y, (200, 100, 50), 10)
                                if chest_alive and player_x == chest_x and player_y == chest_y:
                                    if is_boss_level: 
                                        has_staff, staff_uses = True, 2
                                        has_sword, has_bow, has_axe = False, False, False
                                    else: player_max_hp += 20; player_hp += 20
                                    chest_alive = False
                                    spawn_particles(player_x, player_y, (255, 215, 0), 15)
                            
                if is_boss_level and boss_hits >= 2 and not ult_used and enemy_alive:
                    ult_used = True
                    for _ in range(12):
                        tx, ty = enemy_x + random.randint(-3, 3), enemy_y + random.randint(-3, 3)
                        if 0 <= tx < GRID_WIDTH and 0 <= ty < GRID_HEIGHT and level_map[ty][tx] == 0:
                            if [tx, ty] not in toxic_tiles: toxic_tiles.append([tx, ty])
                                
                if player_moved or enemy_attacked:
                    turn_counter += 1
                    spikes_up = (turn_counter % 3 == 0)
                    if [player_x, player_y] in spike_traps and spikes_up:
                        player_hp -= 15
                        damage_flash = 15
                        play_hit()
                        spawn_particles(player_x, player_y, (200, 200, 200), 10)
                        blood_splats.append([player_x, player_y])
                    
                    if player_speed_boost > 0: player_speed_boost -= 1 
                    else:
                        if enemy_alive:
                            if enemy_stunned > 0: enemy_stunned -= 1
                            else:
                                for _ in range(enemy_speed):
                                    dx, dy = player_x - enemy_x, player_y - enemy_y
                                    dist_to_player = abs(dx) + abs(dy)
                                    
                                    if enemy_type == "skeleton":
                                        if dist_to_player <= 3 and dist_to_player > 1:
                                            player_hp -= enemy_atk
                                            damage_flash = 15
                                            play_hit()
                                            spawn_particles(player_x, player_y, (200, 200, 200), 5)
                                            blood_splats.append([player_x, player_y])
                                            break
                                        elif dist_to_player == 1:
                                            step_x = 1 if dx > 0 else (-1 if dx < 0 else 0)
                                            step_y = 1 if dy > 0 else (-1 if dy < 0 else 0)
                                            moved = False
                                            if step_x != 0 and level_map[enemy_y][enemy_x - step_x] == 0:
                                                enemy_x -= step_x
                                                moved = True
                                            elif step_y != 0 and level_map[enemy_y - step_y][enemy_x] == 0:
                                                enemy_y -= step_y
                                                moved = True
                                            
                                            if not moved:
                                                player_hp -= enemy_atk
                                                damage_flash = 15
                                                play_hit()
                                                break
                                        else:
                                            if dx > 0 and level_map[enemy_y][enemy_x + 1] == 0: enemy_x += 1
                                            elif dx < 0 and level_map[enemy_y][enemy_x - 1] == 0: enemy_x -= 1
                                            elif dy > 0 and level_map[enemy_y + 1][enemy_x] == 0: enemy_y += 1
                                            elif dy < 0 and level_map[enemy_y - 1][enemy_x] == 0: enemy_y -= 1
                                    elif enemy_type == "bat":
                                        if dist_to_player == 1:
                                            player_hp -= enemy_atk
                                            damage_flash = 15
                                            play_hit()
                                            break
                                        else:
                                            if random.random() < 0.7:
                                                if dx > 0: step_x = 1
                                                elif dx < 0: step_x = -1
                                                else: step_x = 0
                                                if dy > 0: step_y = 1
                                                elif dy < 0: step_y = -1
                                                else: step_y = 0
                                            else:
                                                step_x = random.choice([-1, 0, 1])
                                                step_y = random.choice([-1, 0, 1])
                                            
                                            if level_map[enemy_y + step_y][enemy_x + step_x] == 0:
                                                enemy_x += step_x; enemy_y += step_y
                                    else:
                                        if dist_to_player == 1: 
                                            player_hp -= enemy_atk
                                            damage_flash = 15
                                            play_hit()
                                            spawn_particles(player_x, player_y, player_color, 5)
                                            if ult_used: spawn_particles(player_x, player_y, (50, 200, 50), 10)
                                            blood_splats.append([player_x, player_y])
                                            break
                                        else: 
                                            step_x, step_y = 0, 0
                                            if dx > 0: step_x = 1
                                            elif dx < 0: step_x = -1
                                            elif dy > 0: step_y = 1
                                            elif dy < 0: step_y = -1
                                            if level_map[enemy_y + step_y][enemy_x + step_x] == 0:
                                                enemy_x += step_x; enemy_y += step_y
                                        
                if player_hp <= 0:
                    spawn_particles(player_x, player_y, player_color, 40)
                    game_state = "GAME_OVER"

        spikes_up = (turn_counter % 3 == 0) and turn_counter > 0
        player_vis_x += (player_x - player_vis_x) * 0.2
        player_vis_y += (player_y - player_vis_y) * 0.2
        enemy_vis_x += (enemy_x - enemy_vis_x) * 0.2
        enemy_vis_y += (enemy_y - enemy_vis_y) * 0.2

        if is_boss_level and ult_used and enemy_alive and random.random() < 0.2:
            particles.append({
                "x": enemy_vis_x * TILE_SIZE + TILE_SIZE * 1.5, "y": enemy_vis_y * TILE_SIZE + TILE_SIZE * 2.5,
                "vx": random.uniform(-1.5, 1.5), "vy": random.uniform(0, 2),
                "life": random.randint(20, 40), "max_life": 40, "color": (50, 200, 50)
            })

        for p in particles[:]:
            p["x"] += p["vx"]; p["y"] += p["vy"]; p["vy"] += 0.3; p["life"] -= 1
            if p["life"] <= 0: particles.remove(p)
            
        for d in dust_particles[:]:
            d["x"] += d["vx"]; d["y"] += d["vy"]; d["life"] -= 1
            if d["life"] <= 0: dust_particles.remove(d)
            
        for a in arrows[:]:
            a["life"] -= 1
            a["progress"] += a["speed"]
            if a["progress"] >= 1.0 or a["life"] <= 0: 
                arrows.remove(a)

        if current_biome == "hell":
            screen.fill((30, 10, 10))
        else:
            screen.fill((20, 20, 20))
        
        for y in range(GRID_HEIGHT):
            for x in range(GRID_WIDTH):
                pixel_x, pixel_y = x * TILE_SIZE, y * TILE_SIZE
                if level_map[y][x] == 1:
                    if current_biome == "hell":
                        shade = (x * 7 + y * 13) % 10 - 5
                        wall_col = (80 + shade, 20 + shade, 20 + shade)
                    else:
                        shade = (x * 7 + y * 13) % 10 - 5
                        wall_col = (60 + shade, 60 + shade, 70 + shade)
                    pygame.draw.rect(screen, wall_col, (pixel_x, pixel_y, TILE_SIZE, TILE_SIZE))
                    pygame.draw.line(screen, (40, 40, 50), (pixel_x, pixel_y + 20), (pixel_x + TILE_SIZE, pixel_y + 20), 2)
                    pygame.draw.line(screen, (40, 40, 50), (pixel_x + 20, pixel_y), (pixel_x + 20, pixel_y + 20), 2)
                    pygame.draw.line(screen, (40, 40, 50), (pixel_x + 10, pixel_y + 20), (pixel_x + 10, pixel_y + TILE_SIZE), 2)
                    pygame.draw.line(screen, (40, 40, 50), (pixel_x + 30, pixel_y + 20), (pixel_x + 30, pixel_y + TILE_SIZE), 2)
                    pygame.draw.rect(screen, (30, 30, 40), (pixel_x, pixel_y, TILE_SIZE, TILE_SIZE), 1)
                else:
                    if current_biome == "hell":
                        floor_color = (40, 20, 20) if (x + y) % 2 == 0 else (45, 25, 25)
                    else:
                        floor_color = (25, 25, 30) if (x + y) % 2 == 0 else (30, 30, 35)
                        
                    pygame.draw.rect(screen, floor_color, (pixel_x, pixel_y, TILE_SIZE, TILE_SIZE))
                    shadow_col = (15, 15, 20) if current_biome == "dungeon" else (20, 5, 5)
                    if y > 0 and level_map[y-1][x] == 1: pygame.draw.rect(screen, shadow_col, (pixel_x, pixel_y, TILE_SIZE, 8))
                    if y < GRID_HEIGHT - 1 and level_map[y+1][x] == 1: pygame.draw.rect(screen, shadow_col, (pixel_x, pixel_y + TILE_SIZE - 8, TILE_SIZE, 8))
                    if x > 0 and level_map[y][x-1] == 1: pygame.draw.rect(screen, shadow_col, (pixel_x, pixel_y, 8, TILE_SIZE))
                    if x < GRID_WIDTH - 1 and level_map[y][x+1] == 1: pygame.draw.rect(screen, shadow_col, (pixel_x + TILE_SIZE - 8, pixel_y, 8, TILE_SIZE))
                    if (x * 3 + y * 7) % 11 == 0: pygame.draw.line(screen, (20, 20, 25) if current_biome == "dungeon" else (20, 5, 5), (pixel_x + 10, pixel_y + 10), (pixel_x + 20, pixel_y + 30), 1)
                        
        if (current_level == 1 or current_level == 4) and intro_alpha < 100:
            sx, sy = 10, 7
            pygame.draw.rect(screen, (50, 50, 50) if current_biome == "dungeon" else (80, 20, 20), (sx * TILE_SIZE, sy * TILE_SIZE, TILE_SIZE, TILE_SIZE))
            pygame.draw.line(screen, (100, 100, 100), (sx*TILE_SIZE, sy*TILE_SIZE+10), (sx*TILE_SIZE+TILE_SIZE, sy*TILE_SIZE+10), 3)
            pygame.draw.line(screen, (100, 100, 100), (sx*TILE_SIZE, sy*TILE_SIZE+20), (sx*TILE_SIZE+TILE_SIZE, sy*TILE_SIZE+20), 3)
            pygame.draw.line(screen, (100, 100, 100), (sx*TILE_SIZE, sy*TILE_SIZE+30), (sx*TILE_SIZE+TILE_SIZE, sy*TILE_SIZE+30), 3)

        for bx, by in blood_splats:
            pygame.draw.circle(screen, (120, 0, 0), (bx * TILE_SIZE + 15, by * TILE_SIZE + 25), 6)
            pygame.draw.circle(screen, (90, 0, 0), (bx * TILE_SIZE + 25, by * TILE_SIZE + 30), 4)
            pygame.draw.circle(screen, (100, 0, 0), (bx * TILE_SIZE + 10, by * TILE_SIZE + 35), 3)

        for tx, ty in torches:
            pygame.draw.circle(screen, (100, 60, 0), (tx*TILE_SIZE + 20, ty*TILE_SIZE + 15), 12)
            pygame.draw.circle(screen, (255, 120, 0), (tx*TILE_SIZE + 20, ty*TILE_SIZE + 15), 7)
            pygame.draw.circle(screen, (255, 220, 0), (tx*TILE_SIZE + 20, ty*TILE_SIZE + 15), 4)
            pygame.draw.rect(screen, (80, 40, 0), (tx*TILE_SIZE + 16, ty*TILE_SIZE + 20, 8, 15))
            
        for lx, ly in lava_tiles:
            pygame.draw.rect(screen, (255, 80, 0), (lx * TILE_SIZE, ly * TILE_SIZE, TILE_SIZE, TILE_SIZE))
            pygame.draw.circle(screen, (255, 200, 0), (lx * TILE_SIZE + 10, ly * TILE_SIZE + 10), 5)
            pygame.draw.circle(screen, (255, 200, 0), (lx * TILE_SIZE + 30, ly * TILE_SIZE + 20), 6)
            pygame.draw.circle(screen, (255, 200, 0), (lx * TILE_SIZE + 15, ly * TILE_SIZE + 35), 4)

        for tx, ty in toxic_tiles:
            pygame.draw.rect(screen, (50, 200, 50), (tx * TILE_SIZE, ty * TILE_SIZE, TILE_SIZE, TILE_SIZE))
            pygame.draw.circle(screen, (100, 255, 100), (tx * TILE_SIZE + 10, ty * TILE_SIZE + 10), 4)
            pygame.draw.circle(screen, (100, 255, 100), (tx * TILE_SIZE + 30, ty * TILE_SIZE + 25), 5)
            pygame.draw.circle(screen, (100, 255, 100), (tx * TILE_SIZE + 15, ty * TILE_SIZE + 35), 3)

        for sx, sy in spike_traps:
            pygame.draw.rect(screen, (50, 50, 50), (sx * TILE_SIZE, sy * TILE_SIZE, TILE_SIZE, TILE_SIZE))
            if spikes_up:
                pygame.draw.polygon(screen, (200, 200, 200), [(sx*TILE_SIZE+5, sy*TILE_SIZE+35), (sx*TILE_SIZE+15, sy*TILE_SIZE+15), (sx*TILE_SIZE+25, sy*TILE_SIZE+35)])
                pygame.draw.polygon(screen, (200, 200, 200), [(sx*TILE_SIZE+15, sy*TILE_SIZE+35), (sx*TILE_SIZE+25, sy*TILE_SIZE+15), (sx*TILE_SIZE+35, sy*TILE_SIZE+35)])
            else:
                pygame.draw.rect(screen, (30, 30, 30), (sx*TILE_SIZE+5, sy*TILE_SIZE+5, 30, 30))
                pygame.draw.circle(screen, (0, 0, 0), (sx*TILE_SIZE+10, sy*TILE_SIZE+10), 3)
                pygame.draw.circle(screen, (0, 0, 0), (sx*TILE_SIZE+20, sy*TILE_SIZE+15), 3)
                pygame.draw.circle(screen, (0, 0, 0), (sx*TILE_SIZE+30, sy*TILE_SIZE+10), 3)
                pygame.draw.circle(screen, (0, 0, 0), (sx*TILE_SIZE+15, sy*TILE_SIZE+25), 3)
                pygame.draw.circle(screen, (0, 0, 0), (sx*TILE_SIZE+25, sy*TILE_SIZE+30), 3)

        if chest_alive:
            pygame.draw.ellipse(screen, (10, 10, 15), (chest_x * TILE_SIZE + 5, chest_y * TILE_SIZE + 25, 30, 10))
            if is_boss_level and has_weapon_img: screen.blit(weapon_img, (chest_x * TILE_SIZE - TILE_SIZE // 2, chest_y * TILE_SIZE - TILE_SIZE // 2))
            else:
                pygame.draw.rect(screen, (255, 215, 0), (chest_x * TILE_SIZE, chest_y * TILE_SIZE, TILE_SIZE, TILE_SIZE))
                pygame.draw.rect(screen, (139, 69, 19), (chest_x * TILE_SIZE + 15, chest_y * TILE_SIZE + 15, 10, 10))

        if potion_alive: pygame.draw.rect(screen, (0, 150, 255), (potion_x * TILE_SIZE, potion_y * TILE_SIZE, TILE_SIZE, TILE_SIZE))
        if buff_alive: pygame.draw.rect(screen, (255, 255, 0), (buff_x * TILE_SIZE, buff_y * TILE_SIZE, TILE_SIZE, TILE_SIZE))
        
        if sword_alive:
            if has_sword_img: screen.blit(sword_img, (sword_x * TILE_SIZE - TILE_SIZE // 2, sword_y * TILE_SIZE - TILE_SIZE // 2))
            else: pygame.draw.rect(screen, (220, 220, 220), (sword_x * TILE_SIZE, sword_y * TILE_SIZE, TILE_SIZE, TILE_SIZE))
            
        if bow_alive:
            if has_bow_img: screen.blit(bow_img, (bow_x * TILE_SIZE - TILE_SIZE // 2, bow_y * TILE_SIZE - TILE_SIZE // 2))
            else: pygame.draw.rect(screen, (0, 255, 0), (bow_x * TILE_SIZE, bow_y * TILE_SIZE, TILE_SIZE, TILE_SIZE))
        if axe_alive:
            if has_axe_img: screen.blit(axe_img, (axe_x * TILE_SIZE - TILE_SIZE // 2, axe_y * TILE_SIZE - TILE_SIZE // 2))
            else: pygame.draw.rect(screen, (200, 100, 50), (axe_x * TILE_SIZE, axe_y * TILE_SIZE, TILE_SIZE, TILE_SIZE))
        if portal_alive: pygame.draw.rect(screen, (200, 0, 255), (portal_x * TILE_SIZE, portal_y * TILE_SIZE, TILE_SIZE, TILE_SIZE))
            
        for a in arrows:
            start_x = a["x"] * TILE_SIZE + TILE_SIZE // 2
            start_y = a["y"] * TILE_SIZE + TILE_SIZE // 2
            end_x = a["tx"] * TILE_SIZE + TILE_SIZE // 2
            end_y = a["ty"] * TILE_SIZE + TILE_SIZE // 2
            
            curr_x = start_x + (end_x - start_x) * a["progress"]
            curr_y = start_y + (end_y - start_y) * a["progress"]
            
            pygame.draw.circle(screen, (255, 255, 0), (int(curr_x), int(curr_y)), 5)
            pygame.draw.line(screen, (255, 255, 0), (int(curr_x), int(curr_y)), (int(curr_x - (end_x - start_x)*0.1), int(curr_y - (end_y - start_y)*0.1)), 2)

        for d in dust_particles:
            pygame.draw.circle(screen, (150, 150, 150), (int(d["x"]), int(d["y"])), max(1, int(d["life"] / 5)))

        is_player_moving = abs(player_vis_x - player_x) > 0.1 or abs(player_vis_y - player_y) > 0.1
        is_enemy_moving = abs(enemy_vis_x - enemy_x) > 0.1 or abs(enemy_vis_y - enemy_y) > 0.1
        
        player_bob = math.sin(anim_timer * 0.3) * 4 if is_player_moving else 0
        player_tilt = math.sin(anim_timer * 0.4) * 8 if is_player_moving else 0
        
        enemy_bob = math.sin(anim_timer * 0.3) * 4 if is_enemy_moving else 0
        enemy_tilt = math.sin(anim_timer * 0.4) * 8 if is_enemy_moving else 0

        if enemy_alive:
            if is_boss_level:
                pygame.draw.ellipse(screen, (10, 10, 15), (enemy_vis_x * TILE_SIZE - 15, enemy_vis_y * TILE_SIZE + 25, 70, 20))
                if has_boss_img: 
                    rot_boss = pygame.transform.rotate(boss_img, enemy_tilt)
                    rot_rect = rot_boss.get_rect(center=(enemy_vis_x * TILE_SIZE + TILE_SIZE // 2, enemy_vis_y * TILE_SIZE + TILE_SIZE // 2 + enemy_bob))
                    screen.blit(rot_boss, rot_rect.topleft)
                else: 
                    pygame.draw.rect(screen, enemy_color, (enemy_vis_x * TILE_SIZE - 20, enemy_vis_y * TILE_SIZE - 20 + enemy_bob, TILE_SIZE + 40, TILE_SIZE + 40))
                draw_hp_bar(screen, enemy_vis_x, enemy_vis_y, enemy_hp, enemy_max_hp, width=TILE_SIZE * 3)
            else:
                pygame.draw.ellipse(screen, (10, 10, 15), (enemy_vis_x * TILE_SIZE + 5, enemy_vis_y * TILE_SIZE + 25, 30, 10))
                
                draw_img = None
                if enemy_type == "slime" and has_slime_img: draw_img = slime_img
                elif enemy_type == "rat" and has_rat_img: draw_img = rat_img
                elif enemy_type == "skeleton" and has_skeleton_img: draw_img = skeleton_img
                elif enemy_type == "bat" and has_bat_img: draw_img = bat_img
                
                if draw_img:
                    rot_enemy = pygame.transform.rotate(draw_img, enemy_tilt)
                    rot_rect = rot_enemy.get_rect(center=(enemy_vis_x * TILE_SIZE + TILE_SIZE // 2, enemy_vis_y * TILE_SIZE + TILE_SIZE // 2 + enemy_bob))
                    screen.blit(rot_enemy, rot_rect.topleft)
                else:
                    pygame.draw.rect(screen, enemy_color, (enemy_vis_x * TILE_SIZE, enemy_vis_y * TILE_SIZE + enemy_bob, TILE_SIZE, TILE_SIZE))
                    draw_eyes(screen, enemy_vis_x, enemy_vis_y, player_vis_x, player_vis_y)
                draw_hp_bar(screen, enemy_vis_x, enemy_vis_y, enemy_hp, enemy_max_hp)
            if enemy_stunned > 0: pygame.draw.circle(screen, (255, 255, 0), (enemy_vis_x * TILE_SIZE + 20, enemy_vis_y * TILE_SIZE - 20), 5)

        pygame.draw.ellipse(screen, (10, 10, 15), (player_vis_x * TILE_SIZE + 5, player_vis_y * TILE_SIZE + 25, 30, 10))
        
        if current_player_img:
            rot_player = pygame.transform.rotate(current_player_img, player_tilt)
            rot_rect = rot_player.get_rect(center=(player_vis_x * TILE_SIZE + TILE_SIZE // 2, player_vis_y * TILE_SIZE + TILE_SIZE // 2 + player_bob))
            screen.blit(rot_player, rot_rect.topleft)
        else:
            pygame.draw.rect(screen, player_color, (player_vis_x * TILE_SIZE, player_vis_y * TILE_SIZE + player_bob, TILE_SIZE, TILE_SIZE))
            draw_eyes(screen, player_vis_x, player_vis_y, enemy_vis_x, enemy_vis_y)
            
        wx = player_vis_x * TILE_SIZE - TILE_SIZE // 2
        wy = player_vis_y * TILE_SIZE - TILE_SIZE // 2 + player_bob
        
        if player_facing == (1, 0): wx += 20
        elif player_facing == (-1, 0): wx -= 20
        elif player_facing == (0, -1): wy -= 20
        elif player_facing == (0, 1): wy += 20

        if has_bow and has_bow_img:
            screen.blit(bow_img, (wx, wy))
        elif has_axe and has_axe_img:
            screen.blit(axe_img, (wx, wy))
        elif has_staff and has_weapon_img:
            screen.blit(weapon_img, (wx, wy))
        elif has_sword:
            if has_sword_img:
                screen.blit(sword_img, (wx, wy))
            else:
                pygame.draw.rect(screen, (220, 220, 220), (wx + 20, wy + 20, 20, 20))

        draw_hp_bar(screen, player_vis_x, player_vis_y, player_hp, player_max_hp)
        name_text = name_font.render(player_char, True, (255, 255, 255))
        screen.blit(name_text, (player_vis_x * TILE_SIZE + TILE_SIZE//2 - name_text.get_width()//2, player_vis_y * TILE_SIZE - 50))

        level_text = font.render(f"{texts[current_lang]['lvl']} {current_level}", True, (255, 255, 255))
        screen.blit(level_text, (WIDTH - 150, 10))
        info_text = font.render(f"{texts[current_lang]['dmg']} {player_atk} | {texts[current_lang]['potions']} {inventory_potions}", True, (255, 255, 255))
        screen.blit(info_text, (10, 10))
        
        if has_staff: screen.blit(font.render(texts[current_lang]['staff'].format(staff_uses), True, (255, 165, 0)), (10, 35))
        elif has_bow: screen.blit(font.render(texts[current_lang]['bow'], True, (0, 255, 0)), (10, 35))
        elif has_axe: screen.blit(font.render(texts[current_lang]['axe'], True, (200, 100, 50)), (10, 35))
        elif has_sword: screen.blit(font.render(texts[current_lang]['sword'], True, (220, 220, 220)), (10, 35))

        if player_speed_boost > 0: screen.blit(font.render(f"Speed Boost: {player_speed_boost}", True, (255, 255, 0)), (10, 60))
        if player_stun > 0: screen.blit(font.render(texts[current_lang]['slow'], True, (255, 0, 0)), (10, 85))
        if is_boss_level and ult_used:
            boss_text = font.render(texts[current_lang]['boss_enraged'], True, (255, 50, 50))
            screen.blit(boss_text, (WIDTH//2 - boss_text.get_width()//2, HEIGHT - 60))

        screen.blit(font.render(texts[current_lang]['hint'], True, (150, 150, 150)), (10, HEIGHT - 30))

        for p in particles:
            pygame.draw.circle(screen, p["color"], (int(p["x"]), int(p["y"])), max(1, int(p["life"] / 5)))

        if (current_level == 1 or current_level == 4) and (intro_alpha > 0 or intro_timer > 0):
            if intro_timer > 0: intro_timer -= 1
            else:
                intro_alpha -= 1.2
                if intro_alpha < 0: intro_alpha = 0
            
            if intro_alpha > 0:
                fog_surface = pygame.Surface((WIDTH, HEIGHT))
                fog_surface.fill((0, 0, 0))
                fog_surface.set_alpha(int(intro_alpha))
                screen.blit(fog_surface, (0, 0))
                
                text_alpha = int(intro_alpha) if intro_timer <= 0 else 255
                text_alpha = min(255, int(intro_alpha * 1.5)) if intro_timer <= 0 else 255
                if text_alpha > 0:
                    txt_key = 'intro_hell' if current_biome == "hell" else 'intro'
                    intro_text_surface = big_font.render(texts[current_lang][txt_key], True, (255, 255, 255))
                    intro_text_surface.set_alpha(text_alpha)
                    screen.blit(intro_text_surface, (WIDTH//2 - intro_text_surface.get_width()//2, HEIGHT//2 - 20))

        if player_hp < player_max_hp * 0.3:
            pulse_alpha = int(150 + 100 * math.sin(anim_timer * 0.1))
            vignette_surf.set_alpha(pulse_alpha)
            screen.blit(vignette_surf, (0, 0))

        if damage_flash > 0:
            flash_surf = pygame.Surface((WIDTH, HEIGHT))
            flash_surf.fill((255, 0, 0))
            flash_surf.set_alpha(min(255, damage_flash * 15))
            screen.blit(flash_surf, (0, 0))
            damage_flash -= 1

    elif game_state == "PAUSED":
        pause_surface = pygame.Surface((WIDTH, HEIGHT))
        pause_surface.set_alpha(180)
        pause_surface.fill((0, 0, 0))
        screen.blit(pause_surface, (0, 0))
        
        title = big_font.render(texts[current_lang]['paused'], True, (255, 255, 255))
        screen.blit(title, (WIDTH//2 - title.get_width()//2, 200))
        
        text1 = font.render(texts[current_lang]['pause_resume'], True, (255, 255, 255))
        text2 = font.render(texts[current_lang]['pause_menu'], True, (255, 255, 255))
        screen.blit(text1, (WIDTH//2 - text1.get_width()//2, 300))
        screen.blit(text2, (WIDTH//2 - text2.get_width()//2, 350))
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT: running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1 or event.key == pygame.K_ESCAPE: game_state = "PLAYING"
                elif event.key == pygame.K_2: game_state = "MAIN_MENU"
        
    elif game_state == "GAME_OVER":
        screen.fill((50, 0, 0))
        go_text = big_font.render(texts[current_lang]['game_over'], True, (255, 0, 0))
        screen.blit(go_text, (WIDTH//2 - go_text.get_width()//2, HEIGHT//2 - 50))
        
        restart_text = font.render(texts[current_lang]['game_over_r'], True, (255, 255, 255))
        screen.blit(restart_text, (WIDTH//2 - restart_text.get_width()//2, HEIGHT//2 + 20))
        
        menu_text = font.render(texts[current_lang]['game_over_esc'], True, (150, 150, 150))
        screen.blit(menu_text, (WIDTH//2 - menu_text.get_width()//2, HEIGHT//2 + 50))

        for p in particles:
            pygame.draw.circle(screen, p["color"], (int(p["x"]), int(p["y"])), max(1, int(p["life"] / 5)))

        for event in pygame.event.get():
            if event.type == pygame.QUIT: running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    particles = []
                    game_state = "CHAR_SELECT"
                elif event.key == pygame.K_ESCAPE:
                    particles = []
                    game_state = "MAIN_MENU"

    elif game_state == "GAME_WIN":
        screen.fill((20, 50, 20))
        win_text = big_font.render(texts[current_lang]['win'], True, (0, 255, 0))
        screen.blit(win_text, (WIDTH//2 - win_text.get_width()//2, HEIGHT//2 - 60))
        
        sub_text = font.render(texts[current_lang]['win_text'], True, (255, 255, 255))
        screen.blit(sub_text, (WIDTH//2 - sub_text.get_width()//2, HEIGHT//2 + 10))
        
        menu_text = font.render(texts[current_lang]['win_esc'], True, (150, 150, 150))
        screen.blit(menu_text, (WIDTH//2 - menu_text.get_width()//2, HEIGHT//2 + 60))
        
        for p in particles:
            pygame.draw.circle(screen, p["color"], (int(p["x"]), int(p["y"])), max(1, int(p["life"] / 5)))

        for event in pygame.event.get():
            if event.type == pygame.QUIT: running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    particles = []
                    game_state = "MAIN_MENU"

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()