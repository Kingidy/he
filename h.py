import pygame

pygame.init()
screen = pygame.display.set_mode((640, 480))
done = False

while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
            white = (0,0,0)
    pygame.draw.rect(screen, (0, 125, 255), pygame.Rect(30, 30, 60, 90))


    pygame.display.flip()