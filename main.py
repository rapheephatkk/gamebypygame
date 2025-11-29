import pygame
import sys

pygame.init()
pygame.display.set_caption("Rapheephat Game")
WHITE , BLACK= (255,255,255) ,  (0,0,0)
SCREEN_W , SCREEN_H = 600 , 400
screen = pygame.display.set_mode((SCREEN_W , SCREEN_H))

bar = pygame.image.load("image/bar.png")
bar = pygame.transform.scale(bar , (160,40))
bar_rect = bar.get_rect()
bar_rect.centerx = SCREEN_W // 2
bar_rect.bottom = SCREEN_H - 20

ball = pygame.image.load("image/ball.png")
ball = pygame.transform.scale(ball , (40,40))
ball_rect = ball.get_rect()
ball_rect.center = (SCREEN_W // 2 , 50)
ball_speed_x = 3
ball_speed_y = 3
bar_speed = 8
FPS = 60
clock = pygame.time.Clock()
score = 0
game_over = False
font = pygame.font.SysFont(None , 45)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    keys = pygame.key.get_pressed()
    if game_over:
        if keys[pygame.K_SPACE]:
            ball_rect.center = (SCREEN_W // 2 , 50)
            ball_speed_y = 4
            score = 0
            game_over = False

    if not game_over:
        if keys[pygame.K_LEFT] and bar_rect.left > 0:
            bar_rect.x -= bar_speed
        if keys[pygame.K_RIGHT] and bar_rect.right < SCREEN_W:
            bar_rect.x += bar_speed
        ball_rect.x += ball_speed_x
        ball_rect.y += ball_speed_y
        if ball_rect.left <= 0 or ball_rect.right >= SCREEN_W:
            ball_speed_x *= -1
        if ball_rect.top <= 0:
            ball_speed_y *= -1
        if ball_rect.colliderect(bar_rect) and ball_speed_y > 0:
            ball_speed_y *= -1
            score += 1
        if ball_rect.bottom > SCREEN_H:
            game_over = True
    screen.fill(BLACK)
    score_text = font.render(f"Score : {score}", True, WHITE)
    screen.blit(score_text , (10,10))
    screen.blit(bar , bar_rect)
    screen.blit(ball , ball_rect)

    if game_over:
        text_go = font.render("GAME OVER!!", True, WHITE)
        screen.blit(text_go , (SCREEN_W//2 - 120, SCREEN_H//2 - 20))

        hint = pygame.font.SysFont(None, 30).render("Press SPACE to Restart", True, WHITE)
        screen.blit(hint, (SCREEN_W//2 - 140, SCREEN_H//2 + 20))

    pygame.display.update()
    clock.tick(FPS)