import json
import tkinter as tk



window = tk.Tk()

# window.size('')
var = tk.StringVar()
l = tk.Label(window,text='规格:',bg='white')
l.pack()
#l.place(x=0,y=0,width=20)
def change_text():
    l.config(text='规格:' + var.get())

r1 = tk.Radiobutton(window,
    text='大', variable=var, value='大', command=change_text)
r1.place(x=0,y=20)
r2 = tk.Radiobutton(window,
    text='小', variable=var, value='小', command=change_text)
r2.place(x=60,y=20)

window.mainloop()
with open('files/settings.json','r') as f:
    pass