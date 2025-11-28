from pygame import *

width = 700
height = 500

window = display.set_mode((width, height))
display.set_caption('Labirin')
bg = transform.scale(image.load('angkasa.jpg'), (width, height))

class GameSprite(sprite.Sprite):
    def __init__(self,picture,w,h,x,y):
        super().__init__()
        self.image=transform.scale(image.load(picture), (w,h))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
    def reset(self):
        window.blit(self.image,(self.rect.x,self.rect.y))

class Player(GameSprite):
    def __init__(self, picture, w, h, x, y, x_speed, y_speed):
        super().__init__(picture, w, h, x, y)
        self.x_speed = x_speed
        self.y_speed = y_speed
    def update(self):
        self.rect.x += self.x_speed
        platforms_touched = sprite.spritecollide(self, barriers, False)
        if self.x_speed > 0:
            for p in platforms_touched:
                self.rect.right = min(self.rect.right, p.rect.left)
        elif self.x_speed < 0:
            for p in platforms_touched:
                self.rect.left = max(self.rect.left, p.rect.right)
        self.rect.y += self.y_speed
        platforms_touched = sprite.spritecollide(self, barriers, False)
        if self.y_speed > 0:
            for p in platforms_touched:
                self.rect.bottom = min(self.rect.bottom, p.rect.top)
        elif self.y_speed < 0:
            for p in platforms_touched:
                self.rect.top = max(self.rect.top, p.rect.bottom)
    def fire(self):
        bullet = Bullet('bullet.png',20, 15, self.rect.right, self.rect.centery, 15)
        bullets.add(bullet)

class Enemy(GameSprite):
    def __init__(self, picture, w, h, x, y, x_speed):
        super().__init__(picture, w, h, x, y)
        self.x_speed = x_speed
    def update(self):
        self.rect.x += self.x_speed
        platforms_touched = sprite.spritecollide(self, barriers, False)
        if self.x_speed > 0:
            for p in platforms_touched:
                self.rect.right = min(self.rect.right, p.rect.left)
                self.x_speed *= -1
        elif self.x_speed < 0:
            for p in platforms_touched:
                self.rect.left = max(self.rect.left, p.rect.right)
                self.x_speed *= -1
        if self.rect.left <= 0 or self.rect.right >= width:
            self.x_speed *= -1
            self.rect.x += self.x_speed

class Bullet(GameSprite):
    def _init_(self, picture, w, h, x, y, speed):
        super()._init_(picture, w, h, x, y)
        self.speed = speed
    def update(self):
        self.rect.x += self.speed
        if self.rect.x > width+10:
            self.kill()

wall_1 = GameSprite('platform2_v.png', 100,300,300,100)
wall_2 = GameSprite('platform2.png', 150,80,160,210)
player = Player('hero.png', 80,80,5,400,0,0)
monster = Enemy('cyborg.png',80,80,600,200,8)
final = GameSprite('pac-1.png',80,80,600,400)


bullets = sprite.Group()
barriers = sprite.Group()
barriers.add(wall_1)
barriers.add(wall_2)


lose = transform.scale(image.load('game-over_1.png'), (700, 500))
win = transform.scale(image.load('thumb.jpg'), (700, 500))

finish = False
run = True
while run:
    time.delay(50)
    for e in  event.get():
        if e.type == QUIT:
            run = False
        elif e.type == KEYDOWN:
            if e.key == K_w:
                player.y_speed = -5
            elif e.key == K_s:
                player.y_speed = 5
            elif e.key == K_d:
                player.x_speed = 5
            elif e.key == K_a:
                player.x_speed = -5
            elif e.key == K_SPACE:
                player.fire()
                
        elif e.type == KEYUP:
            if e.key == K_w:
                player.y_speed = 0
            elif e.key == K_s:
                player.y_speed = 0
            elif e.key == K_d:
                player.x_speed = 0
            elif e.key == K_a:
                player.x_speed = 0            
          
    
    if finish != True:
        window.blit(bg, (0, 0))
        player.reset()
        player.update()
        monster.update()
        monster.reset()
        sprite.groupcollide(bullets, barriers, True, False)
        sprite.spritecollide(monster, bullets, True)
        bullets.draw(window)
        bullets.update()
        final.reset()
        barriers.draw(window)
        if sprite.collide_rect(player, final):
            finish = True
            window.blit(win, (0, 0))
        if sprite.collide_rect(player, monster):
            finish = True
            window.blit(lose, (0, 0))
    display.update()