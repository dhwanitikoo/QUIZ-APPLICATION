import pygame
from sys import exit
import random 

pygame.init()
DARK_GREEN=(43,51,24)
cell_size=30
number_of_cells=20

class Food:
    def __init__(self):
        self.position=self.generate_random_pos()
    
    def draw(self):
        food_rect=pygame.Rect(self.position.x*cell_size , self.position.y*cell_size , cell_size , cell_size)
        screen.blit(food_surface,food_rect)
       
    def generate_random_pos(self):
        x=random.randint(0,number_of_cells-1)
        y=random.randint(0,number_of_cells-1)
        postion=Vector2(x,y)
        return position
    
screen = pygame.display.set_mode((cell_size*number_of_cells,cell_size*number_of_cells))
pygame.display.set_caption("THE SNAKE GAME")
clock=pygame.time.Clock()


while True:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
            exit()
        #if event.type==pygame.KEYDOWN:
            #if event.key==pygame.K_UP:

            #elif event.key == pygame.K_DOWN:
                
            #elif event.key==pygame.K_RIGHT:
            
            #elif event.key==pygame.K_LEFT:
                
    screen.fill((173,204,96))
    pygame.display.update()
    clock.tick(60)
