'''tkinter solution'''
import tkinter as tk
from tkinter import messagebox
import json
from PIL import Image
from PIL import ImageDraw
from io import BytesIO
import win32.win32clipboard as clip

with open('files/settings.json','r') as f:
    raw = json.load(f)

WIDTH = raw['WIDTH']# 848
HEIGHT = raw['HEIGHT']# 768 + 20
ITEMS_WIDTH = raw['ITEMS_WIDTH']# 64 # >64
ITEMS_HEIGHT = raw['ITEMS_HEIGHT']# 768
PREVIEW_CAV_WIDTH = raw['PREVIEW_CAV_WIDTH']# 768 # width > height
PREVIEW_CAV_HEIGHT = raw['PREVIEW_CAV_HEIGHT']# 768
STATUS_WIDTH = raw['WIDTH']
STATUS_HEIGHT = 20
N = ITEMS_WIDTH // 64
X = PREVIEW_CAV_WIDTH // 48
Y = PREVIEW_CAV_HEIGHT // 48



'''funcs.py'''
ITEM_LIST=[]
ITEM_INDEX_LIST=[]
ITEM_INDEX_DICT = {}

ITEM_IN_USE = 'line'

CANVAS = []
for i in range(X):
    for j in range(Y):
        CANVAS.append([])
        CANVAS[i].append([])

with open('files/info.txt','r') as text:
    for line in text:
        ITEM_LIST.append(line.replace('\n',''))

with open('tiles/info.txt','r') as indexs:
    for i in indexs:
        ITEM_INDEX_LIST.append(int(i))

for n in range(len(ITEM_LIST)):
    ITEM_INDEX_DICT[ITEM_LIST[n]] = ITEM_INDEX_LIST[n]


def image_path(item):
    temp = 'pictures/' + item + '.png'
    return temp
def tiles_path(item,index):
    temp = 'tiles/' + str(item) + str(index) + '.png'
    return temp


def load_items_button_image():
    n = 0
    imgBtn_list=[]
    temp = ''
    path = ''
    for item in ITEM_LIST:
        temp = 'imgBtn' + str(item)
        path = image_path(item)
        temp = tk.PhotoImage(file=image_path(str(item)))
        imgBtn_list.append(temp)
        n += 1
    return imgBtn_list

def return_button_value(n):
    global ITEM_IN_USE
    ITEM_IN_USE = n

line_list=[]
LINE_POINT=[]
def button1(event):
    x = event.x
    y = event.y
    global ITEM_IN_USE
    global line_list
    posx = x // 48
    posy = y // 48
    if (x - posx * 48) > 24:
        posx += 1
    if (y - posy * 48) > 24:
        posy += 1

    if 0 < posx <= X and 0 < posy <= Y:
        if ITEM_IN_USE != 'line':
            if CANVAS[posy-1][posx-1] == []:
                CANVAS[posy-1][posx-1].append(ITEM_IN_USE)
                CANVAS[posy-1][posx-1].append(0)

            else:
                if CANVAS[posy-1][posx-1][1] < int(ITEM_INDEX_DICT[CANVAS[posy-1][posx-1][0]]):
                    CANVAS[posy-1][posx-1][1] += 1
                else:
                    CANVAS[posy-1][posx-1][1] = 0

                cav.delete('{}+{}'.format(posx,posy))

            tempname = CANVAS[posy-1][posx-1][0] + str(CANVAS[posy-1][posx-1][1])

            cav.create_image(
                ntoc(posx),ntoc(posy),
                image=g[tempname],tags='{}+{}'.format(posx,posy))

        else:
            if CANVAS[posy-1][posx-1] != []:
                pass
            else:
                tempname = 'line0'
                cav.create_image(
                    ntoc(posx),ntoc(posy),
                    image=g[tempname],tags='line')
                line_list.append([posx,posy])
                if len(line_list) == 2:
                    cav.create_line(ntoc(line_list[0][0]),ntoc(line_list[0][1]),
                                    ntoc(line_list[0][0]),ntoc(line_list[1][1]),width=2,fill='black',tags='blackline')
                    cav.create_line(ntoc(line_list[0][0]),ntoc(line_list[1][1]),
                                    ntoc(line_list[1][0]),ntoc(line_list[1][1]),width=2,fill='black',tags='blackline')
                    cav.create_line(ntoc(line_list[1][0]),ntoc(line_list[1][1]),
                                    ntoc(line_list[1][0]),ntoc(line_list[0][1]),width=2,fill='black',tags='blackline')
                    cav.create_line(ntoc(line_list[1][0]),ntoc(line_list[0][1]),
                                    ntoc(line_list[0][0]),ntoc(line_list[0][1]),width=2,fill='black',tags='blackline')
                    cav.delete('line')
                    LINE_POINT.append([line_list[0][0],line_list[0][1],
                        line_list[1][0],line_list[1][1],'black'])
                    line_list = []


