from pygame import *
from random import randint
from time import sleep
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
        
player1 = Player(5,250,'platform.png',99,1000.10)#4,50,150

player2 = Player(640,250,'platform2.png',99,1000.10)

ball = Ball(350,250,'ball.png',99,100,100)#4,20,20
ball2 = Ball(350,250,'ball.png',99,100,100)
ball3 = Ball(350,250,'ball.png',99,100,100)
ball4 = Ball(350,250,'ball.png',99,100,100)
ball45 = Ball(350,250,'ball.png',99,100,100)
ball5 = Ball(350,250,'ball.png',99,100,100)
ball55 = Ball(350,250,'ball.png',99,100,100)
ball6 = Ball(350,250,'ball.png',99,100,100)
ball7 = Ball(350,250,'ball.png',99,100,100)

game = True
flag1 = False
flag2 = True
flag3 = True
flag4 = True
flag45 = True
flag5 = True
flag55 = True
flag6 = True
flag7 = True
flagEND = False
win1 = font.SysFont('Arial',70).render('PLAYER1 WINS!!!', True, (255,255,255))
win2 = font.SysFont('Arial',70).render('PLAYER2 WINS!!!', True, (255,255,255))
TheEnd = font.SysFont('Arial',70).render('The End', True, (255,255,255))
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
            flag2 = False
            display.update()
            sleep(3)
        if ball.rect.x > 700:
            mw.blit(point,(250,250))
            points1 += 1
            flag1 = True
            flag3 = False
            display.update()
            sleep(3)
        display.update()
    if flag2 != True and points2 != points1:
        player1.reset()
        player1.update()
        player2.reset()
        player2.update2()
        ball2.reset()
        ball2.update()
        pooint = font1.render('Player1: ' + str(points1), True,(255,255,255))
        pooint2 = font1.render('Player2: ' + str(points2), True, (255,255,255))
        mw.blit(pooint,(300,10))
        mw.blit(pooint2,(300,450))
        if sprite.collide_rect(player1,ball2):
            way = randint(1,2)
        if sprite.collide_rect(player2,ball2):
            way = randint(3,4)
        if ball2.rect.x < 0:
            mw.blit(point2,(250,250))
            points2 += 1
            flag2 = True
            flag45 = False
            display.update()
            sleep(3)
        if ball2.rect.x > 700:
            mw.blit(point,(250,250))
            points1 += 1
            flag2 = True
            flag6 = False
            display.update()
            sleep(3)
    if flag3 != True and points1 != points2:
        player1.reset()
        player1.update()
        player2.reset()
        player2.update2()
        ball3.reset()
        ball3.update()
        pooint = font1.render('Player1: ' + str(points1), True,(255,255,255))
        pooint2 = font1.render('Player2: ' + str(points2), True, (255,255,255))
        mw.blit(pooint,(300,10))
        mw.blit(pooint2,(300,450))
        if sprite.collide_rect(player1,ball3):
            way = randint(1,2)
        if sprite.collide_rect(player2,ball3):
            way = randint(3,4)
        if ball3.rect.x < 0:
            mw.blit(point,(250,250))
            points2 += 1
            flag3 = True
            flag6 = False
            display.update()
            sleep(3)
        if ball3.rect.x > 700:
            mw.blit(point2,(250,250))
            points1 += 1
            flag3 = True
            flag55 = False
            display.update()
            sleep(3)
    if flag6 != True and points1 == points2:
        player1.reset()
        player1.update()
        player2.reset()
        player2.update2()
        ball6.reset()
        ball6.update()
        pooint = font1.render('Player1: ' + str(points1), True,(255,255,255))
        pooint2 = font1.render('Player2: ' + str(points2), True, (255,255,255))
        mw.blit(pooint,(300,10))
        mw.blit(pooint2,(300,450))
        if sprite.collide_rect(player1,ball6):
            way = randint(1,2)
        if sprite.collide_rect(player2,ball6):
            way = randint(3,4)
        if ball6.rect.x < 0:
            mw.blit(point2,(250,250))
            points2 += 1
            flag6 = True
            flag4 = False
            display.update()
            sleep(3)
        if ball6.rect.x > 700:
            mw.blit(point2,(250,250))
            points1 += 1
            flag6 = True
            flag5 = False
            display.update()
            sleep(3)
    if flag45 != True and points2 != points1:
        player1.reset()
        player1.update()
        player2.reset()
        player2.update2()
        ball45.reset()
        ball45.update()
        pooint = font1.render('Player1: ' + str(points1), True,(255,255,255))
        pooint2 = font1.render('Player2: ' + str(points2), True, (255,255,255))
        mw.blit(pooint,(300,10))
        mw.blit(pooint2,(300,450))
        if sprite.collide_rect(player1,ball45):
            way = randint(1,2)
        if sprite.collide_rect(player2,ball45):
            way = randint(3,4)
        if ball45.rect.x < 0:
            mw.blit(win2,(100,250))
            points2 += 1
            flag45 = True
            display.update()
            sleep(10)
            flagEND = True
        if ball45.rect.x > 700:
            mw.blit(point,(250,250))
            points1 += 1
            flag45 = True
            flag4 = False
            display.update()
            sleep(3)
    if flag4 != True and points2 != points1:
        player1.reset()
        player1.update()
        player2.reset()
        player2.update2()
        ball4.reset()
        ball4.update()
        pooint = font1.render('Player1: ' + str(points1), True,(255,255,255))
        pooint2 = font1.render('Player2: ' + str(points2), True, (255,255,255))
        mw.blit(pooint,(300,10))
        mw.blit(pooint2,(300,450))
        if sprite.collide_rect(player1,ball4):
            way = randint(1,2)
        if sprite.collide_rect(player2,ball4):
            way = randint(3,4)
        if ball4.rect.x < 0:
            mw.blit(win2,(100,250))
            points2 += 1
            flag4 = True
            display.update()
            sleep(10)
            flagEND = True
        if ball4.rect.x > 700:
            mw.blit(point2,(250,250))
            points1 += 1
            flag4 = True
            flag7 = False
            display.update()
            sleep(3)
    if flag55 != True and points1 != points2:
        player1.reset()
        player1.update()
        player2.reset()
        player2.update2()
        ball55.reset()
        ball55.update()
        pooint = font1.render('Player1: ' + str(points1), True,(255,255,255))
        pooint2 = font1.render('Player2: ' + str(points2), True, (255,255,255))
        mw.blit(pooint,(300,10))
        mw.blit(pooint2,(300,450))
        if sprite.collide_rect(player1,ball55):
            way = randint(1,2)
        if sprite.collide_rect(player2,ball55):
            way = randint(3,4)
        if ball55.rect.x < 0:
            mw.blit(point,(250,250))
            points2 += 1
            flag55 = True
            flag5 = False
            display.update()
            sleep(3)
        if ball55.rect.x > 700:
            mw.blit(win1,(100,250))
            points1 += 1
            flag55 = True
            display.update()
            sleep(10)
            flagEND = True
    if flag5 != True and points1 != points2:
        player1.reset()
        player1.update()
        player2.reset()
        player2.update2()
        ball5.reset()
        ball5.update()
        pooint = font1.render('Player1: ' + str(points1), True,(255,255,255))
        pooint2 = font1.render('Player2: ' + str(points2), True, (255,255,255))
        mw.blit(pooint,(300,10))
        mw.blit(pooint2,(300,450))
        if sprite.collide_rect(player1,ball5):
            way = randint(1,2)
        if sprite.collide_rect(player2,ball5):
            way = randint(3,4)
        if ball5.rect.x < 0:
            mw.blit(point2,(250,250))
            points2 += 1
            flag5 = True
            flag7 = False
            display.update()
            sleep(3)
        if ball5.rect.x > 700:
            mw.blit(win1,(100,250))
            points1 += 1
            flag5 = True
            display.update()
            sleep(10)
            flagEND = True
    if flag7 != True and points1 == points2:
        player1.reset()
        player1.update()
        player2.reset()
        player2.update2()
        ball7.reset()
        ball7.update()
        pooint = font1.render('Player1: ' + str(points1), True,(255,255,255))
        pooint2 = font1.render('Player2: ' + str(points2), True, (255,255,255))
        mw.blit(pooint,(300,10))
        mw.blit(pooint2,(300,450))
        if sprite.collide_rect(player1,ball7):
            way = randint(1,2)
        if sprite.collide_rect(player2,ball7):
            way = randint(3,4)
        if ball7.rect.x < 0:
            mw.blit(win2,(100,250))
            points2 += 1
            flag7 = True
            display.update()
            sleep(10)
            flagEND = True
        if ball7.rect.x > 700:
            mw.blit(win1,(100,250))
            points1 += 1
            flag7 = True
            display.update()
            sleep(10)
            flagEND = True
    if flagEND == True:
        mw.blit(TheEnd,(150,300))
        display.update()
    display.update()
    clock.tick(60)