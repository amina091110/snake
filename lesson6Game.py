import pygame
from pygame.examples.moveit import HEIGHT

pygame.init()

With = 800
Height = 600

screen = pygame.display.set_mode((With, Height))
pygame.display.set_caption('Моя первая игра')

square = pygame.Surface((50, 170))
# square.fill = ('Blue')
# myfont = pygame.font.Font(40)
# text_surface = myfont.render('Amina', True, 'red')


running = True
while running:

    screen.blit(square, (10, 0))
    # screen.blit(text_surface, (300, 100))
    pygame.draw.circle(screen, 'red', (250, 150,), 50)

    pygame.display.update()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            pygame.quit()
    # screen.fill("Blue")
    # pygame.display.update()

pygame.quit()
