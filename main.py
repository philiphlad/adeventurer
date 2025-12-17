import pygame

pygame.init()

# window variables
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600

screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("ADVENTURER")

# assets
player_img = pygame.image.load('assets/player/player.png').convert_alpha()

facing_up = pygame.image.load('assets/player/directions/facing_up.png')

facing_left = pygame.image.load('assets/player/directions/facing_left.png')

facing_right = pygame.image.load('assets/player/directions/facing_right.png')

grass1_tile = pygame.image.load('assets/floor/grass.jpeg').convert()
grass1_tile = pygame.transform.scale(grass1_tile, (64, 64))

# clock
clock = pygame.time.Clock()
FPS = 60

TILE_SIZE = 64
PLAYER_WIDTH = 50
PLAYER_HEIGHT = 90


SAFE_ZONE_X = 200
SAFE_ZONE_Y = 150

class Player:
    def __init__(self):
        self.x = 0
        self.y = 0
        facing_up = False
        self.width = PLAYER_WIDTH
        self.height = PLAYER_HEIGHT
        self.speed = 4
        self.image = pygame.transform.scale(player_img, (self.width, self.height))

    def draw(self, surface, cam_offset_x, cam_offset_y):
        # draw player with camera
        surface.blit(self.image, (self.x - cam_offset_x, self.y - cam_offset_y))

player = Player()

# camera position
cam_x = 0
cam_y = 0

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    # reset movement
    dx, dy = 0, 0

    # horizontal movement
    if keys[pygame.K_d]:
        dx += player.speed
    if keys[pygame.K_a]:
        dx -= player.speed

    # vertical movement
    if keys[pygame.K_w]:
        dy -= player.speed
    if keys[pygame.K_s]:
        dy += player.speed

    # apply movement
    player.x += dx
    player.y += dy

    # change player image based on vertical movement
    if dy < 0:
        player.image = pygame.transform.scale(facing_up, (player.width, player.height))
    elif dy > 0:
        player.image = pygame.transform.scale(player_img, (player.width, player.height))

    if dx < 0:
        player.image = pygame.transform.scale(facing_left, (player.width, player.height))
    elif dx > 0:
        player.image = pygame.transform.scale(facing_right, (player.width, player.height))

    # camera
    if player.x - cam_x > WINDOW_WIDTH - SAFE_ZONE_X:
        cam_x = player.x - (WINDOW_WIDTH - SAFE_ZONE_X)
    elif player.x - cam_x < SAFE_ZONE_X:
        cam_x = player.x - SAFE_ZONE_X

    if player.y - cam_y > WINDOW_HEIGHT - SAFE_ZONE_Y:
        cam_y = player.y - (WINDOW_HEIGHT - SAFE_ZONE_Y)
    elif player.y - cam_y < SAFE_ZONE_Y:
        cam_y = player.y - SAFE_ZONE_Y

    # draw grass tiles
    for y in range(-TILE_SIZE, WINDOW_HEIGHT + TILE_SIZE, TILE_SIZE):
        for x in range(-TILE_SIZE, WINDOW_WIDTH + TILE_SIZE, TILE_SIZE):
            screen_x = x - cam_x % TILE_SIZE
            screen_y = y - cam_y % TILE_SIZE
            screen.blit(grass1_tile, (screen_x, screen_y))
            #tile border
            pygame.draw.rect(screen, (155, 155, 155), (screen_x, screen_y, TILE_SIZE, TILE_SIZE), 1)

    # draw player
    player.draw(screen, cam_x, cam_y)



    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
