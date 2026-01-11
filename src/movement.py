import pygame, random
from config import *
from state import *

def player_move(player: PlayerState):
    keys = pygame.key.get_pressed()
    if keys[pygame.K_SPACE] and player.on_ground:
        player.vel_y = JUMP_VEL
        player.on_ground = False

    player.vel_y += GRAVITY
    player.obj.y += player.vel_y

    if player.obj.bottom >= GROUND_Y:
        player.obj.bottom = GROUND_Y
        player.vel_y = 0
        player.on_ground = True

def pillow_move(pillow: PillowState, player: PlayerState):
    if random.random() > 0.67:
        if pillow.obj.x == pillow.dest:
            if pillow.dest <=  player.obj.x - 100:
                pillow.dest += 50
            elif pillow.dest >= player.obj.x + 350:
                pillow.dest -= 50
            else:
                if random.random() < 0.33:
                    pillow.direct = 'l' if pillow.direct == 'r' else 'r'
                if pillow.direct == 'r':
                    pillow.dest += 50
                else:
                    pillow.dest -= 50
        
        elif pillow.obj.x < pillow.dest:
            pillow.obj.x += MOVE_VEL
        else:
            pillow.obj.x -= MOVE_VEL

        if player.vel_y != 0:
            pillow.obj.y += player.vel_y
        elif pillow.obj.y < player.obj.y:
            pillow.obj.y += GRAVITY
        elif pillow.obj.y > player.obj.y:
            pillow.obj.y += JUMP_VEL
 
def enemy_move(enemy : EnemyState, player: PlayerState):
    enemy.obj.x += enemy.speed
    if (not enemy.passed) and enemy.obj.left <= player.obj.left and enemy.obj.right >= player.obj.left:
        if (enemy.lane == 'top' and not player.on_ground) or (enemy.lane == 'bottom' and player.on_ground):
            player.score = max(0, player.score - 5)
        else:
            player.score += 2
        enemy.passed = True

