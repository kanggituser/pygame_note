import pygame as pg

#初始化
pg.init()
#创建窗口
window = pg.display.set_mode((250,250))

#设置标题
pg.display.set_caption("hello pygame!")

#创建clock对象
clock =pg.time.Clock()

#加载图片
#1绝对路径，带盘符的路径
img = pg.image.load('D:/code/py/4-python_game/0-pygame学习/photo/hello_world.bmp')


x,y = 0,0
# 初始方向标识，写在while循环上方
status = "right"
count =0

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
    pg.draw.rect(window,color='blue',rect=(x,y,50,50))
  
    # 顺时针沿着边框绕行,count次数停止
    if status == "right":
        x += 2
        if x >= 200:
            status = "down"
    elif status == "down":
        y += 2
        if y >= 200:
            status = "left"
    elif status == "left":
        x -= 2
        if x <= 0:
            status = "up"
    elif status == "up":
        y -= 2
        if y <= 0:
            status = "right"
            count+=1

    if count == 3:
        x=y=0

    #绘图区域=====

    #更新窗口
    pg.display.update()

    #获取当前帧率
    print(f"framerate is {clock.get_fps()}")

    #设置帧率
    clock.tick(100)


print('pygame quit!')
pg.quit()

