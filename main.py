from pygame import *
from random import *
from time import time as timer

font.init()
font1 = font.SysFont('Arial', 36)
font2 = font.SysFont('Arial', 80)
font3 = font.SysFont('Calibri', 55)
lose = font2.render('YOU LOSE', True, (255, 255, 255))
win = font2.render('YOU WIN', True, (255, 255, 255))


mixer.init()
mixer.music.load('space.ogg')
mixer.music.play()
mixer.music.set_volume(0.1)

shoot = mixer.Sound('fire.ogg')
shoot.set_volume(0.1)

window = display.set_mode((700, 500))
display.set_caption('Шутер')

lost = 0

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, width, height, speed):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (width, height))
        self.speed = speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
        self.width = width
        self.height = height
        self.direction = 'left'
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_a] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_d] and self.rect.x < 615:
            self.rect.x += self.speed

    def fire(self):
        bullet = Bullet('bullet.png', self.rect.centerx, self.rect.top, 15, 20, 15)
        bullets.add(bullet)


class Enemy(GameSprite):
    def update(self):
        self.rect.y += self.speed
        global lost
        if self.rect.y > 500:
            self.rect.x = randint(10, 610)
            self.rect.y = 0
            lost += 1

class Bullet(GameSprite):
    def update(self):
        self.rect.y -= self.speed
        if self.rect.y < 0:
            self.kill()
            
            
finish = False

bullets = sprite.Group()
monsters = sprite.Group()
asteroids = sprite.Group()

for i in range(5):
    enemy = Enemy('ufo.png', randint(10, 610), -40, 80, 50, randint(10, 13))
    monsters.add(enemy)

for i in range(3):
    asteroid = Enemy('asteroid.png', randint(10, 610), -40, 80, 50, randint(3, 4))
    asteroids.add(asteroid)


background = transform.scale(image.load('galaxy.jpg'), (700, 500))
ship = Player('rocket.png', 5, 400, 80, 100, 20)

life = 3
score = 0 

num_fire = 0
rel_fire = False

game = True
while game:
    if not finish:
        window.blit(background, (0, 0))
        ship.reset()
        ship.update()
        monsters.update()
        monsters.draw(window)
        bullets.update()
        bullets.draw(window)
        asteroids.update()
        asteroids.draw(window)
        if rel_fire == True:
            end_time = timer()
            if end_time - start_time < 3:
                reloud = font1.render('Wait reloud', True (255, 0, 0))
                window.blit(reloud, (260, 460))
            else:
                num_fire = 0
                rel_fire = False

        if score >= 15:
            finish = True
            window.blit(win, (200, 200))
         
        score_K = font1.render('Счёт:' + str(score), True, (255, 255, 255))
        window.blit(score_K, (15, 25))

        skip = font1.render('Пропущено: ' + str(lost), True, (255, 255, 255))
        window.blit(skip, (15, 50))

        if lost >= 10 or life == 0:
            finish = True
            window.blit(lose, (200, 200))

        if sprite.spritecollide(ship, asteroids, True) or sprite.spritecollide(ship, monsters, True):
            life -= 1
        if life == 3:
            live = font3.render(str(life), True, (0, 255, 0))
        if life == 2:
            live = font3.render(str(life), True, (255, 255, 0))
        if life == 1:
            live = font3.render(str(life), True, (255, 0, 0))
        if life == 0:
            live = font3.render(str(life), True, (50, 0, 0))
        window.blit(live, (670, 0))        

        collide = sprite.groupcollide(bullets, monsters, True, True)
        
        
        for i in collide:
            score += 1
            enemy = Enemy('ufo.png', randint(10, 610), -40, 80, 50, randint(10, 13))
            monsters.add(enemy)


    for e in event.get():
        if e.type == QUIT:
            game = False
        if e.type == KEYDOWN:    
            if e.key == K_SPACE:
                if num_fire < 5 and rel_fire == False:
                    ship.fire()
                    shoot.play()
                    num_fire += 1
                if num_fire >= 5 and rel_fire == False:
                    rel_fire == True
                    start_time = timer()



    display.update()
    time.delay(50)
