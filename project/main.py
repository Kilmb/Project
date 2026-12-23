import math
import os
import random
import pygame
from graphics import (
    BG_COLOR,
    draw_christmas_monkey,
    draw_fancy_gift,
    draw_ornament,
    draw_rotating_star,
    draw_speech_bubble,
    draw_tinsel_tuft,
)

pygame.init()
pygame.mixer.init()

PLAYLIST = ["LC.mp3", "HNY.mp3"]
available_tracks = [f for f in PLAYLIST if os.path.exists(f)]
current_track_idx = 0

MUSIC_END = pygame.USEREVENT + 1
pygame.mixer.music.set_endevent(MUSIC_END)
pygame.mixer.music.set_volume(0.6)


def play_next_track():
    global current_track_idx
    if not available_tracks:
        return
    try:
        pygame.mixer.music.load(available_tracks[current_track_idx])
        pygame.mixer.music.play()
        current_track_idx = (current_track_idx + 1) % len(available_tracks)
    except pygame.error:
        pass


BASE_W, BASE_H = 800, 700
screen = pygame.display.set_mode((BASE_W, BASE_H), pygame.RESIZABLE)
canvas = pygame.Surface((BASE_W, BASE_H))

pygame.display.set_caption("Волшебная 3D ёлка")
clock = pygame.time.Clock()

SNOW_GROUND = (235, 245, 255)
TRUNK_COLOR = (101, 67, 33)
GOLD = (255, 215, 0)
STAR_HOVER = (255, 250, 150)

ORNAMENT_COLORS = [
    (220, 30, 30),
    (30, 120, 230),
    (240, 180, 20),
    (180, 50, 220),
    (255, 100, 150),
]

TINSEL_COLORS = [
    (235, 240, 250),
    (255, 215, 60),
    (110, 215, 255),
]

font_l1 = pygame.font.SysFont(
    ["georgia", "times new roman", "arial"], 36, bold=True, italic=True
)
font_l2 = pygame.font.SysFont(
    ["georgia", "times new roman", "arial"], 42, bold=True, italic=True
)

s1 = font_l1.render("С Новым", True, (15, 25, 60))
t1 = font_l1.render("С Новым", True, GOLD)
s2 = font_l2.render("2027 годом!", True, (15, 25, 60))
t2 = font_l2.render("2027 годом!", True, GOLD)

rect_l1 = t1.get_rect(center=(165, 60))
rect_l2 = t2.get_rect(center=(165, 105))

full_rect = rect_l1.union(rect_l2)
glow_w = full_rect.width + 60
glow_h = full_rect.height + 36

text_glow = pygame.Surface((glow_w, glow_h), pygame.SRCALPHA)
pygame.draw.ellipse(text_glow, (255, 215, 0, 45), (0, 0, glow_w, glow_h))
glow_rect = text_glow.get_rect(center=full_rect.center)
glow_rect.y += 8

snow_font = pygame.font.SysFont(
    ["segoe print", "comic sans ms", "arial"], 32, bold=True, italic=True
)
groove_shadow = pygame.transform.rotate(
    snow_font.render("kod101", True, (115, 175, 230)), -7
)
groove_main = pygame.transform.rotate(
    snow_font.render("kod101", True, (85, 165, 240)), -7
)
snow_ridge = pygame.transform.rotate(
    snow_font.render("kod101", True, (255, 255, 255)), -7
)
SNOW_TEXT_POS = (635, 642)

EGE_PHRASES = [
    "while ege != 100: study()",
    "Продолжаем учиться на kod101!",
    "if megapolis: return skip()",
    "ЕГЭ по инфе: 100 баллов! [0 errors]",
    "import happy_2027 as holiday"
]

bubble_font = pygame.font.SysFont(["consolas", "courier new", "arial"], 16, bold=True)
cached_bubbles = [
    bubble_font.render(phrase, True, (140, 245, 180)) for phrase in EGE_PHRASES
]
current_phrase_idx = -1
bubble_timer = 0

