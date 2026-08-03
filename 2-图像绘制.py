import pygame as pg

def main():
    #初始化
    pg.init()
    #创建窗口
    window = pg.display.set_mode((600,400))

    #设置标题
    pg.display.set_caption("hello pygame!")

    #设置窗口背景颜色
    #window.fill(227,227,227)
    #window.fill(pg.Color(227,227,227))
    window.fill(pg.Color(0xe3e3e300))

#绘图代码放在背景颜色和更新之间
    #绘制线
    pg.draw.line(window,color='red',start_pos=(50,50),end_pos=(150,150),width=5)
    pg.draw.aaline(window,color='red',start_pos=(50,100),end_pos=(150,200),blend=1)

    #绘制折线
    points1 = [(300,100),(200,200),(200,100)]
    pg.draw.lines(window,color='yellow',closed=True,points=points1,width=5)

    #绘制多边形
    pg.draw.polygon(window,color='green',points=points1,width=0)

    #绘制矩形
    pg.draw.rect(window,color='blue',rect=(200,220,40,40),width=2)
    pg.draw.rect(window,color='blue',rect=(200,270,40,40),width=0)
    pg.draw.rect(window,color='blue',rect=(200,320,40,40),width=0,border_radius=12,)

    #绘制圆
    #正圆
    pg.draw.circle(window,color='purple',center=(300,200),radius=40,width=0)
    pg.draw.circle(window,color='purple',center=(350,100),radius=40,width=0,draw_top_right=True,draw_bottom_left=True)
    pg.draw.circle(window,color='purple',center=(100,200),radius=20,width=3)
    #椭圆
    pg.draw.ellipse(window,color='white',rect=(400,200,80,60),width=0)
    pg.draw.ellipse(window,color='white',rect=(400,100,80,60),width=2)
    #绘制弧线
    pg.draw.arc(window,color='orange',rect=(80,250,80,80),start_angle=0,stop_angle=3.14,width=2)

#绘图区域


    #更新窗口
    pg.display.update()

    #暂停5000ms
    pg.time.wait(5000)

    print(window)
    pg.quit()

if __name__ == '__main__':
    main()