import math
import pygame

BG_COLOR = (10, 15, 35)


def draw_rotating_star(surface, center, outer_r, inner_r, color, angle_rot):
    cx, cy = center
    scale_x = math.cos(angle_rot)
    if abs(scale_x) < 0.06:
        effective_scale = 0.06 if scale_x >= 0 else -0.06
    else:
        effective_scale = scale_x

    pts = []
    for i in range(10):
        a = math.radians(i * 36 - 90)
        r = outer_r if i % 2 == 0 else inner_r
        x = cx + r * math.cos(a) * effective_scale
        y = cy + r * math.sin(a)
        pts.append((x, y))

    light_col = (
        min(255, color[0] + 45),
        min(255, color[1] + 45),
        min(255, color[2] + 90),
    )
    dark_col = (
        max(0, int(color[0] * 0.72)),
        max(0, int(color[1] * 0.68)),
        max(0, int(color[2] * 0.45)),
    )
    outline_col = (
        max(0, int(color[0] * 0.55)),
        max(0, int(color[1] * 0.50)),
        max(0, int(color[2] * 0.30)),
    )

    for i in range(10):
        p1 = pts[i]
        p2 = pts[(i + 1) % 10]
        is_lit = (i % 2 == 0) if effective_scale > 0 else (i % 2 != 0)
        facet_color = light_col if is_lit else dark_col
        pygame.draw.polygon(surface, facet_color, [(cx, cy), p1, p2])

    pygame.draw.polygon(surface, outline_col, pts, 1)
    for i in range(0, 10, 2):
        pygame.draw.line(surface, (255, 255, 225), (cx, cy), pts[i], 1)