CENTER_X = 460
STAR_Y = 110
TREE_BASE_Y = 580
MONKEY_POS = (95, 605)
rotation_angle = 0.0
ROTATION_SPEED = 0.02

tree_elements = []
tiers = [(110, 260, 140), (200, 400, 225), (320, 560, 305)]

for idx, (top_y, bot_y, max_r) in enumerate(tiers):
    layers = 16 + idx * 5
    for layer in range(layers):
        t = layer / layers
        y = top_y + t * (bot_y - top_y)
        r = max_r * t
        branches_in_ring = max(8, int(r * 0.22))

        for b in range(branches_in_ring):
            base_angle = (2 * math.pi * b / branches_in_ring) + (layer * 0.7)
            branch_r = r * random.uniform(0.75, 1.0)

            for _ in range(5):
                r1 = branch_r * random.uniform(0.7, 0.95)
                y1 = y + random.uniform(-4, 4)
                a1 = base_angle + random.uniform(-0.15, 0.15)

                needle_len = random.uniform(14, 24)
                r2 = r1 + needle_len
                y2 = y1 + random.uniform(4, 12)
                a2 = a1 + random.uniform(-0.12, 0.12)

                green_shade = (
                    random.randint(18, 42),
                    random.randint(110, 165),
                    random.randint(40, 70),
                )
                thickness = random.randint(2, 3)
                tree_elements.append((
                    "NEEDLE",
                    (r1, y1, a1, r2, y2, a2),
                    green_shade,
                    thickness,
                ))

ornament_rings_by_tier = [
    [(0.42, 4), (0.78, 6)],
    [(0.38, 6), (0.65, 8), (0.90, 10)],
    [(0.36, 8), (0.62, 10), (0.88, 12)],
]

color_counter = 0
for idx, (top_y, bot_y, max_r) in enumerate(tiers):
    rings = ornament_rings_by_tier[idx]
    for ring_idx, (t, count) in enumerate(rings):
        y = top_y + t * (bot_y - top_y)
        r = max_r * t - 2
        angle_offset = (math.pi / count) * (ring_idx % 2) + idx * 0.35
        for i in range(count):
            angle = (2 * math.pi * i / count) + angle_offset
            color = ORNAMENT_COLORS[color_counter % len(ORNAMENT_COLORS)]
            color_counter += 1
            tree_elements.append(("ORNAMENT", (r, y, angle), color, 9))

tinsel_points = 230
for i in range(tinsel_points):
    t = i / tinsel_points
    y = 140 + t * (545 - 140)
    r_at_y = 0
    for top_y, bot_y, max_r in tiers:
        if top_y <= y <= bot_y:
            tier_t = (y - top_y) / (bot_y - top_y)
            r_at_y = max(r_at_y, max_r * tier_t)
    r = r_at_y + 2
    angle = t * 7 * math.pi + math.sin(t * 28) * 0.06
    tinsel_col = TINSEL_COLORS[int(t * 3) % len(TINSEL_COLORS)]
    tree_elements.append(("TINSEL", (r, y, angle), tinsel_col, i))

garland_points = 115
for i in range(garland_points):
    t = i / garland_points
    y = 135 + t * (550 - 135)
    r_at_y = 0
    for top_y, bot_y, max_r in tiers:
        if top_y <= y <= bot_y:
            tier_t = (y - top_y) / (bot_y - top_y)
            r_at_y = max(r_at_y, max_r * tier_t)
    r = max(5, r_at_y - 5)
    angle = -t * 6 * math.pi + 1.2
    tree_elements.append(("GARLAND", (r, y, angle), None, i))

