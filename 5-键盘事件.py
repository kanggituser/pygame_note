import pygame as pg

#初始化
pg.init()
#创建窗口
window = pg.display.set_mode((400,400))

#设置标题
pg.display.set_caption("hello pygame!")

#创建clock对象
clock =pg.time.Clock()

#设置按键重复
pg.key.set_repeat(1,16)

x,y = 0,0
# 初始方向标识，写在while循环上方
#游戏主循环
isRunning =True
while isRunning:
    #处理事件
    for ev in pg.event.get():
        #退出事件，点击右上角的X
        if ev.type == pg.QUIT:
            isRunning = False
            break
    
        #键盘按下事件
        elif ev.type == pg.KEYDOWN:
            #是什么按键
            if ev.key == pg.K_UP:
                y-=10
            elif ev.key == pg.K_DOWN:
                y+=10
            elif ev.key == pg.K_LEFT:
                x-=10
            elif ev.key == pg.K_RIGHT:
                x+=10
    


    '''
    #获取当前按下的按键
    keys = pg.key.get_pressed()
    #判断某个键
    if keys[pg.K_UP]:
        y-=1
    elif keys[pg.K_DOWN]:
        y+=1
    elif keys[pg.K_LEFT]:
        x-=1
    elif keys[pg.K_RIGHT]:
        x+=1
    '''

    #设置窗口背景颜色
    window.fill(pg.Color(0xe3e3e300))

    #绘图代码放在背景颜色和更新之间=====
    pg.draw.rect(window,color='blue',rect=(x,y,50,50))
    #绘图区域=====

    #更新窗口
    pg.display.update()

    #获取当前帧率
    print(f"framerate is {clock.get_fps()}")

    #设置帧率
    clock.tick(60)


print('pygame quit!')
pg.quit()