def button3(event):
    x = event.x
    y = event.y
    global ITEM_IN_USE
    global line_list
    posx = x // 48
    posy = y // 48
    if (x - posx * 48) > 24:
        posx += 1
    if (y - posy * 48) > 24:
        posy += 1
    if 0 < posx <= X and 0 < posy <= Y:
        if ITEM_IN_USE != 'line':
            CANVAS[posy-1][posx-1] = []
            cav.delete('{}+{}'.format(posx,posy))
        else:
            if CANVAS[posy-1][posx-1] != []:
                pass
            else:
                tempname = 'line0'
                cav.create_image(
                    ntoc(posx),ntoc(posy),
                    image=g[tempname],tags='line')
                line_list.append([posx,posy])
                if len(line_list) == 2:
                    cav.create_line(ntoc(line_list[0][0]),ntoc(line_list[0][1]),
                                    ntoc(line_list[0][0]),ntoc(line_list[1][1]),width=2,fill='white',tags='whiteline')
                    cav.create_line(ntoc(line_list[0][0]),ntoc(line_list[1][1]),
                                    ntoc(line_list[1][0]),ntoc(line_list[1][1]),width=2,fill='white',tags='whiteline')
                    cav.create_line(ntoc(line_list[1][0]),ntoc(line_list[1][1]),
                                    ntoc(line_list[1][0]),ntoc(line_list[0][1]),width=2,fill='white',tags='whiteline')
                    cav.create_line(ntoc(line_list[1][0]),ntoc(line_list[0][1]),
                                    ntoc(line_list[0][0]),ntoc(line_list[0][1]),width=2,fill='white',tags='whiteline')
                    cav.delete('line')
                    LINE_POINT.append([line_list[0][0],line_list[0][1],
                        line_list[1][0],line_list[1][1],'white'])
                    line_list = []


def ntoc(n):
    return n*48
def output_ntoc(n):
    return n*96


def paste_to_image(image):
    output=BytesIO()
    image.save(output,'bmp')
    data = output.getvalue()[14:]
    return data



def cavtopic(event):# --------------------------------------------------------------------------------------------------------------------->TODO
    pic_height = []
    height_temp=0
    pic_width = []
    width_temp=0
    for row in range(Y):
        for column in range(X):
            if CANVAS[row][column] != []:
                pic_height.append(row+1)
                pic_width.append(column+1)
    pic_width = [min(pic_width),max(pic_width)]
    pic_height = [min(pic_height),max(pic_height)]

    for node in LINE_POINT:
        if node[4] == 'black':
            if node[0] < pic_width[0]:
                pic_width[0] = node[0]
            if node[0] > pic_width[1]:
                pic_width[1] = node[0]
            if node[2] < pic_width[0]:
                pic_width[0] = node[2]
            if node[2] > pic_width[1]:
                pic_width[1] = node[2]
            # ---------------------------
            if node[1] < pic_height[0]:
                pic_height[0] = node[1]
            if node[1] > pic_height[1]:
                pic_height[1] = node[1]
            if node[3] < pic_height[0]:
                pic_height[0] = node[3]
            if node[3] > pic_height[1]:
                pic_height[1] = node[3]

    crop_pos=[pic_width[0]*96-96,pic_height[0]*96-96,pic_width[1]*96,pic_height[1]*96]
    pic_width = (pic_width[1] - pic_width[0] + 1) * 96
    pic_height = (pic_height[1] - pic_height[0] + 1) * 96

    im = Image.new('RGB',(X * 96,Y * 96),'white')
    draw = ImageDraw.Draw(im)
    for line in LINE_POINT:
        draw.line((output_ntoc(line[0])-48,output_ntoc(line[1])-48,output_ntoc(line[2])-48,output_ntoc(line[1])-48),fill=line[4],width = 3)
        draw.line((output_ntoc(line[2])-48,output_ntoc(line[1])-48,output_ntoc(line[2])-48,output_ntoc(line[3])-48),fill=line[4],width = 3)
        draw.line((output_ntoc(line[0])-48,output_ntoc(line[3])-48,output_ntoc(line[2])-48,output_ntoc(line[3])-48),fill=line[4],width = 3)
        draw.line((output_ntoc(line[0])-48,output_ntoc(line[1])-48,output_ntoc(line[0])-48,output_ntoc(line[3])-48),fill=line[4],width = 3)
    for i in range(X):
        for j in range(Y):
            if CANVAS[i][j] != []:
                temp_img=Image.open('big_tiles/{}.png'.format(CANVAS[i][j][0]+str(CANVAS[i][j][1])))
                r, g, b, a = temp_img.split()
                im.paste(temp_img,(j*96,i*96),mask=a)
    res = im.crop(crop_pos)
    data=paste_to_image(res)
    clip.OpenClipboard()
    clip.EmptyClipboard()
    clip.SetClipboardData(clip.CF_DIB,data)
    clip.CloseClipboard()


