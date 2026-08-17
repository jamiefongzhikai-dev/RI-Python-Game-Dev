import os
import sys
import pygame

pygame.init()
screen_width  = 600
screen_height = 400
title = "flappybidr"
screen = pygame.display.set_mode((screen_width,screen_height))
pygame.display.set_caption(title)
clock = pygame.time.Clock()
fps = 60
green = (0,255,0)
pink = (255,155,255)
yellow = (155,232,0)
running = True
player = pygame.Rect(50, 175, 50, 50)
player_speed = 5
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False

    player.y -= player_speed
    if event.type == 
    screen.fill(yellow)
    pygame.draw.rect(screen, pink, player)
    pygame.display.flip()
    clock.tick(fps)
pygame.quit()
sys.exit()