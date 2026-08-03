import pygame as pg

pg.init()

window = pg.display.set_mode((800,600))

#加载音乐
pg.mixer.music.load(r'music\test.mp3')


#播放音乐
pg.mixer.music.play(2,0)#次数，开始点，淡入时间

isRunning = True
while isRunning:
    for ev in pg.event.get():
        if ev.type == pg.QUIT:
            isRunning = False
            break
        elif ev.type == pg.KEYDOWN:
            #按空格，控制播放暂停
            if ev.key == pg.K_SPACE:
                print("检测到按下space")
                #如果在播放
                if pg.mixer.music.get_busy():
                    pg.mixer.music.pause()
                #如果在暂停  
                else:
                    pg.mixer.music.unpause()
            #按s停止播放,鼠标按在窗口上，或先点击一下shift,才输入有效
            elif ev.key == pg.K_s:
                print("检测到按下S")
                pg.mixer.music.stop()
            #按K从头开始，同s
            elif ev.key == pg.K_r:
                print("检测到按下R")
                pg.mixer.music.rewind()

'''
还能增加多首歌，左上一首、下一首，手动，自动切换


'''



pg.quit()

