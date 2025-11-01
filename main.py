import pygame
from constants import *
def main():
    print("Starting Asteroids!")
    print("Screen width:",SCREEN_WIDTH)
    print("Screen height:",SCREEN_HEIGHT)
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    screen_on = True

    while screen_on == True:
        for event in pygame.event.get(): # makes close window work
            if event.type == pygame.QUIT:
                return
        pygame.Surface.fill(screen,[0,0,0])
        pygame.display.flip()
if __name__ == "__main__":
    main()
