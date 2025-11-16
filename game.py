
import pygame
import math
import random

pygame.init()

screen=pygame.display.set_mode((800,600))
caption=pygame.display.set_caption("air game")



# for player....... 
player_image=pygame.image.load(r"D:\Btech\python project\pygamezip\3d-rocket.png")
player_x=370
player_y=480
player_x_change=0

def player():
    screen.blit(player_image,(player_x,player_y))





#for enemy......

enemy_image=pygame.image.load(r"D:\Btech\python project\pygamezip\enemy.png")
enemy_x=random.randint(0,736)
enemy_y=random.randint(50,150)
enemy_x_change=0.2
enemy_y_change=30

def enemy():
     screen.blit(enemy_image,(enemy_x,enemy_y))




#for bullte.....

bullet_image=pygame.image.load(r"D:\Btech\python project\pygamezip\bulletS.png")
bullet_x=0
bullet_y=480
bullent_y_change=-0.8
bullet_state="ready"   # ready means it is just initialize just ready to use 


def fire_bullet(x,y):
     global bullet_state
     bullet_state="fire"
     screen.blit(bullet_image, (x + 16, y + 10))





def is_colloision(enemy_x,enemy_y,bullet_X,bullet_y):
     distance=math.sqrt((enemy_x-bullet_X)**2+(enemy_y-bullet_y)**2)

     if distance<=27:
          return True
     else:
          return False











runnimg=True

while runnimg:
    screen.fill((0,0,0))
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            runnimg=False
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_LEFT:
                player_x_change=-0.3
            elif event.key==pygame.K_RIGHT:
                player_x_change+=0.3
            elif event.key==pygame.K_SPACE:
                if bullet_state=="ready":
                    bullet_x=player_x
                    fire_bullet(bullet_x,bullet_y) 

        if event.type==pygame.KEYUP:
            if event.key==pygame.K_LEFT or event.key==pygame.K_RIGHT:
                player_x_change=0



    player_x+=player_x_change
    if player_x<=0:
        player_x=0
    elif player_x>=736:
        player_x=736



    enemy_x+=enemy_x_change
    if enemy_x<=0:
        enemy_x_change=0.2
        enemy_y+=enemy_y_change
    elif enemy_x>=736:
        enemy_x_change=-0.2
        enemy_y+=enemy_y_change


    if bullet_state=="fire":
        fire_bullet(bullet_x,bullet_y)
        bullet_y+=bullent_y_change


    if bullet_y<=0:
        bullet_y=480
        bullet_state="ready"






    colloision= is_colloision(enemy_x,enemy_y,bullet_x,bullet_y)
    if colloision:
        bullet_y=460
        bullet_state="ready"

        enemy_x = random.randint(0, 736)
        enemy_y = random.randint(50, 150)
        print("shot")





    player()
    enemy()


    pygame.display.update()
pygame.quit()






















