import pygame
import random

pygame.init()

SPRITE_COLOUR_CHANGE_EVENT = pygame.USEREVENT + 1
BACKGROUND_COLOUR_CHANGE_EVENT = pygame.USEREVENT + 2

# Background
BLACK = pygame.Color("black")
WHITE = pygame.Color("white")
GREY = pygame.Color("grey")

# Sprite
BLUE = pygame.Color("blue")
RED = pygame.Color("red")
GREEN = pygame.Color("green")
YELLOW = pygame.Color("yellow")

# Class for the sprite
class Sprite(pygame.sprite.Sprite):

    def __init__(self, color, height, width):
        super().__init__()
        self.image = pygame.Surface([width, height])
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.velocity = [random.randint(-1, 1), random.randint(-1, 1)]
    
    def update(self):
        self.rect.move_ip(self.velocity)
        boundary_hit = False

        if self.rect.left <= 0 or self.rect.right >= 500:
            self.velocity[0] = -self.velocity[0]
            boundary_hit = True

        if self.rect.top <= 0 or self.rect.bottom >= 500:
            self.velocity[1] = -self.velocity[1]
            boundary_hit = True
        
        if boundary_hit:
            pygame.event.post(pygame.event.Event(SPRITE_COLOUR_CHANGE_EVENT))
            pygame.event.post(pygame.event.Event(BACKGROUND_COLOUR_CHANGE_EVENT))
        
    def change_colour(self):
        self.image.fill(random.choice([BLUE, RED, GREEN, YELLOW]))
    
def change_background_colour():
    global bg_colour
    bg_colour = random.choice([BLACK, WHITE, GREY])


# Sprite Group
all_sprites_list = pygame.sprite.Group()
sp1 = Sprite(YELLOW, 20, 30)
sp1.rect.x = random.randint(0, 480)
sp1.rect.y = random.randint(0, 370)
all_sprites_list.add(sp1)

# Game Window
screen = pygame.display.set_mode((500, 400))
pygame.display.set_caption("Boundary Sprite")
bg_colour = BLACK
screen.fill(bg_colour)

# Game Control Variables
exit = False
clock = pygame.time.Clock()

# Main Game
while not exit:
    for event in pygame.event.get():
        
        if event.type == pygame.QUIT:
            exit = True
        elif event.type == SPRITE_COLOUR_CHANGE_EVENT:
            sp1.change_colour()
        elif event.type == BACKGROUND_COLOUR_CHANGE_EVENT:
            change_background_colour()
    
    # Update Sprites
    all_sprites_list.update()
    screen.fill(bg_colour)
    all_sprites_list.draw(screen)

    # Refresh Game Screen
    pygame.display.flip()

    clock.tick (240)

pygame.quit()