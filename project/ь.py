import pygame
import random
import math
import colorsys

pygame.init()

WIDTH, HEIGHT = 900, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Магическая новогодняя ёлка 🎄")

clock = pygame.time.Clock()

# Цвета
BG = (8, 12, 35)
GOLD = (255, 215, 70)
WHITE = (255, 255, 255)

# Шрифты
font = pygame.font.SysFont("arial", 25, bold=True)

# Состояния анимации
magic_started = False
magic_finished = False
magic_progress = 0

snow = []
particles = []

# Снежинки
for _ in range(120):
    snow.append([
        random.randint(0, WIDTH),
        random.randint(0, HEIGHT),
        random.uniform(0.7, 2.5),
        random.randint(2, 5)
    ])

# Звёздное небо
stars = [
    (random.randint(0, WIDTH),
     random.randint(0, HEIGHT),
     random.randint(1, 3))
    for _ in range(70)
]

# Ёлочные шары
ornaments = []
for y in range(260, 550, 42):
    half_width = (y - 230) * 0.48
    for _ in range(5):
        x = random.randint(
            int(WIDTH // 2 - half_width),
            int(WIDTH // 2 + half_width)
        )
        ornaments.append((x, y + random.randint(-15, 15),
                          random.choice([
                              (255, 50, 70),
                              (60, 170, 255),
                              (255, 215, 50),
                              (255, 100, 210),
                              (180, 100, 255)
                          ])))

def draw_background():
    screen.fill(BG)

    for x, y, r in stars:
        pygame.draw.circle(screen, WHITE, (x, y), r)

def draw_tree():
    # Ствол
    pygame.draw.rect(screen, (105, 55, 25),
                     (425, 520, 50, 90))

    # Ярусы ёлки
    layers = [
        [(450, 180), (330, 340), (570, 340)],
        [(450, 260), (280, 440), (620, 440)],
        [(450, 340), (230, 550), (670, 550)]
    ]

    for points in layers:
        pygame.draw.polygon(screen, (12, 100, 48), points)
        pygame.draw.lines(screen, (35, 180, 80),
                          False, points, 4)

    # Дополнительные веточки
    for y in range(310, 540, 25):
        w = (y - 180) * 0.65
        pygame.draw.arc(
            screen, (25, 145, 65),
            (450 - w, y - 10, w * 2, 45),
            math.pi, 2 * math.pi, 3
        )

    # Игрушки
    for x, y, color in ornaments:
        pygame.draw.circle(screen, color, (x, y), 9)
        pygame.draw.circle(screen, WHITE, (x - 3, y - 3), 2)

    # Гирлянда
    for i in range(32):
        y = 270 + i * 8
        w = (y - 180) * 0.58
        x = 450 + math.sin(i * 0.75) * w

        hue = (pygame.time.get_ticks() / 1000 + i * 0.12) % 1
        color = colorsys.hsv_to_rgb(hue, 0.8, 1)
        color = tuple(int(c * 255) for c in color)

        pygame.draw.circle(screen, color, (int(x), y), 6)
        pygame.draw.circle(screen, WHITE, (int(x)-2, y-2), 2)

    # Звезда
    draw_star(450, 180, 34, GOLD)

def draw_star(x, y, radius, color):
    points = []
    for i in range(10):
        angle = math.pi * i / 5 - math.pi / 2
        r = radius if i % 2 == 0 else radius * 0.43
        points.append((
            x + math.cos(angle) * r,
            y + math.sin(angle) * r
        ))

    pygame.draw.polygon(screen, color, points)
    pygame.draw.polygon(screen, WHITE, points, 2)

def draw_gifts():
    gifts = [
        (310, 555, 75, 65, (220, 30, 65)),
        (390, 570, 90, 55, (40, 100, 230)),
        (500, 555, 75, 70, (170, 50, 200)),
        (580, 575, 70, 50, (230, 150, 30))
    ]

    for x, y, w, h, color in gifts:
        pygame.draw.rect(screen, color, (x, y, w, h))
        pygame.draw.rect(screen, GOLD,
                         (x + w // 2 - 4, y, 8, h))
        pygame.draw.rect(screen, GOLD,
                         (x, y + h // 2 - 4, w, 8))

        pygame.draw.arc(
            screen, GOLD,
            (x + 15, y - 18, 25, 30),
            0, math.pi, 4
        )
        pygame.draw.arc(
            screen, GOLD,
            (x + 35, y - 18, 25, 30),
            0, math.pi, 4
        )

def add_magic():
    for _ in range(12):
        y = random.uniform(530, 570)
        x = random.uniform(300, 600)

        particles.append([
            x, y,
            random.uniform(-1.5, 1.5),
            random.uniform(-4, -1),
            random.randint(2, 5),
            random.randint(0, 255)
        ])

def draw_magic():
    global magic_progress

    if magic_progress < 1:
        magic_progress += 0.003

    # Волна магического света снизу вверх
    wave_y = 550 - magic_progress * 390

    for i in range(5):
        width = 90 + i * 24
        rect = pygame.Rect(
            450 - width // 2,
            wave_y - i * 8,
            width,
            35 + i * 10
        )

        pygame.draw.ellipse(
            screen,
            (255, 220, 100),
            rect,
            2
        )

    add_magic()

    for p in particles[:]:
        p[0] += p[2]
        p[1] += p[3]
        p[5] += 5

        if p[1] < 130 or p[5] > 255:
            particles.remove(p)
            continue

        color = (255, random.randint(170, 240), 80)
        pygame.draw.circle(
            screen, color,
            (int(p[0]), int(p[1])),
            p[4]
        )

    if magic_progress >= 1:
        return True

    return False

def draw_snow():
    for flake in snow:
        flake[1] += flake[2]
        flake[0] += math.sin(flake[1] / 25) * 0.7

        if flake[1] > HEIGHT:
            flake[1] = -10
            flake[0] = random.randint(0, WIDTH)

        pygame.draw.circle(
            screen, WHITE,
            (int(flake[0]), int(flake[1])),
            flake[3]
        )

def draw_close_button():
    pygame.draw.circle(screen, (180, 35, 50), (855, 45), 25)
    pygame.draw.line(screen, WHITE, (845, 35), (865, 55), 4)
    pygame.draw.line(screen, WHITE, (865, 35), (845, 55), 4)

def draw_text():
    text = font.render(
        "Нажми на звезду и загадай желание!",
        True, GOLD
    )
    screen.blit(text, (WIDTH // 2 - text.get_width() // 2, 30))

running = True

while running:
    clock.tick(60)

    mouse_pos = pygame.mouse.get_pos()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = event.pos

            # Нажатие на крестик
            if math.dist((mx, my), (855, 45)) < 27:
                if magic_started:
                    magic_started = False
                    magic_finished = False
                    magic_progress = 0
                    particles.clear()

            # Нажатие на звезду
            elif not magic_started and not magic_finished:
                if math.dist((mx, my), (450, 180)) < 40:
                    magic_started = True

    draw_background()
    draw_tree()
    draw_gifts()

    if magic_started:
        magic_finished = draw_magic()

        if magic_finished:
            magic_started = False

    if magic_finished or magic_started:
        draw_snow()

    draw_text()

    if magic_started or magic_finished:
        draw_close_button()

    pygame.display.flip()

pygame.quit()