from pygame import *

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
        
player1 = Player(5,250,'platform.png',4,50,150)

player2 = Player(640,250,'platform2.png',4,50,150)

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
    display.update()
    clock.tick(60)