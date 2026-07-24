import pygame
import random
from sys import exit
        
def display_score():
    current_time=int(pygame.time.get_ticks()/1000)-start_time
    score_surf=test_font.render(f'Score : {current_time}',False,"Black")
    score_rect=score_surf.get_rect(center=(250,90))
    screen.blit(score_surf,score_rect)
    return current_time

def  obstacle_movement(obstacle_list):
    if obstacle_list:
        for obstacle_rect in obstacle_list:
            obstacle_rect.left -=5
            if obstacle_rect.bottom == 305:
                screen.blit(snail_surf,obstacle_rect)
            else:
                screen.blit(fly_surf,obstacle_rect)
        obstacle_list=[obstacle for obstacle in obstacle_list if obstacle.x > -100]
        return obstacle_list
    else:
        return []
        
def collisions(player,obstacles):
    if obstacles:
        for obstacle_rect in obstacles:
            if player.colliderect(obstacle_rect):
                return False
    return True

def player_animation():
    global player_surf,player_index
    
    if player_rect.bottom<305:
        player_surf=player_jump
    else:
        player_index +=0.1
        if player_index>=len(player_walk):
            player_index=0
        player_surf=player_walk[int(player_index)]
        
pygame.init()
pygame.mixer.music.load("PICTURES\AUDIO\MUSIC.mp3")
pygame.mixer.music.set_volume(0.4)
pygame.mixer.music.play(-1) 
 

jump_sound = pygame.mixer.Sound("PICTURES\AUDIO\JUMP_SOUND_EFFECT.mp3")
game_over_sound=pygame.mixer.Sound("PICTURES\AUDIO\game_over_sound.mp3")

screen = pygame.display.set_mode((500,400))
pygame.display.set_caption("Running")
clock=pygame.time.Clock()
test_font=pygame.font.Font(None , 30)
game_active=True
player_gravity=0
start_time=0
score=display_score()

high_score=0
high_score_surf=test_font.render(f'Highscore : {high_score}',False,(60,60,70))
high_score_rect=high_score_surf.get_rect(center=(250,280))

sky_surface=pygame.image.load('PICTURES\OBSTACLES\SKY.PNG').convert()
ground_surface=pygame.image.load('PICTURES\OBSTACLES\GROUND.PNG').convert()

text_surface=test_font.render("My Game",False,'Black')
text_rect=text_surface.get_rect(center=(250,50))

restart_surf=test_font.render("Press Space To Restart",False,(60,60,70))
restart_rect=restart_surf.get_rect(center=(250,300))

snail_1=pygame.image.load('PICTURES\OBSTACLES\snail1.png').convert_alpha()
snail_2=pygame.image.load('PICTURES\OBSTACLES\snail2.png').convert_alpha()
snail_frames=[snail_1,snail_2]
snail_frame_index=0
snail_surf=snail_frames[snail_frame_index]
snail_rect=snail_surf.get_rect(topleft=(420,250))

fly_1=pygame.image.load('PICTURES\OBSTACLES\Fly1.png')
fly_2=pygame.image.load('PICTURES\OBSTACLES\Fly2.png')
fly_frames=[fly_1,fly_2]
fly_frame_index=0
fly_surf=fly_frames[fly_frame_index]
fly_rect=fly_surf.get_rect(center=(420,220))

obstacle_rect_list=[]

player_1=pygame.image.load('PICTURES\PLAYER\player1.png').convert_alpha()
player_2=pygame.image.load('PICTURES\PLAYER\player2.png').convert_alpha()
player_walk=[player_1,player_2]
player_index=0
player_jump=pygame.image.load('PICTURES\PLAYER\player_jump.png').convert_alpha()

player_surf=player_walk[player_index]
player_rect=player_surf.get_rect(midbottom=(50,320))
player_gravity=0

player_lean_surf=pygame.image.load('PICTURES\PLAYER\player_lean.png').convert_alpha()
player_lean_surf_rect=player_lean_surf.get_rect(midbottom=(50,305))

player_stand=pygame.image.load('PICTURES\PLAYER\player_single.png').convert_alpha()
players_rect=player_stand.get_rect(center=(250,170))

game_name=test_font.render("Python Runner",False,(60,60,70))
game_rect=game_name.get_rect(center=(250,75))