gifts = [
    {
        "x": CENTER_X - 155,
        "y": 545,
        "w": 66,
        "h": 50,
        "box_col": (210, 35, 55),
        "lid_col": (235, 55, 75),
        "rib_col": GOLD,
        "scale": 0.0,
        "delay": 0,
    },
    {
        "x": CENTER_X - 78,
        "y": 562,
        "w": 52,
        "h": 40,
        "box_col": (35, 105, 210),
        "lid_col": (55, 130, 235),
        "rib_col": (245, 245, 255),
        "scale": 0.0,
        "delay": 10,
    },
    {
        "x": CENTER_X + 32,
        "y": 548,
        "w": 72,
        "h": 52,
        "box_col": (145, 45, 190),
        "lid_col": (170, 65, 215),
        "rib_col": GOLD,
        "scale": 0.0,
        "delay": 20,
    },
    {
        "x": CENTER_X + 115,
        "y": 565,
        "w": 48,
        "h": 36,
        "box_col": (235, 140, 20),
        "lid_col": (250, 165, 45),
        "rib_col": (210, 30, 40),
        "scale": 0.0,
        "delay": 30,
    },
]

state = "IDLE"
magic_y = TREE_BASE_Y
magic_timer = 0
magic_particles = []
snowflakes = [
    [
        random.randint(0, BASE_W),
        random.randint(-BASE_H, 0),
        random.uniform(1.5, 4.0),
        random.randint(2, 4),
    ]
    for _ in range(180)
]

hint_font = pygame.font.SysFont("arial", 18)
hint_text = hint_font.render(
    "Нажмите на звезду (а потом кликайте на мартышку!)", True, (200, 210, 230)
)


def get_scale_params(win_w, win_h):
    scale = min(win_w / BASE_W, win_h / BASE_H)
    new_w = int(BASE_W * scale)
    new_h = int(BASE_H * scale)
    offset_x = (win_w - new_w) // 2
    offset_y = (win_h - new_h) // 2
    return scale, new_w, new_h, offset_x, offset_y


running = True
tick = 0

