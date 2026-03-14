import tkinter as tk
from game import load_data


def quest(win):
    size = 7
    chas = sorted(load_data().keys())[::-1]
    win.geometry(f"{size*140}x{len(chas)//size * 30}")
    chas_yn = {a:None for a in chas}
    for c in chas:
        col = chas.index(c) % size
        row = chas.index(c) // size
        tk.Checkbutton(win, text=c,variable=chas_yn[c], onvalue=1, offvalue=0).grid(row=row,column=col)

    win.mainloop()


quest(tk.Tk())

