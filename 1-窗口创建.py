import pygame as pg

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

#绘图区域

#更新窗口
pg.display.update()

#暂停3000ms
pg.time.wait(3000)

print(window)
pg.quit()

