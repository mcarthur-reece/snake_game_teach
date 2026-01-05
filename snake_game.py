import pygame
import random

# Initialize Pygame
pygame.init()

# Game Constants
SCREEN_WIDTH = 600
SCREEN_HEIGHT = 400
GRID_SIZE = 20
GRID_WIDTH = SCREEN_WIDTH // GRID_SIZE
GRID_HEIGHT = SCREEN_HEIGHT // GRID_SIZE

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)

# Set up the display
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption('Snake Game')
clock = pygame.time.Clock()

# Snake starting position and direction
snake = [(GRID_WIDTH // 2, GRID_HEIGHT // 2)]
direction = (1, 0)  # Moving right
next_direction = (1, 0)

# Food position
food = (random.randint(0, GRID_WIDTH - 1), random.randint(0, GRID_HEIGHT - 1))

# Score
score = 0
font = pygame.font.Font(None, 36)

# Game loop
running = True
game_over = False

while running:
    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and direction != (0, 1):
                next_direction = (0, -1)
            elif event.key == pygame.K_DOWN and direction != (0, -1):
                next_direction = (0, 1)
            elif event.key == pygame.K_LEFT and direction != (1, 0):
                next_direction = (-1, 0)
            elif event.key == pygame.K_RIGHT and direction != (-1, 0):
                next_direction = (1, 0)
            elif event.key == pygame.K_SPACE and game_over:
                # Restart game
                snake = [(GRID_WIDTH // 2, GRID_HEIGHT // 2)]
                direction = (1, 0)
                next_direction = (1, 0)
                food = (random.randint(0, GRID_WIDTH - 1), random.randint(0, GRID_HEIGHT - 1))
                score = 0
                game_over = False

    if not game_over:
        # Update direction
        direction = next_direction
        
        # Move snake
        head_x, head_y = snake[0]
        new_head = (head_x + direction[0], head_y + direction[1])
        
        # Check collisions with walls
        if (new_head[0] < 0 or new_head[0] >= GRID_WIDTH or 
            new_head[1] < 0 or new_head[1] >= GRID_HEIGHT):
            game_over = True
        
        # Check collision with self
        if new_head in snake:
            game_over = True
        
        if not game_over:
            # Add new head
            snake.insert(0, new_head)
            
            # Check if food is eaten
            if new_head == food:
                score += 10
                food = (random.randint(0, GRID_WIDTH - 1), random.randint(0, GRID_HEIGHT - 1))
                # Make sure food doesn't spawn on snake
                while food in snake:
                    food = (random.randint(0, GRID_WIDTH - 1), random.randint(0, GRID_HEIGHT - 1))
            else:
                # Remove tail if no food eaten
                snake.pop()
    
    # Drawing
    screen.fill(BLACK)
    
    # Draw snake
    for segment in snake:
        pygame.draw.rect(screen, GREEN, 
                        (segment[0] * GRID_SIZE, segment[1] * GRID_SIZE, 
                         GRID_SIZE - 2, GRID_SIZE - 2))
    
    # Draw food
    pygame.draw.rect(screen, RED, 
                    (food[0] * GRID_SIZE, food[1] * GRID_SIZE, 
                     GRID_SIZE - 2, GRID_SIZE - 2))
    
    # Draw score
    score_text = font.render(f'Score: {score}', True, WHITE)
    screen.blit(score_text, (10, 10))
    
    # Draw game over message
    if game_over:
        game_over_text = font.render('GAME OVER!', True, WHITE)
        restart_text = font.render('Press SPACE to restart', True, WHITE)
        screen.blit(game_over_text, (SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT // 2 - 40))
        screen.blit(restart_text, (SCREEN_WIDTH // 2 - 150, SCREEN_HEIGHT // 2))
    
    pygame.display.flip()
    clock.tick(10)  # 10 FPS = snake speed

pygame.quit()