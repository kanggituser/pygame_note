import pygame as pg
from pygame.sprite import Sprite

class Player(Sprite):
    def __init__(self):
        super().__init__()
        self.image = pg.image.load('photo/gif2.png').convert_alpha()
        self.rect = self.image.get_rect()
        self.rect.center = window.get_rect().center
        self.rect.left = self.rect.left - 200
    '''
    精灵组自带draw，而且必须是image，和rect
    def draw(self,wnd):
        wnd.blit(self.image,self.rect)
    '''

pg.init()

window = pg.display.set_mode((800,600))

#创建一个精灵
player = Player()
#创建精灵组
group = pg.sprite.Group()
group.add(player)

isRunning = True
while isRunning:
    for ev in pg.event.get():
        if ev.type == pg.QUIT:
            isRunning = False
            break

    window.fill((227,227,227))

    #player.draw(window)
    group.draw(window)

    pg.display.update()

pg.quit()






