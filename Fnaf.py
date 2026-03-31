import random
import sys
from pygame import *

window = display.set_mode((900, 700))
display.set_caption('FNAF')

background = transform.scale(image.load("map.jpg"), (900, 700))

#Все координаты ходьбы

cords = [[420,600],[520,600],[320,600],[420,60],[320,350],[520,350],[220,500],[700,450],[200,130],[120,150],[630,180],[790,230],[790,300]]

#Класы и тд типо пон да

class Wall(sprite.Sprite):
    def __init__(self,size_x, size_y, pos_x, pos_y,color_red,color_green,color_blue):
        super().__init__()
        self.image = Surface((size_x, size_y))
        self.image.fill((color_red,color_green,color_blue))
        self.rect = self.image.get_rect()
        self.rect.x = pos_x
        self.rect.y = pos_y
        self.visible = True

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class GameSprite(sprite.Sprite):
    def __init__(self, file_name, size_x, size_y, pos_x, pos_y, speed):
        super().__init__()
        self.image = transform.scale(image.load(file_name), (size_x, size_y))
        self.rect = self.image.get_rect()
        self.rect.x = pos_x
        self.rect.y = pos_y
        self.speed = speed

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Enemy(GameSprite):
    def __init__(self, file_name, size_x, size_y, pos_x, pos_y, speed):
        super().__init__(file_name, size_x, size_y, pos_x, pos_y, speed)
        self.active = True
    def update(self):
        if self.active:
            current_pos = random.choice(cords)
            time.wait(500)
            self.rect.x = current_pos[0]
            self.rect.y = current_pos[1]

    def stop(self):
        self.active = False

#Стены,игрок,враг и двери

player = GameSprite('player.FNAF.png', 40, 40, 420, 600, 1)
freddy = Enemy('freddy.png', 40, 40, 415, 80, 1)
door = Wall(10,90,385,540,46, 46, 46)
door2 = Wall(10,90,485,540,46, 46, 46)
font.init()
font = font.Font('Arial', 70)
lose = font.render('YOU LOST!', True, (255,255,255))
win = font.render('YOU WIN!', True, (255,255,255))
win_game = False
start_time = time.get_ticks()

doors = sprite.Group()
doors.add(door)
doors.add(door2)
enemy = sprite.Group()
enemy.add(freddy)


gameover = False

#Это чтобы игра робила

clock = time.Clock()
while True:
    window.blit(background,(0,0))
    player.reset()
    freddy.update()
    freddy.reset()
    if door.visible:
        door.reset()
    if door2.visible:
        door2.reset()
    for e in event.get():
        if e.type == QUIT:
            sys.exit()
        if e.type == KEYDOWN:
            if e.key == K_SPACE:
                if door.visible == False:
                    door.visible = True
                else:
                    door.visible = False
            if e.key == K_LSHIFT:
                if door2.visible == False:
                    door2.visible = True
                else:
                    door2.visible = False
    if not door.visible and not door2.visible:
        if freddy.rect.x == 420 and freddy.rect.y == 600:
            gameover = True
    if gameover:
        window.blit(lose, (300,200))
        freddy.stop()

    current_time = time.get_ticks()
    if current_time - start_time >= 60000 and not gameover:
        win_game = True
    if win_game:
        window.blit(win, (300,200))
        freddy.stop()

    clock.tick(60)
    display.update()
