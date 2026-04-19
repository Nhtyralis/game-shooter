from pygame import *
from random import randint

font.init()
font1 = font.Font(None, 36)
font2 = font.Font(None, 70)



class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, player_speed):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (65,65))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
    def reset(self):
        window.blit(self.image,(self.rect.x, self.rect.y))

class Player (GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.x < 700 - 80:
            self.rect.x += self.speed
    def fire(self):
        b1 = Bullet('bullet.png', self.rect.x, self.rect.y, 5)
        bullets.add(b1)

missed = 0
class Enemy (GameSprite):
    def update(self):
        global missed
        self.rect.y += self.speed
        if self.rect.y >= 500:
            self.rect.y = 0
            self.rect.x = randint(5,700 - 5)
            missed += 1

class Bullet (GameSprite):
    def update(self):
        global missed
        self.rect.y -= self.speed
        if self.rect.y <= 0:
            self.kill

bullets = sprite.Group()

enemies = sprite.Group()
for i in range (1,6):

    e1 = Enemy('ufo.png', randint(80, 700), -40, randint(1,5))
    enemies.add(e1)

p1 = Player('rocket.png', 700/2, 400, 5)

window = display.set_mode((700, 500))
display.set_caption('Shooter')
fps = time.Clock()

bg = image.load('galaxy.jpg')
background = transform.scale(bg,(700,500))

fire_sound = ('fire.ogg')


mixer.init()
mixer.music.load('space.ogg')
mixer.music.play()

score = 0
play = True
game = True
while game is True:

    if play is True:
        window.blit(background,(0,0))
        
        enemies.update()
        bullets.update()
        p1.update()
        p1.reset()
        enemies.draw(window)
        bullets.draw(window)
    
        missed_font = font1.render('missed : ' + str(missed), 1, (255,255,255))
        window.blit(missed_font,(20,35))

        score_font = font1.render('Score : ' + str(score), 1, (255,255,255))
        window.blit(score_font,(20,10))

        if sprite.groupcollide(enemies, bullets, True, True):
            e1 = Enemy('ufo.png', randint(80, 700), -40, randint(1,5))
            enemies.add(e1)
            score +=1
        if sprite.spritecollide(p1, enemies, False):
            game = False
            lost_font = font2.render('YOU LOSE', 1, (255, 0, 0))
            window.blit(lost_font, (250,250))
        
        if score > 200:
            play = False
            win_font = font2.render('YOU WIN', 1, (0,255,0))
            window.blit(win_font, (250,250))

        if missed > 10:
            play = False
            lost_font = font2.render('YOU LOSE', 1, (255,0,0))
            window.blit(lost_font, (250, 250))
    
    
    for e in event.get():
        if e.type == QUIT:
            game = False
        elif e.type == KEYDOWN:
            if e.key == K_s:
                p1.fire()
            if e.key == K_d:
                p1.fire()
            if e.key == K_a:
                p1.fire()
            if e.key == K_f:
                    p1.fire()

        elif e.type == KEYDOWN:
            if e.key == K_SPACE:
                p1.fire()
                fire_sound.play()
                reload +=1

    

    fps.tick(60)
    display.update()

