import pygame
import random

# Initialize pygame
pygame.init()

# Set up the game window
window_width = 500
window_height = 500
window = pygame.display.set_mode((window_width, window_height))
pygame.display.set_caption('Snake Game')

# Set up the colors
white = (255, 255, 255)
black = (0, 0, 0)
red = (255, 0, 0)

# Set up the font
font = pygame.font.SysFont(None, 25)

# Set up the snake
snake_block_size = 10
snake_speed = 10
snake_list = []
snake_length = 1
x1 = 250
y1 = 250
x1_change = 0
y1_change = 0

# Set up the food
food_block_size = 10
food_x = round(random.randrange(0, window_width - food_block_size) / 10.0) * 10.0
food_y = round(random.randrange(0, window_height - food_block_size) / 10.0) * 10.0

# Set up the score
score = 0

# Define the functions
def snake(snake_block_size, snake_list):
    for x in snake_list:
        pygame.draw.rect(window, black, [x[0], x[1], snake_block_size, snake_block_size])

def message(msg, color):
    mesg = font.render(msg, True, color)
    window.blit(mesg, [window_width / 6, window_height / 3])

def display_score(score):
    value = font.render('Score: ' + str(score), True, black)
    window.blit(value, [0, 0])

# Set up the game loop
game_over = False
clock = pygame.time.Clock()

while not game_over:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_over = True
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                x1_change = -snake_block_size
                y1_change = 0
            elif event.key == pygame.K_RIGHT:
                x1_change = snake_block_size
                y1_change = 0
            elif event.key == pygame.K_UP:
                y1_change = -snake_block_size
                x1_change = 0
            elif event.key == pygame.K_DOWN:
                y1_change = snake_block_size
                x1_change = 0

    # Check if the snake hits the boundary
    if x1 >= window_width or x1 < 0 or y1 >= window_height or y1 < 0:
        game_over = True

    # Update the position of
    x1 += x1_change
    y1 += y1_change

    # Draw the background color
    window.fill(white)

    # Draw the food
    pygame.draw.rect(window, red, [food_x, food_y, food_block_size, food_block_size])

    # Update the snake's head and body
    snake_head = []
    snake_head.append(x1)
    snake_head.append(y1)
    snake_list.append(snake_head)

    if len(snake_list) > snake_length:
        del snake_list[0]

    for x in snake_list[:-1]:
        if x == snake_head:
            game_over = True

    snake(snake_block_size, snake_list)

    # Check if the snake eats the food
    if x1 == food_x and y1 == food_y:
        food_x = round(random.randrange(0, window_width - food_block_size) / 10.0) * 10.0
        food_y = round(random.randrange(0, window_height - food_block_size) / 10.0) * 10.0
        snake_length += 1
        score += 10

    # Update the score
    display_score(score)

    # Update the screen
    pygame.display.update()

    # Set the game speed
    clock.tick(snake_speed)

# Quit the game
pygame.quit()
quit()

