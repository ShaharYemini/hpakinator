import pickle
from time import sleep
from tkinter import *
from tkinter import ttk
from game import load_data, dump_data, dump_current_data
from PIL import ImageTk, Image
from game import dump_used_questions, load_used_questions, add_used_questions, load_current_data, get_question, decrease, information_update
import customtkinter as ctk

def game(window):
    window.title("Harry Potter Characters Game")
    window.config(background="white")
    window.geometry('500x600')

    frame = ctk.CTkFrame(master=window, width=460, height=540, corner_radius=10)
    frame.pack(padx=20, pady=20)
    ctk.set_appearance_mode("Dark")
    ctk.set_default_color_theme("blue")

    lbl = ctk.CTkLabel(frame, text="שלום")
    lbl.configure(font=("Courier", 44))
    lbl.pack(anchor='center')

    dump_used_questions(dict())

    with open("information.txt", "rb") as f:
        data = pickle.load(f)
        f.close()

    dump_current_data(data)

    question = get_question(data)
    add_used_questions(question, None)

    que = ctk.CTkLabel(master=frame, text=question, width=450)
    que.configure(font=("Courier", 20))
    que.configure(state="disabled")
    que.pack(anchor='center')

    img = ImageTk.PhotoImage(Image.open("hp_image.jpg").resize((500, 300)))
    panel = Label(frame, image=img)
    panel.pack(expand="yes")

    add_character = ttk.Combobox(frame)
    add_character.configure(width=20, values=list(data.keys()), state="disabled")
    add_character.pack()

    def submit():
        name = add_character.get()
        information_update(name, load_used_questions())
        sleep(3)
        window.destroy()

    def no():
        # לשנות את המלאי בהתאם לתשובה, להוסיף את התשובה למאגר התשובות ולעדכן שאלה
        # בנוסף, צריך לבדוק אם נשאר רק מועמד אחד כדי לבדוק אם נמצאה הדמות
        d = load_current_data()
        q = list(load_used_questions().keys())[-1]
        new_data = decrease(d, q, False)
        dump_current_data(new_data)

        add_used_questions(q, False)

        q = get_question(new_data)

        if q:
            add_used_questions(q, None)
            que.configure(text=q)
        else:
            add_character.configure(state="normal")
            yes_btn.configure(text="    הגש   ", command=submit)
            que.configure(text=q)

    def yes():
        d = load_current_data()
        q = list(load_used_questions().keys())[-1]

        data = load_data()
        for name in data.keys():
            if f"האם הדמות שלך היא {name}?" == q:
                print(name)
                information_update(name, load_used_questions())
                sleep(5)
                window.destroy()
                return

        new_data = decrease(d, q, True)
        dump_current_data(new_data)

        add_used_questions(q, True)

        q = get_question(new_data)

        if q:
            add_used_questions(q, None)
            que.configure(text=q)
        else:
            add_character.configure(state="normal")
            yes_btn.configure(text="    הגש   ", command=submit)

    def no_idea():
        q = get_question(load_current_data())
        add_used_questions(q, None)
        que.configure(text=q)

    yes_btn = Button(frame, text="    כן   ", command=yes)
    yes_btn.configure(font=("Courier", 20))
    yes_btn.pack(side="left")
    idea_btn = Button(frame, text=" לא יודע ", command=no_idea)
    idea_btn.configure(font=("Courier", 20))
    idea_btn.pack(side="left")
    no_btn = Button(frame, text="   לא    ", command=no)
    no_btn.configure(font=("Courier", 20))
    no_btn.pack(side="left")

    window.mainloop()


if __name__ == '__main__':
    root = Tk()
    game(root)