
import pygame
import random
import math


pygame.init()

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("X_Ball_Game by Nuhan Habib")

#brick_color
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (217, 87, 99)
GREEN = (89, 189, 101)
BLUE = (78, 128, 240)
YELLOW = (255, 217, 102)
ORANGE = (255, 159, 67)
PURPLE = (155, 89, 182)

#variables
clock = pygame.time.Clock()
FPS = 60
score = 0
lives = 5
game_over = False
level = 1
max_levels = 10000 #we_can_define_unlimited_levels

#font
font = pygame.font.Font(None, 36)
large_font = pygame.font.Font(None, 72)

#paddle
class Paddle:
    def __init__(self):
        self.width = 100
        self.height = 15
        self.x = (SCREEN_WIDTH - self.width) // 2
        self.y = SCREEN_HEIGHT - 40
        self.speed = 10
        self.rect = pygame.Rect(self.x, self.y, self.width, self.height)

    def move(self):
        mouse_x = pygame.mouse.get_pos()[0]
        self.rect.x = mouse_x - self.width // 2
        
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > SCREEN_WIDTH:
            self.rect.right = SCREEN_WIDTH

    def draw(self):
        pygame.draw.rect(screen, BLUE, self.rect, border_radius=5)

#x_ball
class Ball:
    def __init__(self):
        self.radius = 10
        self.reset() 

    def move(self):
        self.rect.x += self.dx
        self.rect.y += self.dy

        if self.rect.left <= 0 or self.rect.right >= SCREEN_WIDTH:
            self.dx *= -1
        if self.rect.top <= 0:
            self.dy *= -1

    def draw(self):
        pygame.draw.circle(screen, WHITE, self.rect.center, self.radius)

    def reset(self):
        self.rect = pygame.Rect(
            SCREEN_WIDTH // 2 - self.radius,
            SCREEN_HEIGHT - 150,
            self.radius * 2,
            self.radius * 2
        )
        angle = random.uniform(math.radians(-60), math.radians(-120))
        self.speed = 5
        self.dx = self.speed * math.cos(angle)
        self.dy = self.speed * math.sin(angle)

#brick 
class Brick:
    def __init__(self, x, y, color):
        self.width = 75
        self.height = 20
        self.rect = pygame.Rect(x, y, self.width, self.height)
        self.color = color

    def draw(self):
        pygame.draw.rect(screen, self.color, self.rect)
        # Add a small border for better visuals
        pygame.draw.rect(screen, BLACK, self.rect, 2)

#game_functions
def create_level(level_number):
    """Creates a brick layout based on the level number."""
    bricks = []
    rows = 6
    cols = 10
    colors = [RED, ORANGE, YELLOW, GREEN, PURPLE]
    
    for row in range(rows):
        for col in range(cols):
            if level_number == 1 and (col % 2 == 0):
                continue
            if level_number == 2 and (row + col) % 2 == 0:
                continue
            if level_number == 3 and (2 < col < 7 and 1 < row < 4):
                 continue

            brick_x = col * (75 + 5) + 35
            brick_y = row * (20 + 5) + 50
            color = colors[row % len(colors)]
            bricks.append(Brick(brick_x, brick_y, color))
    return bricks

def handle_collisions(ball, paddle, bricks):
    """Handles all game collisions and returns the score change."""
    score_change = 0

    if ball.rect.colliderect(paddle.rect):
        ball.dy *= -1
        ball.rect.bottom = paddle.rect.top

        hit_pos = (ball.rect.centerx - paddle.rect.centerx) / (paddle.width / 2)
        ball.dx = ball.speed * hit_pos * 1.5


    brick_to_remove = None
    for brick in bricks:
        if ball.rect.colliderect(brick.rect):
            brick_to_remove = brick
            ball.dy *= -1 
            score_change += 10
            break
            
    if brick_to_remove:
        bricks.remove(brick_to_remove)

    return score_change

def draw_text(text, font, color, surface, x, y):
    """Utility function to draw text on the screen."""
    text_obj = font.render(text, True, color)
    text_rect = text_obj.get_rect()
    text_rect.topleft = (x, y)
    surface.blit(text_obj, text_rect)

#game_objects
paddle = Paddle()
ball = Ball()
bricks = create_level(level)

#main_game_loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if game_over and event.type == pygame.KEYDOWN:
            game_over = False
            score = 0
            lives = 3
            level = 1
            bricks = create_level(level)
            ball.reset()
            paddle.__init__() 


    if not game_over:
        paddle.move()
        ball.move()
        score_change = handle_collisions(ball, paddle, bricks)
        score += score_change

        if ball.rect.top > SCREEN_HEIGHT:
            lives -= 1
            if lives <= 0:
                game_over = True
            else:
                ball.reset()
        
        if not bricks:
            level += 1
            if level > max_levels:
                game_over = True #you_won
            else:
                bricks = create_level(level)
                ball.reset()

    #screen_color
    screen.fill(BLACK)

    if not game_over:
        paddle.draw()
        ball.draw()
        for brick in bricks:
            brick.draw()

        #score_and_lives
        draw_text(f"Score: {score}", font, WHITE, screen, 10, 10)
        draw_text(f"Lives: {lives}", font, WHITE, screen, SCREEN_WIDTH - 120, 10)
        draw_text(f"Level: {level}", font, WHITE, screen, SCREEN_WIDTH // 2 - 50, 10)
    else:
        if lives <= 0:
             draw_text("GAME OVER", large_font, RED, screen, SCREEN_WIDTH // 2 - 180, SCREEN_HEIGHT // 2 - 50)
        else: 
             draw_text("YOU WIN!", large_font, GREEN, screen, SCREEN_WIDTH // 2 - 150, SCREEN_HEIGHT // 2 - 50)
             
        draw_text("Press any key to play again", font, WHITE, screen, SCREEN_WIDTH // 2 - 160, SCREEN_HEIGHT // 2 + 20)

    pygame.display.flip()
    clock.tick(FPS)
pygame.quit()
