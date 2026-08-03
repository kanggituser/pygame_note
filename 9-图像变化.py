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
img = pg.image.load(r'photo\gif1.bmp')

#缩放图片
#new_img = pg.transform.scale(img,size=(100,100))
#new_img = pg.transform.smoothscale(img,size=(100,100))
#缩放为原来的两倍
#new_img = pg.transform.scale2x(img)
#缩放为指定倍数
#new_img = pg.transform.scale_by(img,1.5)
#new_img = pg.transform.smoothscale_by(img,1.5)

#旋转图片
#new_img = pg.transform.rotate(img,180)

#旋转加缩放
#new_img = pg.transform.rotozoom(img,180,0.5)

#翻转
new_img = pg.transform.flip(img,flip_x=False,flip_y=True)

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
    #图片中心对准窗口中心
    #window.blit(img, img.get_rect(center=window.get_rect().center))
    #window.blit(img, img.get_rect(center=(300,250)))
    window.blit(new_img, new_img.get_rect(center=window.get_rect().center))
    

    #x+=1
    #y+=1

    #绘图区域=====

    #更新窗口
    pg.display.update()

    #设置帧率
    clock.tick(60)

print('pygame quit!')
pg.quit()

