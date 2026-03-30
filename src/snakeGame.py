import pygame
import random

pygame.init()

white = (255, 255, 255)
black = (0, 0, 0)
red = (255, 0, 0)

Edges = [600, 600]

dis = pygame.display.set_mode((Edges[0], Edges[1]))
pygame.display.set_caption("Snake Game")
clock = pygame.time.Clock()

CELL_SIZE = 20

previous = []

Rfoods = ["red", "blue", "purple", "black"]

Foods = {
  "red": {
    "color":"red",
    "value":1
  },
  "blue": {
    "color":"blue",
    "value":5
  },
  "purple": {
    "color":"purple",
    "value":-5,
    "delay": 50
  },
  "black": {
    "color":"black",
    "value":0,
    "delay": 100
  }
}

class Snake:
    def __init__(self, x, y):
        self.body = [[x, y]]
        self.direction = [CELL_SIZE, 0]
        self.to_add = []
        self.to_del = []

    def move(self):
      self.previous = self.body[-1][:]
      new_head = [self.body[0][0] + self.direction[0],
                  self.body[0][1] + self.direction[1]]
      self.body.insert(0, new_head)
      self.body.pop()


    def grow(self):
      tail = self.previous
      self.body.append(tail)
      
    def reduce(self):
      global game_over
      self.body.pop()
      if len(self.body) == 0:
        game_over = True


    def set_direction(self, x_change, y_change):
        if [x_change, y_change] != [-self.direction[0], -self.direction[1]]:
            self.direction = [x_change, y_change]

    def draw(self, surface):
        for segment in self.body:
            pygame.draw.rect(surface, black, [segment[0], segment[1], CELL_SIZE, CELL_SIZE])

class Food:
    def __init__(self,type=None):
        fooda = "red"
        if type != None:
          fooda = Foods[type]
        else:
          random_type = random.choice(Rfoods)
          fooda = Foods[random_type]
          
        self.color = fooda["color"]
          
        self.position = [random.randrange(0, Edges[0] // CELL_SIZE) * CELL_SIZE,
                         random.randrange(0, Edges[1] // CELL_SIZE) * CELL_SIZE]
        self.value = fooda["value"]
        
        if fooda.get("delay") :
          self.delay = fooda["delay"]

    def spawn(self):
        self.position = [random.randrange(0, Edges[0] // CELL_SIZE) * CELL_SIZE,
                         random.randrange(0, Edges[1] // CELL_SIZE) * CELL_SIZE]

    def draw(self, surface):
        pygame.draw.rect(surface, self.color, [self.position[0], self.position[1], CELL_SIZE, CELL_SIZE])

snake = Snake(300, 300)
food = Food()
game_over = False

while not game_over:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_over = True
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                snake.set_direction(-CELL_SIZE, 0)
            elif event.key == pygame.K_RIGHT:
                snake.set_direction(CELL_SIZE, 0)
            elif event.key == pygame.K_UP:
                snake.set_direction(0, -CELL_SIZE)
            elif event.key == pygame.K_DOWN:
                snake.set_direction(0, CELL_SIZE)
            elif event.key == pygame.K_q:
                game_over = True

    snake.move()

    if snake.body[0] == food.position:
        value = food.value
        bad = False
        if value <= 0:
          bad = True
          value = -value
        for _ in range(value):
          if (bad):
            snake.to_del.append(1)
          else:
            snake.to_add.append(1)
        food = Food()
      
    if hasattr(food, "delay"):
      if food.delay <= 0:
        food = Food()
      else:
        food.delay -= 1
        
    if len(snake.to_add) > 0:
      snake.to_add.pop()
      snake.grow()

    head_x, head_y = snake.body[0]
    if head_x < 0 or head_x >= Edges[0] or head_y < 0 or head_y >= Edges[1]:
        game_over = True

    if snake.body[0] in snake.body[1:]:
        game_over = True

    for y in range(0, Edges[1], CELL_SIZE):
      for x in range(0, Edges[0], CELL_SIZE):
        color = (230, 230, 230) if (x // CELL_SIZE + y // CELL_SIZE) % 2 == 0 else (255, 255, 255)
        pygame.draw.rect(dis, color, [x, y, CELL_SIZE, CELL_SIZE])
    snake.draw(dis)
    food.draw(dis)
    pygame.display.update()
    
    if len(snake.to_del) > 0:
      snake.to_del.pop()
      snake.reduce()

    clock.tick(10)
    
print("Score :",len(snake.body)-1)

pygame.quit()