'''funcs.py'''


window = tk.Tk() # create window

# ----------------------------------------------------------------------------------------------------
'''<BASIC GUI SETTINGS>'''

window.geometry('{}x{}'.format(WIDTH,HEIGHT)) # set window size
window.resizable(0,0) # disable resize
window.title('电路图绘制')
window.iconphoto(False, tk.PhotoImage(file='pictures/icon.png'))

g = globals()
i = 0
for item in ITEM_LIST:
    while i <= ITEM_INDEX_DICT[item]:
        g[item + str(i)] = tk.PhotoImage(file=tiles_path(item,i))
        i += 1
    i = 0

'''</BASIC GUI SETTINGS>'''
# ----------------------------------------------------------------------------------------------------
'''<GUI MENU>'''

# MAIN MENU BAR
menubar = tk.Menu(window)
# MENU 0
m0 = tk.Menu(menubar,tearoff=0)
menubar.add_cascade(label='选项', menu=m0)
# MENU BUTTON
def Info():
    messagebox.showinfo('信息','本程序由*******中学2017级*班***于2021年6月制作')
    messagebox.showinfo('信息','有不足之处请向我指出，谢谢！')

m0.add_command(label='信息',command=Info)
m0.add_command(label='退出', command=window.quit)
# pack main menu bar
window.config(menu=menubar)

'''</GUI MENU>'''
# ----------------------------------------------------------------------------------------------------
'''<FRAMES>'''

# divide
ITEMS = tk.Frame(window,bg='yellow').place(x=0,y=0,width=ITEMS_WIDTH,height=ITEMS_HEIGHT)
PREVIEW = tk.Frame(window,bg='red').place(x=64,y=0,width=PREVIEW_CAV_WIDTH,height=PREVIEW_CAV_HEIGHT)
STATSBAR = tk.Frame(window,bg='blue').place(x=0,y=768,width=STATUS_WIDTH,height=STATUS_HEIGHT)

# ITEMS

imgBtn_list = load_items_button_image()

if True: #draw buttons
    n=0
    tk.Button(window,image=imgBtn_list[n],background='white',activebackground='white'
    ,command=lambda:return_button_value('b')
    ).place(x=64*(n%N),y=48*(n//N),width=64,height=48)

    n=1
    tk.Button(window,image=imgBtn_list[n],background='white',activebackground='white'
    ,command=lambda:return_button_value('l')
    ).place(x=64*(n%N),y=48*(n//N),width=64,height=48)

    n=2
    tk.Button(window,image=imgBtn_list[n],background='white',activebackground='white'
    ,command=lambda:return_button_value('r')
    ).place(x=64*(n%N),y=48*(n//N),width=64,height=48)

    n=3
    tk.Button(window,image=imgBtn_list[n],background='white',activebackground='white'
    ,command=lambda:return_button_value('a')
    ).place(x=64*(n%N),y=48*(n//N),width=64,height=48)

    n=4
    tk.Button(window,image=imgBtn_list[n],background='white',activebackground='white'
    ,command=lambda:return_button_value('v')
    ).place(x=64*(n%N),y=48*(n//N),width=64,height=48)

    n=5
    tk.Button(window,image=imgBtn_list[n],background='white',activebackground='white'
    ,command=lambda:return_button_value('s')
    ).place(x=64*(n%N),y=48*(n//N),width=64,height=48)

    n=6
    tk.Button(window,image=imgBtn_list[n],background='white',activebackground='white'
    ,command=lambda:return_button_value('rp')
    ).place(x=64*(n%N),y=48*(n//N),width=64,height=48)

    n=7
    tk.Button(window,image=imgBtn_list[n],background='white',activebackground='white'
    ,command=lambda:return_button_value('line')
    ).place(x=64*(n%N),y=48*(n//N),width=64,height=48)


# PREVIEW
cav = tk.Canvas(PREVIEW,bg='white')
cav.place(x=ITEMS_WIDTH,y=0,width=PREVIEW_CAV_WIDTH,height=PREVIEW_CAV_HEIGHT)

def draw_bg_line():
    for n in range(PREVIEW_CAV_WIDTH//48+1):
        l3 = cav.create_line(0,n*48+24,PREVIEW_CAV_WIDTH,n*48+24,fill='gainsboro',tags='bgline')
        l4 = cav.create_line(n*48+24,0,n*48+24,PREVIEW_CAV_WIDTH,fill='gainsboro',tags='bgline')
draw_bg_line()

cav.bind('<Button-1>',button1)
cav.bind('<Button-3>',button3)
window.bind('c',cavtopic)


# STATUSBAR ==========================================================================================> TODO



'''</Frames>'''
# ----------------------------------------------------------------------------------------------------

window.mainloop()# update window