while running:
    tick += 1
    rotation_angle += ROTATION_SPEED

    win_w, win_h = screen.get_size()
    scale, new_w, new_h, offset_x, offset_y = get_scale_params(win_w, win_h)

    raw_mx, raw_my = pygame.mouse.get_pos()
    virt_mx = (raw_mx - offset_x) / scale if scale > 0 else 0
    virt_my = (raw_my - offset_y) / scale if scale > 0 else 0

    star_rect = pygame.Rect(CENTER_X - 32, STAR_Y - 32, 64, 64)
    is_star_hovered = star_rect.collidepoint((virt_mx, virt_my))

    monkey_rect = pygame.Rect(
        MONKEY_POS[0] - 48, MONKEY_POS[1] - 130, 105, 135
    )
    is_monkey_hovered = monkey_rect.collidepoint((virt_mx, virt_my))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.VIDEORESIZE:
            screen = pygame.display.set_mode(
                (max(300, event.w), max(250, event.h)), pygame.RESIZABLE
            )
        elif event.type == MUSIC_END:
            play_next_track()
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if is_star_hovered:
                if state == "IDLE":
                    state = "MAGIC"
                    magic_y = TREE_BASE_Y + 20
                    magic_timer = 0
                    play_next_track()
                    current_phrase_idx = 0
                    bubble_timer = 240
                else:
                    play_next_track()
                    for _ in range(30):
                        magic_particles.append([
                            CENTER_X,
                            STAR_Y,
                            random.uniform(-4.0, 4.0),
                            random.uniform(-4.0, 4.0),
                            random.randint(20, 40),
                        ])
            elif is_monkey_hovered:
                current_phrase_idx = (current_phrase_idx + 1) % len(
                    cached_bubbles
                )
                bubble_timer = 240
                for _ in range(22):
                    magic_particles.append([
                        MONKEY_POS[0] + 18,
                        MONKEY_POS[1] - 45,
                        random.uniform(-3.0, 3.5),
                        random.uniform(-4.5, -1.0),
                        random.randint(25, 45),
                    ])

    canvas.fill(BG_COLOR)

    pygame.draw.ellipse(
        canvas, SNOW_GROUND, (-100, TREE_BASE_Y - 10, BASE_W + 200, 180)
    )

    px, py = SNOW_TEXT_POS
    canvas.blit(snow_ridge, (px + 2, py + 2))
    canvas.blit(groove_shadow, (px - 1, py - 1))
    canvas.blit(groove_main, (px, py))

    pygame.draw.rect(canvas, TRUNK_COLOR, (CENTER_X - 18, 220, 36, 370))

    draw_christmas_monkey(
        canvas,
        MONKEY_POS[0],
        MONKEY_POS[1],
        tick,
        is_magic=(state in ("MAGIC", "SNOW") or bubble_timer > 0),
        is_hovered=is_monkey_hovered,
    )

    projected_items = []
    for item_type, coords, color, extra in tree_elements:
        if item_type == "NEEDLE":
            nr1, ny1, na1, nr2, ny2, na2 = coords
            ang1 = na1 + rotation_angle
            ang2 = na2 + rotation_angle

            x1_3d, z1_3d = nr1 * math.cos(ang1), nr1 * math.sin(ang1)
            x2_3d, z2_3d = nr2 * math.cos(ang2), nr2 * math.sin(ang2)

            sx1 = int(CENTER_X + x1_3d)
            sy1 = int(ny1 + z1_3d * 0.08)
            sx2 = int(CENTER_X + x2_3d)
            sy2 = int(ny2 + z2_3d * 0.08)

            avg_z = (z1_3d + z2_3d) / 2
            projected_items.append(
                (avg_z, "NEEDLE", (sx1, sy1, sx2, sy2), color, extra)
            )
        else:
            r, y, base_angle = coords
            curr_ang = base_angle + rotation_angle
            x_3d = r * math.cos(curr_ang)
            z_3d = r * math.sin(curr_ang)

            sx = int(CENTER_X + x_3d)
            sy = int(y + z_3d * 0.08)
            projected_items.append(
                (z_3d, item_type, (sx, sy), color, extra)
            )

    projected_items.sort(key=lambda item: item[0])

    for z, item_type, pos, color, extra in projected_items:
        depth_factor = 0.72 + 0.28 * ((z + 310) / 620)
        depth_factor = max(0.5, min(1.0, depth_factor))

        if item_type == "NEEDLE":
            sx1, sy1, sx2, sy2 = pos
            shaded_col = (
                int(color[0] * depth_factor),
                int(color[1] * depth_factor),
                int(color[2] * depth_factor),
            )
            pygame.draw.line(canvas, shaded_col, (sx1, sy1), (sx2, sy2), extra)

        elif item_type == "TINSEL":
            sx, sy = pos
            draw_tinsel_tuft(
                canvas, sx, sy, color, depth_factor, is_front=(z > 0)
            )

        elif item_type == "ORNAMENT":
            sx, sy = pos
            draw_ornament(
                canvas, sx, sy, extra, color, depth_factor, is_front=(z > 0)
            )

        elif item_type == "GARLAND":
            sx, sy = pos
            phase = extra
            is_energized = (state == "SNOW") or (
                state == "MAGIC" and sy >= magic_y
            )
            if (tick + phase * 2) % 40 < 25 or is_energized:
                col_idx = ((tick + phase) // 15) % len(ORNAMENT_COLORS)
                l_col = ORNAMENT_COLORS[col_idx]
                shaded_col = (
                    int(l_col[0] * depth_factor),
                    int(l_col[1] * depth_factor),
                    int(l_col[2] * depth_factor),
                )
                radius = 5 if (is_energized and z > 0) else 3
                pygame.draw.circle(canvas, shaded_col, (sx, sy), radius)
                if is_energized and z > 0:
                    pygame.draw.circle(canvas, (255, 255, 210), (sx, sy), 2)

    if state in ("MAGIC", "SNOW"):
        magic_timer += 1
        for g in gifts:
            if magic_timer > g["delay"] and g["scale"] < 1.0:
                t_anim = min(1.0, (magic_timer - g["delay"]) / 22.0)
                c1 = 1.70158
                c3 = c1 + 1
                g["scale"] = (
                    1 + c3 * pow(t_anim - 1, 3) + c1 * pow(t_anim - 1, 2)
                )

                if magic_timer == g["delay"] + 2:
                    cx = g["x"] + g["w"] // 2
                    cy = g["y"] + g["h"] // 2
                    for _ in range(18):
                        magic_particles.append([
                            cx,
                            cy,
                            random.uniform(-3.0, 3.0),
                            random.uniform(-4.0, -0.5),
                            random.randint(20, 35),
                        ])

    for g in gifts:
        draw_fancy_gift(canvas, g)

    if state == "MAGIC":
        magic_y -= 4
        progress = max(0.1, (magic_y - STAR_Y) / (TREE_BASE_Y - STAR_Y))
        curr_w = int(310 * progress)

        for _ in range(14):
            px = CENTER_X + random.randint(-curr_w - 20, curr_w + 20)
            py = magic_y + random.randint(-15, 15)
            magic_particles.append([
                px,
                py,
                random.uniform(-1.5, 1.5),
                random.uniform(-2.5, -0.5),
                random.randint(25, 45),
            ])

        glow_surface = pygame.Surface((BASE_W, BASE_H), pygame.SRCALPHA)
        pygame.draw.ellipse(
            glow_surface,
            (255, 230, 100, 110),
            (
                CENTER_X - curr_w - 25,
                magic_y - 20,
                (curr_w + 25) * 2,
                40,
            ),
        )
        canvas.blit(glow_surface, (0, 0))

        if magic_y <= STAR_Y:
            state = "SNOW"
            for _ in range(60):
                magic_particles.append([
                    CENTER_X,
                    STAR_Y,
                    random.uniform(-5, 5),
                    random.uniform(-5, 5),
                    random.randint(30, 60),
                ])

    for p in magic_particles[:]:
        p[0] += p[2]
        p[1] += p[3]
        p[4] -= 1
        if p[4] <= 0:
            magic_particles.remove(p)
        else:
            size = max(1, p[4] // 8)
            color = (255, 255, 180) if p[4] % 2 == 0 else GOLD
            pygame.draw.circle(canvas, color, (int(p[0]), int(p[1])), size)

    star_color = (
        STAR_HOVER if is_star_hovered else GOLD
    )
    if state == "SNOW":
        glow_surf = pygame.Surface((130, 130), pygame.SRCALPHA)
        pygame.draw.circle(glow_surf, (255, 230, 100, 85), (65, 65), 48)
        canvas.blit(glow_surf, (CENTER_X - 65, STAR_Y - 65))

    draw_rotating_star(
        canvas, (CENTER_X, STAR_Y), 31, 13, star_color, rotation_angle * 1.5
    )

    if state == "SNOW":
        for flake in snowflakes:
            flake[1] += flake[2]
            flake[0] += random.uniform(-0.5, 0.5)
            if flake[1] > BASE_H:
                flake[1] = random.randint(-20, -5)
                flake[0] = random.randint(0, BASE_W)
            pygame.draw.circle(
                canvas, (255, 255, 255), (int(flake[0]), int(flake[1])), flake[3]
            )

        canvas.blit(text_glow, glow_rect)
        canvas.blit(s1, (rect_l1.x + 2, rect_l1.y + 2))
        canvas.blit(t1, rect_l1)
        canvas.blit(s2, (rect_l2.x + 2, rect_l2.y + 2))
        canvas.blit(t2, rect_l2)

    if bubble_timer > 0 and current_phrase_idx >= 0:
        bubble_timer -= 1
        alpha = min(255, bubble_timer * 8) if bubble_timer < 32 else 255
        draw_speech_bubble(
            canvas,
            cached_bubbles[current_phrase_idx],
            MONKEY_POS[0],
            MONKEY_POS[1] - 135,
            alpha=alpha,
        )

    if state == "IDLE":
        canvas.blit(hint_text, (20, 20))

    screen.fill(BG_COLOR)
    scaled_canvas = pygame.transform.smoothscale(canvas, (new_w, new_h))
    screen.blit(scaled_canvas, (offset_x, offset_y))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
