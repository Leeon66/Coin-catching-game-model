import pygame
import sys
import os 
import random


pygame.init()

WIDTH, HEIGHT = 600, 400
BLOCK_SIZE = 20
SPEED = 10
                                                                                                                                                                                        
BACKGROUND_COLOR = (20, 20, 20)
SNAKE_COLOR = (255, 0, 0)
FOOD_COLOR = (0, 0, 255)
TEXT_COLOR = (255, 255, 255)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Simple Snake Game")
clock = pygame.time.Clock()
font = pygame.font.SysFont("arial", 24)

def show_score(score):
   
    score_surface = font.render(f"Score: {score}", True, TEXT_COLOR)
    screen.blit(score_surface, (10, 10))

def generate_food(snake_body):
    
    while True:
        x = random.randint(0, (WIDTH - BLOCK_SIZE) // BLOCK_SIZE) * BLOCK_SIZE
        y = random.randint(0, (HEIGHT - BLOCK_SIZE) // BLOCK_SIZE) * BLOCK_SIZE
        if [x, y] not in snake_body:
            return [x, y]

def main():
    # Game Variables
    snake_pos = [100, 50]  # Starting position 
    snake_body = [[100, 50], [80, 50], [60, 50]]  
    
    food_pos = generate_food(snake_body)
    
  
    direction = "RIGHT"
    change_to = direction
    
    score = 0

    # Game loop
    while True:
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and direction != "DOWN":
                    change_to = "UP"
                elif event.key == pygame.K_DOWN and direction != "UP":
                    change_to = "DOWN"
                elif event.key == pygame.K_LEFT and direction != "RIGHT":
                    change_to = "LEFT"
                elif event.key == pygame.K_RIGHT and direction != "LEFT":
                    change_to = "RIGHT"

        
        direction = change_to

    
        if direction == "UP":
            snake_pos[1] -= BLOCK_SIZE
        elif direction == "DOWN":
            snake_pos[1] += BLOCK_SIZE
        elif direction == "LEFT":
            snake_pos[0] -= BLOCK_SIZE
        elif direction == "RIGHT":
            snake_pos[0] += BLOCK_SIZE

      
        snake_body.insert(0, list(snake_pos))  # Add new head 
        
        if snake_pos == food_pos:
            score += 1
            food_pos = generate_food(snake_body)
        else:
            snake_body.pop()  

      
        # Wall Collision
        if snake_pos[0] < 0 or snake_pos[0] >= WIDTH or snake_pos[1] < 0 or snake_pos[1] >= HEIGHT:
            print(f"Game Over! Final Score: {score}")
            pygame.quit()
            sys.exit()
            

        for block in snake_body[1:]:
            if snake_pos == block:
                print(f"Game Over! Final Score: {score}")
                pygame.quit()
                sys.exit()


        screen.fill(BACKGROUND_COLOR)
        
        # Draw Snake
        for block in snake_body:
            pygame.draw.rect(screen, SNAKE_COLOR, pygame.Rect(block[0], block[1], BLOCK_SIZE, BLOCK_SIZE))
            
        # Draw Food
        pygame.draw.rect(screen, FOOD_COLOR, pygame.Rect(food_pos[0], food_pos[1], BLOCK_SIZE, BLOCK_SIZE))
        
        show_score(score)

        pygame.display.flip()
        clock.tick(SPEED)

if __name__ == "__main__":
    main()