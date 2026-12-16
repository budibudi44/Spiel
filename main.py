import pygame

pygame.init()



#Fenster
RESOLUTION = (1024, 768)
fenster = pygame.display.set_mode(RESOLUTION)



#Game Loop
while True:
    
    
    #event handler
    for event in  pygame.event.get():
        if event.type == pygame.QUIT:
            exit()



    fenster.fill("yellow")