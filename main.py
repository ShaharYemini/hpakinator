from pygame import mixer
from add_win import adder
from game import game
from random_add import rand_add
from tkinter import *
mixer.init()


def remove_elements(par):
    for el in par.winfo_children():
        el.destroy()


def rand(start):
    remove_elements(start)
    rand_add(start)
    main()


def add_window(start):
    remove_elements(start)
    adder(start)
    main()


def play_window(start):
    remove_elements(start)
    game(start)
    main()


def main():
    start = Tk()
    start.title("Harry Potter Characters Game")
    start.config(background="white")
    start.geometry('500x330')

    add_btn = Button(start, text="   הוסף נתונים   ", command= lambda: add_window(start))
    add_btn.config(font=("Courier", 44))
    add_btn.pack(anchor="center")
    game_btn = Button(start, text="   משחק דמויות   ", command= lambda: play_window(start))
    game_btn.config(font=("Courier", 44))
    game_btn.pack(anchor="center")
    random_btn = Button(start, text="   שאלה אקראית   ", command=lambda: rand(start))
    random_btn.config(font=("Courier", 44))
    random_btn.pack(anchor="center")

    start.mainloop()


if __name__ == '__main__':
    mixer.music.load("Hedwigs_theme.mp3")
    # mixer.music.play(-1)
    main()
