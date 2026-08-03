import pygame as pg

pg.init()

window = pg.display.set_mode((800,600))

#文本
text = 'hello Pygame'

#把文本渲染成surface
##1,获取系统字体(只支持英文，不支持中文)
font = pg.font.SysFont(name = None,size = 60)
#加粗
font.set_bold(True)
#斜体
font.set_strikethrough(True)
#下划线
font.set_underline(True)


##2,用font来渲染文本
text_img = font.render(text,True,'red','yellow')

#chinese_img = font.render('你好，py游戏',True,'red')

##1，打开中文字体
chinese_font = pg.font.Font(r'font\simkai.ttf',60)
chinese_img = chinese_font.render('你好，py游戏',True,'red')

isRunning = True
while isRunning:
    for ev in pg.event.get():
        if ev.type == pg.QUIT:
            isRunning = False
            break

    window.fill((227,227,227))

    window.blit(text_img,dest=(0,0))
    window.blit(chinese_img,dest=(0,50))



    pg.display.update()

pg.quit()