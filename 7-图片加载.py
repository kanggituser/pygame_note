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
img =pg.image.load(r'photo\hello_world.bmp')

x,y = 0,0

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
    #window.blit(img,dest=(x,y))
    #window.blit(img,dest=(img.get_width(),0))
    #area可对图片裁剪
    window.blit(img,dest=(img.get_width(),0),area=(0,0,100,100))
    #x+=1
    #y+=1
  
    #绘图区域=====

    #更新窗口
    pg.display.update()

    #获取当前帧率
    #print(f"framerate is {clock.get_fps()}")

    #设置帧率
    clock.tick(60)


print('pygame quit!')
pg.quit()

