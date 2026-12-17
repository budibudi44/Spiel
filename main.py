from turtle import Screen
import pygame # type: ignore
pygame.init()

# Fenster
RESOLUTION = (1024, 768)
screen = pygame.display.set_mode(RESOLUTION)

# Game Loop
while True:
    
    # Event handler
    for event in  pygame.event.get():
        if event.type == pygame.QUIT:
            exit()

    # Rendern
    screen.fill((80, 255, 255))
    pygame.display.flip()