def draw_ornament(surface, x, y, radius, color, depth_factor, is_front):
    base_col = (
        int(color[0] * depth_factor),
        int(color[1] * depth_factor),
        int(color[2] * depth_factor),
    )
    dark_col = (
        max(0, int(base_col[0] * 0.65)),
        max(0, int(base_col[1] * 0.65)),
        max(0, int(base_col[2] * 0.65)),
    )
    mid_light = (
        min(255, int(base_col[0] * 1.22 + 25)),
        min(255, int(base_col[1] * 1.22 + 25)),
        min(255, int(base_col[2] * 1.22 + 25)),
    )

    cap_w = max(4, int(radius * 0.7))
    cap_h = max(3, int(radius * 0.45))
    cap_col = (
        int(235 * depth_factor),
        int(195 * depth_factor),
        int(40 * depth_factor),
    )
    pygame.draw.circle(
        surface, cap_col, (x, y - radius - cap_h + 1), max(2, cap_w // 3), 1
    )
    pygame.draw.rect(
        surface,
        cap_col,
        (x - cap_w // 2, y - radius - cap_h // 2, cap_w, cap_h),
        border_radius=1,
    )

    pygame.draw.circle(surface, dark_col, (x, y), radius)
    pygame.draw.circle(
        surface, base_col, (x - 1, y - 1), max(1, radius - 1)
    )
    if radius >= 5:
        pygame.draw.circle(
            surface,
            mid_light,
            (x - radius // 3, y - radius // 3),
            max(2, int(radius * 0.52)),
        )

    if is_front:
        glare_x = x - max(2, int(radius * 0.38))
        glare_y = y - max(2, int(radius * 0.38))
        pygame.draw.circle(
            surface, (255, 255, 255), (glare_x, glare_y), max(1, radius // 4)
        )
        pygame.draw.circle(
            surface,
            (255, 255, 255),
            (glare_x + max(2, radius // 3), glare_y - 1),
            1,
        )


def draw_tinsel_tuft(surface, x, y, color, depth_factor, is_front):
    base_col = (
        int(color[0] * depth_factor),
        int(color[1] * depth_factor),
        int(color[2] * depth_factor),
    )
    bright_col = (
        min(255, int(base_col[0] + 65)),
        min(255, int(base_col[1] + 65)),
        min(255, int(base_col[2] + 65)),
    )
    pygame.draw.line(surface, base_col, (x - 6, y - 3), (x + 6, y + 3), 2)
    pygame.draw.line(surface, base_col, (x - 6, y + 3), (x + 6, y - 3), 2)
    pygame.draw.line(surface, bright_col, (x - 3, y - 5), (x + 3, y + 5), 1)
    pygame.draw.line(surface, bright_col, (x + 3, y - 5), (x - 3, y + 5), 1)
    if is_front:
        pygame.draw.circle(surface, (255, 255, 255), (x, y), 1)


def draw_fancy_gift(surface, gift):
    s = gift["scale"]
    if s <= 0.01:
        return

    w = int(gift["w"] * s)
    h = int(gift["h"] * s)
    if w < 4 or h < 4:
        return

    cx = gift["x"] + gift["w"] // 2
    bottom_y = gift["y"] + gift["h"]
    x = cx - w // 2
    y = bottom_y - h

    box_col = gift["box_col"]
    lid_col = gift["lid_col"]
    rib_col = gift["rib_col"]

    shadow_surf = pygame.Surface((w + 16, 14), pygame.SRCALPHA)
    pygame.draw.ellipse(shadow_surf, (170, 190, 215, 160), (0, 0, w + 16, 14))
    surface.blit(shadow_surf, (x - 8, bottom_y - 6))

    pygame.draw.rect(
        surface, box_col, (x, y, w, h), border_radius=max(2, int(4 * s))
    )

    rib_w = max(2, int(9 * s))
    pygame.draw.rect(surface, rib_col, (cx - rib_w // 2, y, rib_w, h))

    lid_h = max(3, int(11 * s))
    lid_overhang = max(2, int(4 * s))
    lid_rect = (x - lid_overhang, y - int(2 * s), w + lid_overhang * 2, lid_h)
    pygame.draw.rect(
        surface, lid_col, lid_rect, border_radius=max(2, int(3 * s))
    )

    pygame.draw.line(
        surface,
        (
            max(0, box_col[0] - 45),
            max(0, box_col[1] - 45),
            max(0, box_col[2] - 45),
        ),
        (x, y + lid_h - int(2 * s)),
        (x + w, y + lid_h - int(2 * s)),
        max(1, int(2 * s)),
    )

    pygame.draw.rect(
        surface, rib_col, (cx - rib_w // 2, y - int(2 * s), rib_w, lid_h)
    )

    bow_y = y - int(2 * s)
    loop_w = max(3, int(13 * s))
    loop_h = max(3, int(9 * s))

    pygame.draw.ellipse(
        surface,
        rib_col,
        (cx - loop_w - int(1 * s), bow_y - loop_h + 2, loop_w, loop_h),
    )
    pygame.draw.ellipse(
        surface,
        rib_col,
        (cx + int(1 * s), bow_y - loop_h + 2, loop_w, loop_h),
    )

    inner_w = max(1, loop_w // 2)
    inner_h = max(1, loop_h // 2)
    pygame.draw.ellipse(
        surface,
        BG_COLOR,
        (
            cx - loop_w + inner_w // 2,
            bow_y - loop_h + 2 + inner_h // 2,
            inner_w,
            inner_h,
        ),
    )
    pygame.draw.ellipse(
        surface,
        BG_COLOR,
        (
            cx + inner_w // 2,
            bow_y - loop_h + 2 + inner_h // 2,
            inner_w,
            inner_h,
        ),
    )

    knot_r = max(2, int(4 * s))
    pygame.draw.circle(surface, rib_col, (cx, bow_y), knot_r)


def draw_christmas_monkey(surface, x, y, tick, is_magic, is_hovered=False):
    FUR_DARK = (115, 68, 38)
    FUR_LIGHT = (232, 188, 142)
    RED = (205, 30, 45)
    GREEN = (30, 145, 65)
    WHITE = (248, 250, 255)
    GOLD = (255, 215, 0)
    LAPTOP_SILVER = (205, 215, 230)
    LAPTOP_DARK = (45, 55, 75)

    bob = (
        int(math.sin(tick * 0.14) * 3)
        if is_magic
        else int(math.sin(tick * 0.05) * 1)
    )
    by = y + bob

    shadow = pygame.Surface((115, 20), pygame.SRCALPHA)
    pygame.draw.ellipse(shadow, (170, 190, 215, 175), (0, 0, 115, 20))
    surface.blit(shadow, (x - 55, y - 8))

    tail_wave = (
        int(math.sin(tick * 0.12) * 5)
        if is_magic
        else int(math.sin(tick * 0.05) * 2)
    )
    tail_pts = [
        (x - 18, by - 25),
        (x - 42, by - 35 + tail_wave),
        (x - 55, by - 60 + tail_wave),
        (x - 46, by - 78 + tail_wave),
        (x - 34, by - 72 + tail_wave),
    ]
    pygame.draw.lines(surface, FUR_DARK, False, tail_pts, 6)
    pygame.draw.circle(surface, FUR_DARK, tail_pts[-1], 4)

    pygame.draw.line(surface, FUR_DARK, (x - 12, by - 22), (x - 16, y - 6), 8)
    pygame.draw.line(surface, FUR_DARK, (x + 12, by - 22), (x + 16, y - 6), 8)
    pygame.draw.ellipse(surface, RED, (x - 24, y - 12, 18, 12))
    pygame.draw.ellipse(surface, RED, (x + 8, y - 12, 18, 12))
    pygame.draw.rect(surface, WHITE, (x - 20, y - 13, 10, 4), border_radius=2)
    pygame.draw.rect(surface, WHITE, (x + 12, y - 13, 10, 4), border_radius=2)

    sweater_rect = pygame.Rect(x - 23, by - 66, 46, 46)
    pygame.draw.rect(surface, RED, sweater_rect, border_radius=12)
    pygame.draw.rect(surface, GREEN, (x - 22, by - 48, 44, 11))
    pygame.draw.circle(surface, GOLD, (x, by - 43), 3)
    pygame.draw.rect(surface, WHITE, (x - 24, by - 25, 48, 7), border_radius=4)
    pygame.draw.rect(surface, WHITE, (x - 18, by - 68, 36, 7), border_radius=4)

    head_y = by - 88
    pygame.draw.circle(surface, FUR_DARK, (x - 24, head_y), 11)
    pygame.draw.circle(surface, FUR_LIGHT, (x - 24, head_y), 6)
    pygame.draw.circle(surface, FUR_DARK, (x + 24, head_y), 11)
    pygame.draw.circle(surface, FUR_LIGHT, (x + 24, head_y), 6)

    pygame.draw.circle(surface, FUR_DARK, (x, head_y), 21)
    pygame.draw.circle(surface, FUR_LIGHT, (x - 7, head_y - 3), 9)
    pygame.draw.circle(surface, FUR_LIGHT, (x + 7, head_y - 3), 9)
    pygame.draw.ellipse(surface, FUR_LIGHT, (x - 16, head_y - 2, 32, 20))

    pygame.draw.circle(surface, (25, 20, 20), (x - 6, head_y - 4), 3)
    pygame.draw.circle(surface, WHITE, (x - 7, head_y - 5), 1)
    if is_hovered:
        pygame.draw.line(
            surface, (25, 20, 20), (x + 3, head_y - 4), (x + 9, head_y - 4), 2
        )
    else:
        pygame.draw.circle(surface, (25, 20, 20), (x + 6, head_y - 4), 3)
        pygame.draw.circle(surface, WHITE, (x + 5, head_y - 5), 1)

    pygame.draw.circle(surface, FUR_DARK, (x - 3, head_y + 4), 1)
    pygame.draw.circle(surface, FUR_DARK, (x + 3, head_y + 4), 1)
    pygame.draw.arc(
        surface,
        (90, 45, 25),
        (x - 10, head_y + 4, 20, 11),
        math.pi,
        2 * math.pi,
        2,
    )
    hat_pts = [
        (x - 19, head_y - 14),
        (x + 19, head_y - 14),
        (x + 6, head_y - 42),
        (x - 15, head_y - 34),
    ]
    pygame.draw.polygon(surface, RED, hat_pts)
    pygame.draw.rect(
        surface, WHITE, (x - 21, head_y - 18, 42, 8), border_radius=4
    )
    pygame.draw.circle(surface, WHITE, (x - 16, head_y - 34), 6)

    type_l = int(math.sin(tick * 0.45) * 2) if is_magic else 0
    type_r = int(math.cos(tick * 0.45) * 2) if is_magic else 0

    lap_x = x + 16
    lap_y = by - 36

    pygame.draw.line(
        surface, RED, (x - 18, by - 58), (lap_x - 6, lap_y + type_l), 9
    )
    pygame.draw.circle(surface, FUR_LIGHT, (lap_x - 6, lap_y + type_l), 5)

    pygame.draw.polygon(
        surface,
        LAPTOP_DARK,
        [
            (lap_x - 14, lap_y + 4),
            (lap_x + 28, lap_y + 4),
            (lap_x + 34, lap_y + 9),
            (lap_x - 10, lap_y + 9),
        ],
    )
    lid_pts = [
        (lap_x + 14, lap_y + 4),
        (lap_x + 28, lap_y + 4),
        (lap_x + 36, lap_y - 24),
        (lap_x + 21, lap_y - 24),
    ]
    pygame.draw.polygon(surface, LAPTOP_SILVER, lid_pts)
    pygame.draw.polygon(surface, (140, 155, 175), lid_pts, 1)

    pygame.draw.circle(surface, GOLD, (lap_x + 25, lap_y - 10), 3)

    pygame.draw.line(
        surface, RED, (x + 16, by - 58), (lap_x + 8, lap_y + type_r), 9
    )
    pygame.draw.circle(surface, FUR_LIGHT, (lap_x + 8, lap_y + type_r), 5)


def draw_speech_bubble(surface, text_surf, anchor_x, anchor_y, alpha=255):

    if alpha <= 0:
        return

    pad_x, pad_y = 14, 9
    bw = text_surf.get_width() + pad_x * 2
    bh = text_surf.get_height() + pad_y * 2

    bubble_surf = pygame.Surface((bw + 10, bh + 18), pygame.SRCALPHA)

    rect = pygame.Rect(5, 4, bw, bh)
    pygame.draw.rect(bubble_surf, (18, 28, 58, 235), rect, border_radius=10)
    pygame.draw.rect(bubble_surf, (255, 215, 0, 230), rect, 2, border_radius=10)

    tail_x = min(bw - 12, max(24, 48))
    tail_pts = [
        (tail_x - 6, 4 + bh - 1),
        (tail_x + 8, 4 + bh - 1),
        (tail_x - 2, 4 + bh + 11),
    ]
    pygame.draw.polygon(bubble_surf, (18, 28, 58, 235), tail_pts)
    pygame.draw.line(
        bubble_surf,
        (255, 215, 0, 230),
        (tail_x - 6, 4 + bh),
        (tail_x - 2, 4 + bh + 11),
        2,
    )
    pygame.draw.line(
        bubble_surf,
        (255, 215, 0, 230),
        (tail_x + 8, 4 + bh),
        (tail_x - 2, 4 + bh + 11),
        2,
    )

    bubble_surf.blit(text_surf, (5 + pad_x, 4 + pad_y))
    bubble_surf.set_alpha(alpha)

    draw_x = max(12, anchor_x - 45)
    draw_y = anchor_y - bh - 16
    surface.blit(bubble_surf, (draw_x, draw_y))
