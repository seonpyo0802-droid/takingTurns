import tkinter as tk
import random as r
import monsters
from tkinter import ttk

window=tk.Tk()
window.geometry('1500x700')
window.resizable(False,False)

map=1

grid_num=35
block_size=20
x,y=0,0

canvas=tk.Canvas(window,width=grid_num*block_size,height=grid_num*block_size,bg='MediumPurple4')
canvas.pack()

def create_tiles(x,y,size,fill='MediumPurple4',outline='black'):
    rect=canvas.create_rectangle(x,y,x+size,y+size,fill=fill,outline=outline)
    return rect

blocks=[]
for i in range(grid_num):
    for j in range(grid_num):
        block=create_tiles(i*block_size,j*block_size,block_size)
        blocks.append((i,j,block))

skills=[]
at=r.randint(1,10)
hp=r.randint(10,20)
exp=0
level=1

stats=[at,hp]

hpL=tk.Label(window,text=f'HP:{hp}',font='Serif 15')
hpL.place(x=0,y=0)
atL=tk.Label(window,text=f'AT:{at}',font='Serif 15')
atL.place(x=0,y=30)
skillsL=tk.Label(window,text=f'Skills:{skills}',font='Serif 15')
skillsL.place(x=0,y=60)

exp_bar=ttk.Progressbar(window,orient='horizontal', length=200,mode='determinate')
exp_bar.place(x=10,y=670)
exp_bar['value']=exp

levelL=tk.Label(window,text=f'Level:{level}',font='Serif 20')
levelL.place(x=10,y=630)

def summon(map,block_size):
    monster=[]
    monster_ovals=[]
    monster_coordinates=[]
    for _ in range(map*5):
        m=monsters.monsters(map)
        m_x=m.x
        m_y=m.y
        mon=canvas.create_oval(m_x*block_size+2,m_y*block_size+2,(m_x+1)*block_size-2,(m_y+1)*block_size-2,fill='red',outline='black')
        monster.append(m)
        monster_ovals.append(mon)
        monster_coordinates.append((m_x,m_y))
    return monster, monster_ovals, monster_coordinates

def arrive(block_size):
    char=canvas.create_oval(x*block_size+2,y*block_size+2,(x+1)*block_size-2,(y+1)*block_size-2,fill='yellow',outline='black')
    return char

monster,monster_ovals,monster_coordinates=summon(map,block_size)
char=arrive(block_size)

monster_at_range=[1,5]
monster_hp_range=[5,15]

moves_x=[1,-1,0,0]
moves_y=[0,0,1,-1]

def next_move(monster,block_size, monster_ovals):
    monster2=[]
    monster_ovals2=[]
    for i in range(len(monster)):
        index=r.randint(0,3)
        if monster[i].y + moves_y[index]>0 and monster[i].y + moves_y[index]<grid_num-1 and monster[i].x+moves_x[index]>0 and monster[i].x+moves_x[index]<grid_num-1:
            monster[i].x+=moves_x[index]
            monster[i].y+=moves_y[index]
        canvas.coords(monster_ovals[i],monster[i].x*block_size+2,monster[i].y*block_size+2,(monster[i].x+1)*block_size-2,(monster[i].y+1)*block_size-2)
        monster2.append(monster[i])
        monster_ovals2.append(monster_ovals[i])
    return monster2, monster_ovals2

def next_map(char,monster,map,block_size):
    for i in monster:
        canvas.delete(i)
    canvas.delete(char)
    map+=1
    arrive(block_size)
    summon(map,block_size)
    i=r.randint(0,len(stats)-1)
    stats[i]+=map*3
    return map

def check_exp(exp,stats,level):
    if exp>=100:
        exp=0
        exp_bar["value"]=exp
        i=r.randint(0,1)
        stats[i]+=map*r.randint(1,5)
        level+=1
        levelL.config(text=f'Level:{level}')
        return exp,stats,level
    else:
        return exp,stats,level

def fight(x,y,monster,monster_ovals,monster_coordinates,exp,level,hp,at,stats):
    global monster_at_range,monster_hp_range
    fight=False
    pos_x=[0,1,-1,1,-1,1,-1,0,0]
    pos_y=[0,1,-1,-1,1,0,0,-1,1]
    for i in range(len(pos_x)):
        if (x+pos_x[i],y+pos_y[i]) in monster_coordinates:
            fight=True
            m_x=x+pos_x[i]
            m_y=y+pos_y[i]
            break
    if fight:
        ind=monster_coordinates.index((m_x,m_y))
        m_at=r.randint(monster_at_range[0],monster_at_range[1])
        m_hp=r.randint(monster_hp_range[0],monster_hp_range[1])
        if m_hp/at<hp/m_at:
            result='win'
        else:
            result='lose'
        if result=='lose':
            window.destroy()
            print('you lost')
        elif result=='win':
            del monster[ind]
            canvas.delete(monster_ovals[ind])
            exp+=50//map
            exp_bar['value']=exp
            exp,stats,level=check_exp(exp,stats,level)
    else:
        return monster,monster_ovals,monster_coordinates

def move(event):
    global x,y,monster,block_size,monster_ovals,monster_coordinates,exp,level,hp,at,stats
    
    if event.keysym == "Up" and y > 0:
        y -= 1
    elif event.keysym == "Down" and y < grid_num - 1:
        y += 1
    elif event.keysym == "Left" and x > 0:
        x -= 1
    elif event.keysym == "Right" and x < grid_num - 1:
        x += 1
    
    fight(x,y,monster,monster_ovals,monster_coordinates,exp,level,hp,at,stats)
    canvas.coords(char,x*block_size+2,y*block_size+2,(x+1)*block_size-2,(y+1)*block_size-2)
    monster,monster_ovals=next_move(monster,block_size,monster_ovals)

window.bind("<Up>",move)
window.bind("<Down>",move)
window.bind("<Left>",move)
window.bind("<Right>",move)

canvas.pack()
window.mainloop()

#턴이 다 끝나면 다음 맵으로
#배틀 시작할때 스킬 슬거 고르고, 가능하면 상성 만들기, 상성이나 몬스터 스탯은 몬스터 만나면 랜덤으로 정하기
#아이템은 먹으면 얻고 싶으면 얻고, 아니면 안 얻는 시스템으로 인벤토리 시스템은 스킵, 바로 착용
#턴 끝날때마다 몬스터 움직이게 하기
#배틀은 직접하는게 아닌, 가지고 있는 스킬과 스탯들로 계산해서 하는 걸로
#몬스터들 잡을때마다 스탯 랜덤으로 맵 숫자 만큼 올리기
#체크하는 함수 만들어서, 움직일때마다 실행하기, 예:몬스터,아이템템
#맵 끝날때마다도 맵 숫자 기준으로 테스트해보고 스탯 올리기, 랜덤으로로