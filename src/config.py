import os, pygame

WIDTH, HEIGHT = 800, 300
GROUND_Y = 200
SPACE_WIDTH = 60
GRAVITY = 1
JUMP_VEL = -15
MOVE_VEL = 1
CLOCK_SCALE = 10
CONTOUR_FILL = (74, 120, 201)
DARK_FILL =  (11, 11, 69)
LIGHT_FILL = (248, 246, 241)

PLAYER_DIR = 'img/player'
PILLOW_DIR = 'img/pillow'
EYE_DIR = 'img/eye'
HAND_DIR = 'img/hand'
MOUTH_DIR = 'img/mouth'
LEG_DIR = 'img/leg'

def configure_images(img_dir, scale_factor=2):
    imgs = sorted(os.listdir(img_dir))
    w, h = None, None
    processed_imgs = []
    for img in imgs: 
        img_raw = pygame.image.load(os.path.join(img_dir, img)).convert_alpha()
        if not w or not h:
            w = img_raw.get_width() * scale_factor
            h = img_raw.get_height() * scale_factor
        else:
            assert w == img_raw.get_width() * scale_factor
            assert h == img_raw.get_height() * scale_factor

        processed_imgs.append(pygame.transform.scale(img_raw, (w, h)))
    
    return (w, h), processed_imgs
