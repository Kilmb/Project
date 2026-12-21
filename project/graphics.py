import math
import pygame

BG_COLOR = (10, 15, 35)


def draw_rotating_star(surface, center, outer_r, inner_r, color, angle_rot):
    points = []
    scale_x = math.cos(angle_rot)
    for i in range(10):
        a = math.radians(i * 36 - 90)
        r = outer_r if i % 2 == 0 else inner_r
        effective_scale = (
            scale_x
            if abs(scale_x) > 0.25
            else (0.25 if scale_x >= 0 else -0.25)
        )
        x = center[0] + r * math.cos(a) * effective_scale
        y = center[1] + r * math.sin(a)
        points.append((x, y))
    pygame.draw.polygon(surface, color, points)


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


def draw_ded_moroz(surface, x, y, tick, is_magic):
    RED = (195, 25, 40)
    DARK_RED = (150, 15, 30)
    WHITE = (248, 250, 255)
    FACE = (255, 215, 185)
    GOLD = (255, 215, 0)
    STAFF_COL = (180, 220, 255)

    bob = int(math.sin(tick * 0.08) * 2) if is_magic else 0
    by = y + bob

    shadow = pygame.Surface((110, 20), pygame.SRCALPHA)
    pygame.draw.ellipse(shadow, (170, 190, 215, 170), (0, 0, 110, 20))
    surface.blit(shadow, (x - 55, y - 8))

    pygame.draw.ellipse(surface, (180, 30, 45), (x - 58, by - 65, 48, 58))
    pygame.draw.rect(
        surface, GOLD, (x - 42, by - 66, 16, 6), border_radius=2
    )
    pygame.draw.polygon(
        surface,
        (180, 30, 45),
        [(x - 42, by - 66), (x - 26, by - 66), (x - 30, by - 78), (x - 38, by - 78)],
    )

    pygame.draw.ellipse(surface, (60, 60, 70), (x - 22, y - 14, 20, 14))
    pygame.draw.ellipse(surface, (60, 60, 70), (x + 2, y - 14, 20, 14))

    coat_pts = [
        (x - 22, by - 105),
        (x + 22, by - 105),
        (x + 38, by - 12),
        (x - 38, by - 12),
    ]
    pygame.draw.polygon(surface, RED, coat_pts)

    pygame.draw.rect(
        surface, WHITE, (x - 40, by - 20, 80, 12), border_radius=5
    )
    pygame.draw.rect(
        surface, WHITE, (x - 6, by - 105, 12, 92), border_radius=4
    )

    pygame.draw.rect(surface, DARK_RED, (x - 27, by - 65, 54, 10))
    pygame.draw.rect(surface, GOLD, (x - 8, by - 66, 16, 12), 2)

    pygame.draw.line(surface, RED, (x - 20, by - 95), (x - 34, by - 65), 13)
    pygame.draw.circle(surface, WHITE, (x - 34, by - 65), 8)

    lift = int(math.sin(tick * 0.15) * 8) - 18 if is_magic else 0
    hand_x = x + 32
    hand_y = by - 72 + lift
    pygame.draw.line(surface, RED, (x + 20, by - 95), (hand_x, hand_y), 13)
    pygame.draw.circle(surface, WHITE, (hand_x, hand_y), 8)

    staff_top_y = hand_y - 68
    staff_bot_y = y if not is_magic else y - 12
    pygame.draw.line(
        surface, STAFF_COL, (hand_x + 3, staff_bot_y), (hand_x + 3, staff_top_y), 5
    )
    star_col = GOLD if not is_magic else (255, 255, 180)
    draw_rotating_star(
        surface,
        (hand_x + 3, staff_top_y - 4),
        12 if is_magic else 9,
        5,
        star_col,
        tick * 0.05,
    )

    head_y = by - 122
    pygame.draw.circle(surface, FACE, (x, head_y), 16)
    pygame.draw.circle(surface, (240, 120, 120), (x - 7, head_y + 2), 3)
    pygame.draw.circle(surface, (240, 120, 120), (x + 7, head_y + 2), 3)
    pygame.draw.circle(surface, (30, 30, 40), (x - 5, head_y - 3), 2)
    pygame.draw.circle(surface, (30, 30, 40), (x + 5, head_y - 3), 2)
    pygame.draw.circle(surface, (220, 50, 60), (x, head_y + 1), 3)

    beard_pts = [
        (x - 16, head_y + 2),
        (x + 16, head_y + 2),
        (x + 12, head_y + 34),
        (x, head_y + 42),
        (x - 12, head_y + 34),
    ]
    pygame.draw.polygon(surface, WHITE, beard_pts)
    pygame.draw.ellipse(surface, WHITE, (x - 12, head_y + 3, 12, 6))
    pygame.draw.ellipse(surface, WHITE, (x, head_y + 3, 12, 6))

    hat_pts = [
        (x - 17, head_y - 8),
        (x + 17, head_y - 8),
        (x + 4, head_y - 34),
        (x - 14, head_y - 26),
    ]
    pygame.draw.polygon(surface, RED, hat_pts)
    pygame.draw.rect(
        surface, WHITE, (x - 19, head_y - 13, 38, 9), border_radius=4
    )
    pygame.draw.circle(surface, WHITE, (x - 15, head_y - 25), 6)