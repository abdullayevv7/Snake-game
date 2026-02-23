import pygame
import random

pygame.init()

# Oyna
width = 600
height = 400
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("🐍 Modern Snake Game")

# Ranglar
black = (15, 15, 15)
green = (0, 200, 0)
dark_green = (0, 120, 0)
red = (220, 50, 50)
white = (240, 240, 240)
grid_color = (40, 40, 40)

snake_block = 20
snake_speed = 5   # Sekin boshlanadi

clock = pygame.time.Clock()
font = pygame.font.SysFont("consolas", 20)
big_font = pygame.font.SysFont("consolas", 35)

def draw_grid():
    for x in range(0, width, snake_block):
        pygame.draw.line(screen, grid_color, (x, 0), (x, height))
    for y in range(0, height, snake_block):
        pygame.draw.line(screen, grid_color, (0, y), (width, y))

def draw_snake(snake_list):
    for i, segment in enumerate(snake_list):
        if i == len(snake_list) - 1:
            pygame.draw.rect(screen, green, [segment[0], segment[1], snake_block, snake_block])
        else:
            pygame.draw.rect(screen, dark_green, [segment[0], segment[1], snake_block, snake_block])

def draw_score(score, speed):
    text = font.render(f"Score: {score}  Speed: {speed}", True, white)
    screen.blit(text, [10, 10])

def game_loop():
    global snake_speed
    
    game_over = False
    game_close = False

    x = width // 2
    y = height // 2
    dx = 0
    dy = 0

    snake_list = []
    length = 1
    score = 0
    snake_speed = 5

    food_x = random.randrange(0, width - snake_block, snake_block)
    food_y = random.randrange(0, height - snake_block, snake_block)

    while not game_over:

        while game_close:
            screen.fill(black)
            msg = big_font.render("GAME OVER", True, red)
            screen.blit(msg, [width//3, height//3])
            draw_score(score, snake_speed)
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    if event.key == pygame.K_c:
                        return game_loop()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT and dx == 0:
                    dx = -snake_block
                    dy = 0
                elif event.key == pygame.K_RIGHT and dx == 0:
                    dx = snake_block
                    dy = 0
                elif event.key == pygame.K_UP and dy == 0:
                    dy = -snake_block
                    dx = 0
                elif event.key == pygame.K_DOWN and dy == 0:
                    dy = snake_block
                    dx = 0

        x += dx
        y += dy

        if x < 0 or x >= width or y < 0 or y >= height:
            game_close = True

        screen.fill(black)
        draw_grid()

        pygame.draw.circle(screen, red, 
            (food_x + snake_block//2, food_y + snake_block//2),
            snake_block//2)

        snake_head = [x, y]
        snake_list.append(snake_head)

        if len(snake_list) > length:
            del snake_list[0]

        for segment in snake_list[:-1]:
            if segment == snake_head:
                game_close = True

        draw_snake(snake_list)
        draw_score(score, snake_speed)
        pygame.display.update()

        if x == food_x and y == food_y:
            food_x = random.randrange(0, width - snake_block, snake_block)
            food_y = random.randrange(0, height - snake_block, snake_block)
            length += 1
            score += 1

            # Har 3 ta ovqatdan keyin tezlashadi
            if score % 3 == 0:
                snake_speed += 1

        clock.tick(snake_speed)

    pygame.quit()
    quit()

game_loop()