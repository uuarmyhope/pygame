import pygame
from pygame.locals import *
from sys import exit

pygame.init()
lagura = 600
altura = 400

janela = pygame.display.set_mode((lagura, altura))
pygame.display.set_caption("meu jogo em pygame")

while True:
    for evnt in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            exit()
    pygame.draw.rect(janela, (255,0,0), (200,300,40,20))
    pygame.
