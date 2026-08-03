import pygame as pg

#初始化
pg.init()
#创建窗口
window = pg.display.set_mode((600,500))

#设置标题
pg.display.set_caption("hello pygame!")

#创建clock对象
clock =pg.time.Clock()

#加载图片
#1绝对路径，带盘符的路径
#img =pg.image.load(r'D:\code\py\4-python_game\0-pygame学习\photo\hello_world.bmp')
#相对路径
img1 = pg.image.load(r'photo\hello_world.bmp')
img2 = pg.image.load(r'photo\gif1.bmp')

#设置透明色
img1.set_colorkey('white')
img2.set_colorkey((255, 212, 117))

#自己创建图片
#创建一个区域。 pg.SRCALPHA背景透明
draw_img = pg.Surface((200, 200), pg.SRCALPHA)
#红色矩形
pg.draw.rect(draw_img,color='red',rect=(50,50,100,100))
#画出边框
pg.draw.rect(draw_img,color='black',rect = draw_img.get_rect(),width=1)


x,y = 0,0
alpha = 255

#游戏主循环
isRunning =True
while isRunning:
    #处理事件
    for ev in pg.event.get():
        #退出事件，点击右上角的X
        if ev.type ==pg.QUIT:
            isRunning = False
            break

    #设置窗口背景颜色
    #window.fill(227,227,227)
    #window.fill(pg.Color(227,227,227))
    window.fill(pg.Color(0xe3e3e300))

    #绘图代码放在背景颜色和更新之间=====
    #window.blit(img1,dest=(x,y))
    window.blit(img1,dest=(img1.get_width(),0))
    #area可对图片裁剪
    #window.blit(img,dest=(img.get_width(),0),area=(0,0,100,100))
    window.blit(img2,dest=(x,y))

    #动态修改图片透明的（0~255）
    draw_img.set_alpha(alpha)

    window.blit(draw_img,dest=(0,250))

 
    #x+=1
    #y+=1
    # alpha = 255 if alpha<0 else alpha - 1
    alpha-=1
    if alpha<0:
        alpha = abs(255-alpha)
  
    #绘图区域=====

    #更新窗口
    pg.display.update()

    #获取当前帧率
    #print(f"framerate is {clock.get_fps()}")

    #设置帧率
    clock.tick(60)

print('pygame quit!')
pg.quit()

