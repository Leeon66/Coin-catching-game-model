import pygame
import random
import sys

#Initialize Pygame
pygame.init()

# Game Constants
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60

# Colors 
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 87, 51)
GOLD = (255, 215, 0)

# Set up the Screen
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Coin Catcher!")
clock = pygame.time.Clock()

#  Game Variables
# Player (Platform)
player_width = 100
player_height = 20
player_x = (SCREEN_WIDTH - player_width) // 2
player_y = SCREEN_HEIGHT - player_height - 10
player_speed = 8

# Coin
coin_size = 30
coin_x = random.randint(0, SCREEN_WIDTH - coin_size)
coin_y = -coin_size
coin_speed = 5

# Score
score = 0
font = pygame.font.SysFont("Arial", 36)

# Game Loop
running = True
while running:
    # --- Event Handling ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Player Movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player_x > 0:
        player_x -= player_speed
    if keys[pygame.K_RIGHT] and player_x < SCREEN_WIDTH - player_width:
        player_x += player_speed

    #  Game Logic
    # Move the coin down
    coin_y += coin_speed

    # Check if coin missed the basket 
    if coin_y > SCREEN_HEIGHT:
        coin_x = random.randint(0, SCREEN_WIDTH - coin_size)
        coin_y = -coin_size
        # Optional: decrease score or reset if you want it harder!

    # Create rectangles
    player_rect = pygame.Rect(player_x, player_y, player_width, player_height)
    coin_rect = pygame.Rect(coin_x, coin_y, coin_size, coin_size)

    # Collision detection
    if player_rect.colliderect(coin_rect):
        score += 1
        coin_speed += 0.2  # Make the game speed up progressivly
        # Reset coin to the top
        coin_x = random.randint(0, SCREEN_WIDTH - coin_size)
        coin_y = -coin_size

    #  Drawing Everything
    screen.fill(BLACK)  # Clear the screen with a black background

    # Draw Player (Red Rectangle)
    pygame.draw.rect(screen, RED, player_rect)

    # Draw Coin (Gold Circle)
    pygame.draw.ellipse(screen, GOLD, coin_rect)

    # Draw Score text
    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (10, 10))

    # Update display
    pygame.display.flip()

    # Cap the frame rate
    clock.tick(FPS)

# Clean up and exit
pygame.quit()
sys.exit()