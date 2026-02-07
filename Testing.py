import pygame
import moviepy as mp

pygame.init()

window = pygame.display.set_mode((1500,800))
pygame.display.set_caption("JJ")

bg = pygame.image.load("BG.jpg")
bg2 = pygame.transform.scale(bg,(1500,800))
position = 0


def background():
    global position


    window.fill((0,0,0))

    window.blit(bg2,(position,0))
    window.blit(bg2, (bg2.get_width() + position, 0))


    position -= 5

    if abs(position) > bg2.get_width():
        position = 0



#main loop

run = True
while run:
    pygame.time.delay(60)
    background()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    pygame.display.update()
pygame.quit()
