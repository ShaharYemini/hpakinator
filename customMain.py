from pygame import mixer
from main import rand, add_window, play_window
import customtkinter as ctk
from tkinter import *
mixer.init()

font1 = ("Gisha", 44)

def main():
    start = ctk.CTk()
    start.title("Harry Potter Characters Game")
    start.geometry('500x330')

    frame = ctk.CTkFrame(master=start, width=450, height=300, corner_radius=10)
    frame.pack(padx=20, pady=20)
    ctk.set_appearance_mode("Dark")
    ctk.set_default_color_theme("blue")

    add_btn = ctk.CTkButton(frame, text="     הוסף נתונים     ", command= lambda: add_window(start))
    add_btn.configure(font=font1)
    add_btn.place(relx=0.5, rely=0.2, anchor=CENTER)
    game_btn = ctk.CTkButton(frame, text="    משחק דמויות    ", command= lambda: play_window(start))
    game_btn.configure(font=font1)
    game_btn.place(relx=0.5, rely=0.5, anchor=CENTER)
    random_btn = ctk.CTkButton(frame, text="   שאלה אקראית   ", command=lambda: rand(start))
    random_btn.configure(font=font1)
    random_btn.place(relx=0.5, rely=0.8, anchor=CENTER)

    start.mainloop()


if __name__ == '__main__':
    mixer.music.load("Hedwigs_theme.mp3")
    # mixer.music.play(-1)
    main()