scores=test_font.render(f'Score : {score}',False,(60,60,70))
scores_rect=scores.get_rect(center=(250,260))

player_is_leaning =False 
obstacle_timer=pygame.USEREVENT + 1
pygame.time.set_timer(obstacle_timer,1500)

snail_animation_timer=pygame.USEREVENT+2
pygame.time.set_timer(snail_animation_timer,500)

fly_animation_timer=pygame.USEREVENT+3
pygame.time.set_timer(fly_animation_timer,200)


while True:
    for event in pygame.event.get():      
        if event.type == pygame.QUIT:    
            pygame.quit()
            exit()
        if game_active:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and player_rect.bottom >= 310:
                    player_gravity = -20
                    jump_sound.play()
                    
                elif event.key == pygame.K_DOWN and player_rect.bottom >= 310:
                    player_is_leaning = True
                
                elif event.key==pygame.K_SPACE and player_rect.bottom >= 310:
                    game_active=True 
                            
            if event.type == pygame.KEYUP:
                if event.key == pygame.K_DOWN:
                    player_is_leaning = False
            
            if event.type==pygame.KEYDOWN and event.key==pygame.K_SPACE:
                game_active=True
                player_rect.left=100
                snail_rect.right=400
                start_time=int(pygame.time.get_ticks()/1000)
                pygame.mixer.music.play(-1) 
                
        else :
            pygame.mixer.music.stop()
            game_over_sound.play(0)
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    game_active = True
                    obstacle_rect_list.clear()
                    player_rect.midbottom = (50, 310)
                    player_gravity = 0
                    player_is_leaning = False
                    start_time = int(pygame.time.get_ticks() / 1000)  
                    pygame.mixer.music.play(-1)   
        if game_active:
            if event.type==obstacle_timer:
                num=random.randint(0,2)
                if num==0:
                    obstacle_rect_list.append(snail_surf.get_rect(bottomright=(random.randint(900,1100),305)))
                else:
                    obstacle_rect_list.append(fly_surf.get_rect(bottomright=(random.randint(900,1100),220)))
            if event.type==snail_animation_timer:
                if snail_frame_index==0:
                    snail_frame_index=1
                else:
                    snail_frame_index=0
                snail_surf=snail_frames[snail_frame_index]
            if event.type==fly_animation_timer:
                
                if fly_frame_index==0:
                    fly_frame_index=1
                else:
                    fly_frame_index=0
                fly_surf=fly_frames[fly_frame_index]
    
    if game_active:          
        screen.blit(sky_surface,(0,0))
        screen.blit(ground_surface,(0,305))
        screen.blit(text_surface,text_rect)
        player_gravity+=1
        player_rect.y +=player_gravity
        
        if player_rect.bottom>=320 : 
            player_rect.bottom=320
        player_animation()
        if player_is_leaning:
            player_lean_surf_rect = player_lean_surf.get_rect(midbottom=player_rect.midbottom)
            screen.blit(player_lean_surf,player_lean_surf_rect)
        else:
            screen.blit(player_surf,player_rect)
        score = display_score()
        obstacle_rect_list = obstacle_movement(obstacle_rect_list)
        
        if player_is_leaning:
            game_active = collisions(player_lean_surf_rect, obstacle_rect_list)
        else:
            game_active = collisions(player_rect, obstacle_rect_list)
    else:
        screen.fill((227,216,189))
        screen.blit(restart_surf,restart_rect)
        player_is_leaning = False
        screen.blit(player_stand,players_rect)
        obstacle_rect_list.clear()
        player_rect.midbottom=(50,310) 
        player_gravity=0
        screen.blit(game_name,game_rect)
        scores=test_font.render(f'Score : {score}',False,(60,60,70))
        if (high_score<score):
            high_score=score
            high_score_surf=test_font.render(f'Highscore : {high_score}',False,(60,60,70))
            screen.blit(high_score_surf,high_score_rect)
        else:
            high_score_surf=test_font.render(f'Highscore : {high_score}',False,(60,60,70))
            screen.blit(high_score_surf,high_score_rect)
        screen.blit(scores,scores_rect)
    pygame.display.update()
    clock.tick(70)