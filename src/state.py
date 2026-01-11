import pygame
from dataclasses import dataclass

@dataclass
class PlayerState:
    obj: pygame.Rect
    imgs: list
    vel_y: float = 0
    score: int = 0
    on_ground: bool = True

@dataclass
class PillowState:
    obj: pygame.Rect
    imgs: list
    dest: int = 0
    direct: str = 's'

@dataclass
class EnemyState:
    obj: pygame.Rect
    imgs: list
    speed: float = 0.0
    lane: str = ''
    passed: bool = False
