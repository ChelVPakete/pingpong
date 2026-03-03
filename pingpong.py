from pygame import *
from random import randint

back = (6,158,77)
mw = display.set_mode((700,500))
clock = time.Clock()

class GameSprite(sprite.Sprite):
    def __init__(self,x,y,player_image,speed,width,height):
        super().__init__()
        self.image = transform.scale(image.load(player_image),(width,height))
        self.speed = speed
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

    def reset(self):
        mw.blit(self.image, (self.rect.x, self.rect.y))


class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_w] and self.rect.y > 0:
            self.rect.y -= self.speed
        if keys[K_s] and self.rect.y < 500:
            self.rect.y += self.speed
    def update2(self):
        keys = key.get_pressed()
        if keys[K_UP] and self.rect.y > 0:
            self.rect.y -= self.speed
        if keys[K_DOWN] and self.rect.y < 500:
            self.rect.y += self.speed

way = randint(1,2)
way2 = randint(1,2)
class Ball(GameSprite):
    global way
    global way2
    def update(self,way,way2):
        if way == 1:
            self.rect.x += self.speed
        if way2 == 1:
            self.rect.y += self.speed
        if way == 2:
            self.rect.x -= self.speed
        if way2 == 2:
            self.rect.y -= self.speed
        if self.rect.y >= 10:
            way2 = 2
        if self.rect.y >= 400:
            way2 = 1

        
player1 = Player(5,250,'platform.png',4,50,150)

player2 = Player(640,250,'platform2.png',4,50,150)

ball = Ball(350,250,'ball.png',1,60,60)

game = True
while game:
    mw.fill(back)
    for e in event.get():
        if e.type == QUIT:
            game = False
    player1.reset()
    player1.update()
    player2.reset()
    player2.update2()
    ball.reset()
    ball.update(way,way2)
    display.update()
    clock.tick(60)