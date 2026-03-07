from pygame import *
from random import randint
font.init()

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
        if way == 3:
            self.rect.x -= self.speed
            self.rect.y += self.speed
            print('3')
        if way == 2:
            self.rect.x += self.speed
            self.rect.y -= self.speed
            print('2')
        if way == 4:
            self.rect.x -= self.speed
            self.rect.y -= self.speed
            print('4')
        if self.rect.y < 5 and way == 4:
            way = 3
        if self.rect.y > 450 and way == 1:
            way = 2
        if self.rect.y < 5 and way == 2:
            way = 1
        if self.rect.y > 450 and way == 3:
            way = 4

font1 = font.SysFont('Arial',20)
        
player1 = Player(5,250,'platform.png',4,50,150)

player2 = Player(640,250,'platform2.png',4,50,150)

ball = Ball(350,250,'ball.png',4,20,20)

game = True
flag1 = False
win1 = font.SysFont('Arial',70).render('PLAYER1 WINS!!!', True, (255,255,255))
win2 = font.SysFont('Arial',70).render('PLAYER2 WINS!!!', True, (255,255,255))
point = font.SysFont('Arial',70).render('1 point!', True, (255,255,255))
point2 = font.SysFont('Arial',70).render('2 point!!', True, (255,255,255))
points1 = 0
points2 = 0
while game:
    mw.fill(back)
    for e in event.get():
        if e.type == QUIT:
            game = False
    if flag1 != True:
        player1.reset()
        player1.update()
        player2.reset()
        player2.update2()
        ball.reset()
        ball.update()
        pooint = font1.render('Player1: ' + str(points1), True,(255,255,255))
        pooint2 = font1.render('Player2: ' + str(points2), True, (255,255,255))
        mw.blit(pooint,(300,10))
        mw.blit(pooint2,(300,450))
        if sprite.collide_rect(player1,ball):
            way = randint(1,2)
        if sprite.collide_rect(player2,ball):
            way = randint(3,4)
        if ball.rect.x < 0:
            mw.blit(point,(250,250))
            points2 += 1
            flag1 = True
            display.update()
        if ball.rect.x > 700:
            mw.blit(point,(250,250))
            points1 += 1
            flag1 = True
            display.update()
        display.update()
    display.update()
    clock.tick(60)