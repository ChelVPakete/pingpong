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


way = randint(1,4)
class Ball(GameSprite):
    def update(self):
        global way
        if way == 1:
            self.rect.x += self.speed
            self.rect.y += self.speed
            print('1')
        if way == 2:
            self.rect.x -= self.speed
            self.rect.y += self.speed
            print('2')
        if way == 3:
            self.rect.x += self.speed
            self.rect.y -= self.speed
            print('3')
        if way == 4:
            self.rect.x -= self.speed
            self.rect.y -= self.speed
            print('4')
        if self.rect.y < 5 and self.rect.x > 350:
            way = 1
        if self.rect.y > 450 and self.rect.x > 350:
            way = 3
        if self.rect.y < 5 and self.rect.x < 350:
            way = 2
        if self.rect.y > 450 and self.rect.x < 350:
            way = 4

        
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
    ball.update()
    if sprite.collide_rect(player1,ball):
        way = randint(1,3)
    if sprite.collide_rect(player2,ball):
        way = randint(2,4)
    display.update()
    clock.tick(60)