import pygame
import sys

pygame.init()
Run = True

WIDTH = 800
HEIGHT = 600

clock = pygame.time.Clock()
screen = pygame.display.set_mode((WIDTH,HEIGHT)) #make pygame window
screen_rect = screen.get_rect()

paddle1 = pygame.Rect(0,60,10,60) #define paddles and ball
paddle2 = pygame.Rect(790,60,10,60)
ball = pygame.Rect((WIDTH / 2),(HEIGHT / 2),7,7)

ball_y = 3
ball_x = 4

while Run: #game loop
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    keys = pygame.key.get_pressed() #get all keys pressed
    
    screen.fill((0,0,0))
    pygame.draw.rect(screen,(255,255,255),paddle1)
    pygame.draw.rect(screen,(255,255,255),paddle2)
    pygame.draw.rect(screen,(255,255,255),ball)

    if keys[pygame.K_s]: #move player paddle
        paddle1.y += 5
        paddle1.clamp_ip(screen_rect)
    if keys[pygame.K_w]:
        paddle1.y -= 5
        paddle1.clamp_ip(screen_rect)
    
    paddle2.y = ball.y - 30 #paddle2 Bot
    paddle2.clamp_ip(screen_rect)

    ball.y += ball_y #move ball
    ball.x += ball_x

    if ball.top >= HEIGHT or ball.bottom <= 0: #bounce ball of top and bottom of screen
        ball_y = -ball_y
    
    if ball.colliderect(paddle1) or ball.colliderect(paddle2): #bounce ball off paddle
        ball_x = -ball_x
    
    if ball.right >= WIDTH or ball.left <= 0: #reset ball to center if it misses the paddle
        ball.x = WIDTH / 2
        ball.y = HEIGHT / 2

    pygame.display.flip() #update screen
    clock.tick(60) #FPS
