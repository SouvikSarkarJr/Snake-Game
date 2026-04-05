
# THIS IS THE COMMAND TO RUN THIS PYTHON FILE

# python3.11 SnakeGame.py

import pygame
import time
from pygame.locals import *
import random

size = 4

class Apple:
    
    def __init__ (self,parent_screen):
        self.parent_screen = parent_screen
        self.img = pygame.image.load("resources/apple.jpg") # snake food
        self.x = 120
        self.y = 120
    
    def draw(self):
        self.parent_screen.blit(self.img,(self.x, self.y))

    def move(self):
        self.x = random.randint(1, 24) * 40
        self.y = random.randint(1, 18) * 40

class Snake :
   
    def __init__(self, parent_screen, length):
        
        self.parent_screen = parent_screen

        # Creation of "SNAKE"

        self.block = pygame.image.load("resources/block.jpg").convert()
        
        # fixing of the snake length
        
        self.length = length 
        
        # get block size dynamically

        self.block_size = self.block.get_width()

        self.x = [self.block_size]*length 
        self.y = [self.block_size]*length

        self.direction = 'right'
    
    def draw(self, background):
        self.parent_screen.blit(background, (0,0)) # added background

        # Eyes

        for i in range(self.length):
            if i == 0:
                self.parent_screen.blit(self.block,(self.x[i], self.y[i]))

                cx = self.x[i]
                cy = self.y[i]
                bs = self.block_size

                if self.direction == 'right':
                    eye1 = (cx + int(bs*0.7), cy + int(bs*0.3))
                    eye2 = (cx + int(bs*0.7), cy + int(bs*0.7))
                elif self.direction == 'left':
                    eye1 = (cx + int(bs*0.3), cy + int(bs*0.3))
                    eye2 = (cx + int(bs*0.3), cy + int(bs*0.7))
                elif self.direction == 'up':
                    eye1 = (cx + int(bs*0.3), cy + int(bs*0.3))
                    eye2 = (cx + int(bs*0.7), cy + int(bs*0.3))
                else:
                    eye1 = (cx + int(bs*0.3), cy + int(bs*0.7))
                    eye2 = (cx + int(bs*0.7), cy + int(bs*0.7))

                pygame.draw.circle(self.parent_screen, (30,30,30), eye1, 4)
                pygame.draw.circle(self.parent_screen, (30,30,30), eye2, 4)

                if self.direction == 'right':
                    pygame.draw.line(self.parent_screen, (180,0,0), (cx+bs, cy+bs//2), (cx+bs+10, cy+bs//2), 2)
                elif self.direction == 'left':
                    pygame.draw.line(self.parent_screen, (180,0,0), (cx, cy+bs//2), (cx-10, cy+bs//2), 2)
                elif self.direction == 'up':
                    pygame.draw.line(self.parent_screen, (180,0,0), (cx+bs//2, cy), (cx+bs//2, cy-10), 2)
                else:
                    pygame.draw.line(self.parent_screen, (180,0,0), (cx+bs//2, cy+bs), (cx+bs//2, cy+bs+10), 2)

            else:
                self.parent_screen.blit(self.block,(self.x[i], self.y[i]))

    def walk(self, background): 
        
        # automatic walking of snake

        for i in range(self.length-1,0,-1):
            self.x[i] = self.x[i-1]
            self.y[i] = self.y[i-1]
        
        if self.direction == 'left':
            self.x[0] -= self.block_size
        elif self.direction == 'right':
            self.x[0] += self.block_size
        elif self.direction == 'up':
            self.y[0] -= self.block_size
        elif self.direction == 'down':
            self.y[0] += self.block_size
        
        self.draw(background)

    def increase_length(self):
        self.length += 1
        self.x.append(self.x[-1])
        self.y.append(self.y[-1])

    def move_up(self):
        self.direction = 'up'
        
    def move_down(self):
        self.direction = 'down'

    def move_left(self):
        self.direction = 'left'

    def move_right(self):
        self.direction = 'right'


class Game:
    def __init__(self):
        pygame.init()
        pygame.mixer.init()

        self.surface = pygame.display.set_mode((1000,800)) # screen size

        self.background = pygame.image.load("resources/background.jpg").convert()
        self.background = pygame.transform.scale(self.background, (1000,800))

        pygame.mixer.music.load("resources/bg_music.mp3")
        pygame.mixer.music.play(-1)

        self.eat_sound = pygame.mixer.Sound("resources/ding.mp3")
        self.crash_sound = pygame.mixer.Sound("resources/crash.mp3")

        self.snake = Snake(self.surface,3) # initial length of the snake
        self.snake.draw(self.background)
        self.apple = Apple(self.surface)
        self.score = 0
        self.font = pygame.font.SysFont('arial',30)
        self.clock = pygame.time.Clock()

    def show_score(self):
        score_text = self.font.render(f"Score: {self.score}", True, (255,255,255)) # Score
        self.surface.blit(score_text,(10,10)) # Score Display

    def is_collision(self, x1, y1, x2, y2):
        return x1 == x2 and y1 == y2

    def display_game_over(self):
        self.crash_sound.play()

        self.surface.fill((0,0,0))

        # Game Over

        text1 = self.font.render("Game Over!", True, (255,255,255))
        text2 = self.font.render(f"Final Score: {self.score}", True, (255,255,255)) 
        text3 = self.font.render("Press ENTER to Restart or ESC to Quit", True, (255,255,255)) # reset

        self.surface.blit(text1,(350,250))
        self.surface.blit(text2,(350,300))
        self.surface.blit(text3,(250,380))

        pygame.display.flip()

        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == KEYDOWN:
                    if event.key == K_RETURN:
                        self.reset()
                        waiting = False
                    if event.key == K_ESCAPE:
                        pygame.quit()
                        quit()

    def reset(self):
        self.snake = Snake(self.surface,3)
        self.apple = Apple(self.surface)
        self.score = 0

    def run(self):

        # window open untill closed

        running = True

        while running:
            for event in pygame.event.get():

                if event.type == KEYDOWN:
                    if event.key == K_ESCAPE:
                        running = False # Quit using "esc" key

                    if event.key == K_DOWN:
                        self.snake.move_down() # Arrow Down Key

                    if event.key == K_UP:
                        self.snake.move_up() # Arrow Up Key

                    if event.key == K_LEFT:
                        self.snake.move_left() # Arrow Left Key

                    if event.key == K_RIGHT:
                        self.snake.move_right() # Arrow Right Key


                elif event.type == QUIT:
                    running = False # Quit using "X" button

            try:
                self.snake.walk(self.background)

                # collision detection
                if self.is_collision(self.snake.x[0], self.snake.y[0], self.apple.x, self.apple.y):
                    self.snake.increase_length()
                    self.apple.move()
                    self.score += 1
                    self.eat_sound.play()

                for i in range(1, self.snake.length):
                    if self.is_collision(self.snake.x[0], self.snake.y[0], self.snake.x[i], self.snake.y[i]):
                        raise Exception("Game Over")

                if not (0 <= self.snake.x[0] <= 1000 and 0 <= self.snake.y[0] <= 800):
                    raise Exception("Game Over")

                self.apple.draw()
                self.show_score()
                pygame.display.flip()

            except Exception:
                self.display_game_over()

            self.clock.tick(10)


if __name__ == "__main__":
    game = Game()
    game.run()

# Version - 01 : 31st March 2023
# Version - 02 : 1st April 2023
# Version - 03 : 5th April 2023
# Version - 04 : 6th April 2023
# Version - 05 : 8th April 2023