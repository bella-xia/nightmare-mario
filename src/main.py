import pygame, sys, os, random
from config import *
from state import *
from movement import *

def spawn_eye(enemy):
    enemy.passed = False
    enemy.obj.x = WIDTH + random.randint(40, 200)
    enemy.speed = random.randint(3, 10)
    enemy.speed *= -1

    if random.random() < 0.5:
        enemy.lane = 'top'
        enemy.obj.y = random.randint(20, 50)
    else:
        enemy.lane = 'bottom'
        enemy.obj.y = random.randint(125, 175)

def spawn_hand(enemy, mean=100, mean_gap=10):
    enemy.passed = False
    enemy.obj.x = WIDTH
    enemy.obj.y = 200
    enemy.speed = -5
    enemy.lane = 'bottom'

    return mean_gap + int(random.expovariate(1 / mean))

def spawn_mouth(enemy, mean=75, duration=2):
    if random.random() < 0.5:
        enemy.lane = 'top'
        enemy.obj.y = random.randint(10, 35)
    else:
        enemy.lane = 'bottom'
        enemy.obj.y = random.randint(150, 175)
    
    return (len(enemy.imgs) + duration) * CLOCK_SCALE + int(random.expovariate(1 / mean))

def spawn_leg(enemy):
    enemy.passed = False
    enemy.obj.x = 0 - random.randint(40, 200)
    enemy.speed = random.randint(1, 5)

    enemy.lane = 'bottom'

if __name__ == '__main__':

    pygame.init()

    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    font = pygame.font.SysFont(None, 28) 
    clock = pygame.time.Clock()
    cnt = 0

    dim, player_imgs = configure_images(PLAYER_DIR, scale_factor=3)
    player = PlayerState(
        obj=pygame.Rect(150, GROUND_Y-dim[1], dim[0], dim[1]),
        imgs=player_imgs
    )

    dim, pillow_imgs = configure_images(PILLOW_DIR)
    pillow = PillowState(
        obj=pygame.Rect(player.obj.x-50, player.obj.y, dim[0], dim[1]),
        imgs=pillow_imgs,
        dest=player.obj.x+30,
        direct='r'
    )

    dim, eye_imgs = configure_images(EYE_DIR)
    eye = EnemyState(
        obj=pygame.Rect(0, 0, dim[0], dim[1]),
        imgs=eye_imgs
    )
    spawn_eye(eye)

    dim, hand_imgs = configure_images(HAND_DIR)
    hands = [EnemyState(
                obj=pygame.Rect(0, 0, dim[0], dim[1]),
                imgs=hand_imgs)]
    next_dist = spawn_hand(hands[0])
    curr_dist = -1

    dim, mouth_imgs = configure_images(MOUTH_DIR)
    mouth = EnemyState(
            obj=pygame.Rect(player.obj.x+10, 0, dim[0], dim[1]),
            imgs=mouth_imgs)
    next_ts = spawn_mouth(mouth)
    curr_ts = -1

    dim, leg_imgs = configure_images(LEG_DIR, scale_factor=3)
    leg = EnemyState(
        obj=pygame.Rect(0, player.obj.y+15, dim[0], dim[1]),
        imgs=leg_imgs
    )
    spawn_leg(leg)
    
    cnt_bound = len(player_imgs)
    if cnt_bound % len(pillow_imgs) != 0:
        cnt_bound *= len(pillow_imgs)
    if cnt_bound % len(eye_imgs) != 0:
        cnt_bound *= len(eye_imgs)
    if cnt_bound % len(hand_imgs) != 0:
        cnt_bound *= len(hand_imgs)
    if cnt_bound % len(mouth_imgs) != 0:
        cnt_bound *= len(mouth_imgs)
    cnt_bound -= 1

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
        curr_dist += 1 
        curr_ts += 1
        player_move(player)
        pillow_move(pillow, player)
        enemy_move(eye, player)
        if eye.obj.x < 0:
            spawn_eye(eye)

        for hand in hands:
            enemy_move(hand, player)
        while len(hands) > 0 and hands[0].obj.x <= 0:
            hands.pop(0)

        if curr_dist >= next_dist:
            hands.append(EnemyState(
                        obj=pygame.Rect(0, 0, dim[0], dim[1]),
                        imgs=hand_imgs))
            next_dist = spawn_hand(hands[-1])
            curr_dist = -1
        enemy_move(mouth, player)
        enemy_move(leg, player)

        if leg.obj.x >= WIDTH:
            spawn_leg(leg)
        
        ratio = min(1.0, player.score / 420.0)
        c1 = int(DARK_FILL[0] + (LIGHT_FILL[0] - DARK_FILL[0]) *ratio)
        c2 = int(DARK_FILL[1] + (LIGHT_FILL[1] - DARK_FILL[1]) * ratio)
        c3 = int(DARK_FILL[2] + (LIGHT_FILL[2] - DARK_FILL[2]) * ratio)
        screen.fill((c1, c2, c3))
        y = HEIGHT-5
        while y > 0:
            pygame.draw.line(screen, CONTOUR_FILL, (0, y), (WIDTH, y), 2)
            y -= SPACE_WIDTH
       
        screen.blit(
            player.imgs[(cnt // CLOCK_SCALE) % len(player.imgs)], 
            player.obj.topleft)
        screen.blit(
            pillow.imgs[(cnt // CLOCK_SCALE) % len(pillow.imgs)], 
            pillow.obj.topleft)

        screen.blit(
            eye.imgs[(cnt // CLOCK_SCALE) % len(eye.imgs)],
            eye.obj.topleft)
        screen.blit(
            leg.imgs[(cnt // CLOCK_SCALE) % len(leg.imgs)],
            leg.obj.topleft)
        
        for hand in hands:
            screen.blit(
                hand.imgs[(cnt // CLOCK_SCALE) % len(hand.imgs)],
                hand.obj.topleft)
       
        if curr_ts < len(mouth.imgs) * CLOCK_SCALE:
            screen.blit(mouth.imgs[curr_ts // CLOCK_SCALE], mouth.obj.topleft)
            if curr_ts == (len(mouth_imgs) - 1) * CLOCK_SCALE:
                mouth.passed = False
        elif curr_ts < (len(mouth.imgs) + 1) * CLOCK_SCALE:
            screen.blit(mouth.imgs[-1], mouth.obj.topleft)
        elif curr_ts >= next_ts:
            next_ts = spawn_mouth(mouth)
            curr_ts = -1
        
        clock_surf = font.render(f"{(player.score // 60):02d}:{(player.score % 60):02d}", True, CONTOUR_FILL)
        screen.blit(clock_surf, (400, 10))

        pygame.display.flip()
        clock.tick(60)
        cnt += 1
        cnt %= CLOCK_SCALE * cnt_bound
